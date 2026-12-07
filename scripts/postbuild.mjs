#!/usr/bin/env node
import { execSync } from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const DIST_DIR = path.join(ROOT, 'docs', '.vitepress', 'dist')
const SITE_CFG = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'site-config.json'), 'utf8'))
const DOMAIN = SITE_CFG.domain
const IS_INDEXABLE = process.env.SITE_INDEXABLE === 'true' || SITE_CFG.indexable === true

if (!fs.existsSync(DIST_DIR)) {
  console.error('dist directory not found:', DIST_DIR)
  process.exit(1)
}

function walkHtml(dir, list = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) {
      if (entry.name === 'pagefind' || entry.name === 'assets') continue
      walkHtml(full, list)
    } else if (entry.name.endsWith('.html')) {
      list.push(full)
    }
  }
  return list
}

function extractLastMod(html, fallback) {
  const ldMatches = [...html.matchAll(/<script\s+type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/gi)]
  for (const m of ldMatches) {
    try {
      const obj = JSON.parse(m[1])
      if (obj && typeof obj.dateModified === 'string' && /^\d{4}-\d{2}-\d{2}/.test(obj.dateModified)) {
        return obj.dateModified.slice(0, 10)
      }
    } catch {
      // Ignore malformed chunk
    }
  }
  return fallback
}

const htmlFiles = walkHtml(DIST_DIR)
const urls = []

for (const file of htmlFiles) {
  const rel = path.relative(DIST_DIR, file).replace(/\\/g, '/')
  if (rel === '404.html') continue
  const html = fs.readFileSync(file, 'utf8')
  const titleMatch = html.match(/<title>([\s\S]*?)<\/title>/i)
  const descMatch = html.match(/<meta\s+name="description"\s+content="([^"]*)"/i)
  const canonicalMatch = html.match(/<link\s+rel="canonical"\s+href="([^"]+)"/i)
  const noindex = /<meta\s+name="robots"\s+content="noindex/i.test(html)

  let urlPath = '/' + rel.replace(/(^|\/)index\.html$/, '$1')
  if (urlPath !== '/' && !urlPath.endsWith('/')) {
    urlPath = urlPath.replace(/\.html$/, '/')
  }
  const canonicalUrl = canonicalMatch ? canonicalMatch[1] : `${DOMAIN}${urlPath}`
  urls.push({
    url: canonicalUrl,
    path: urlPath,
    title: titleMatch ? titleMatch[1] : urlPath,
    desc: descMatch ? descMatch[1] : '',
    lastmod: extractLastMod(html, SITE_CFG.lastUpdated),
    noindex
  })
}

// 1. robots.txt
const robotsTxt = IS_INDEXABLE
  ? `User-agent: *\nAllow: /\n\nSitemap: ${DOMAIN}/sitemap.xml\n`
  : `User-agent: *\nDisallow: /\n\n# Preview/staging lock active (indexable=${IS_INDEXABLE}). Build with SITE_INDEXABLE=true or set indexable: true in data/site-config.json when launching.\n# Planned production Sitemap: ${DOMAIN}/sitemap.xml\n`
fs.writeFileSync(path.join(DIST_DIR, 'robots.txt'), robotsTxt, 'utf8')

// 2. sitemap.xml
// When IS_INDEXABLE is true, strictly exclude any page carrying meta robots noindex.
// When IS_INDEXABLE is false (pre-launch staging), keep the 181 canonical candidate URLs ready for inspection/release gate checks.
const sitemapCandidates = IS_INDEXABLE ? urls.filter((u) => !u.noindex) : urls
const sitemapItems = sitemapCandidates
  .sort((a, b) => a.path.localeCompare(b.path))
  .map(
    (u) => `  <url>\n    <loc>${u.url}</loc>\n    <lastmod>${u.lastmod}</lastmod>\n  </url>`
  )
  .join('\n')

const sitemapXml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${sitemapItems}
</urlset>
`
fs.writeFileSync(path.join(DIST_DIR, 'sitemap.xml'), sitemapXml, 'utf8')

// 3. rss.xml (featured reviews, pillars & academy)
const rssTargets = sitemapCandidates
  .filter((u) => u.path.startsWith('/reviews/') || u.path.startsWith('/academy/') || u.path === '/recommend/')
  .slice(0, 30)
const escapeXml = (s) =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

const rssItems = rssTargets
  .map(
    (u) => `    <item>
      <title>${escapeXml(u.title)}</title>
      <link>${escapeXml(u.url)}</link>
      <guid isPermaLink="true">${escapeXml(u.url)}</guid>
      <description>${escapeXml(u.desc || u.title)}</description>
      <pubDate>${new Date(`${u.lastmod}T04:00:00Z`).toUTCString()}</pubDate>
    </item>`
  )
  .join('\n')

const rssXml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>机场王 JichangW</title>
    <link>${DOMAIN}/</link>
    <atom:link href="${DOMAIN}/rss.xml" rel="self" type="application/rss+xml" />
    <description>${escapeXml(SITE_CFG.subtitle)}</description>
    <language>zh-CN</language>
${rssItems}
  </channel>
</rss>
`
fs.writeFileSync(path.join(DIST_DIR, 'rss.xml'), rssXml, 'utf8')

console.log(`Generated robots.txt (indexable=${IS_INDEXABLE}), sitemap.xml (${sitemapCandidates.length} URLs), rss.xml (${rssTargets.length} items).`)

// 4. Pagefind Chinese full-text search indexing
console.log('Running Pagefind indexing (zh-cn)...')
execSync(`npx pagefind --site "${DIST_DIR}" --force-language zh-cn`, {
  cwd: ROOT,
  stdio: 'inherit'
})
