#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const DIST_DIR = path.join(ROOT, 'docs', '.vitepress', 'dist')
const DATA_DIR = path.join(ROOT, 'data')

const onlyArg = process.argv.find((a) => a.startsWith('--only='))?.split('=')[1] || 'all'
const errors = []
const warnings = []

function assert(cond, msg) {
  if (!cond) errors.push(msg)
}

// 1. Data Audit
if (onlyArg === 'all' || onlyArg === 'data') {
  const brands = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'brands.json'), 'utf8'))
  const plans = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'plans.json'), 'utf8'))
  const clients = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'clients.json'), 'utf8'))
  const evidence = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'evidence.json'), 'utf8'))
  assert(brands.length === 33, `Expected 33 brands, got ${brands.length}`)
  assert(new Set(brands.map((b) => b.slug)).size === 33, 'Duplicate brand slug detected')
  assert(plans.length === 225, `Expected 225 plans, got ${plans.length}`)
  assert(clients.length === 24, `Expected 24 clients, got ${clients.length}`)
  assert(evidence.length === 22, `Expected 22 evidence images, got ${evidence.length}`)
  console.log(`[DATA] Verified ${brands.length} brands, ${plans.length} plans, ${clients.length} clients, ${evidence.length} evidence files.`)
}

// 2. HTML / SEO / Content / Links Audit on built dist
if (!fs.existsSync(DIST_DIR)) {
  if (onlyArg !== 'data') {
    console.error('dist directory missing; run npm run build first.')
    process.exit(1)
  }
} else {
  const htmlFiles = []
  function walk(dir) {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, entry.name)
      if (entry.isDirectory()) {
        if (entry.name === 'pagefind' || entry.name === 'assets') continue
        walk(full)
      } else if (entry.name.endsWith('.html')) {
        htmlFiles.push(full)
      }
    }
  }
  walk(DIST_DIR)

  const titles = new Map()
  const canonicals = new Map()
  const existingPaths = new Set()

  for (const f of htmlFiles) {
    const rel = path.relative(DIST_DIR, f).replace(/\\/g, '/')
    let urlPath = '/' + rel.replace(/(^|\/)index\.html$/, '$1')
    if (urlPath !== '/' && !urlPath.endsWith('/')) {
      urlPath = urlPath.replace(/\.html$/, '/')
    }
    existingPaths.add(urlPath)
    existingPaths.add('/' + rel)
  }

  let brokenLinks = 0
  let thinPages = 0

  for (const f of htmlFiles) {
    const rel = path.relative(DIST_DIR, f).replace(/\\/g, '/')
    if (rel === '404.html') continue
    const html = fs.readFileSync(f, 'utf8')

    if (onlyArg === 'all' || onlyArg === 'seo') {
      const t = html.match(/<title>(.*?)<\/title>/i)?.[1] || ''
      const desc = html.match(/<meta\s+name="description"\s+content="(.*?)"/i)?.[1] || ''
      const canon = html.match(/<link\s+rel="canonical"\s+href="(.*?)"/i)?.[1] || ''
      const h1Count = (html.match(/<h1[\s>]/gi) || []).length
      const hasJsonLd = /application\/ld\+json/i.test(html)

      assert(t.length > 0, `Missing title in ${rel}`)
      assert(desc.length > 0, `Missing meta description in ${rel}`)
      assert(canon.startsWith('https://jichangw.blog'), `Bad canonical in ${rel}: ${canon}`)
      assert(h1Count === 1, `Expected 1 H1 in ${rel}, got ${h1Count}`)
      assert(hasJsonLd, `Missing JSON-LD Schema in ${rel}`)

      if (titles.has(t)) warnings.push(`Duplicate title "${t}": ${rel} vs ${titles.get(t)}`)
      titles.set(t, rel)
      if (canonicals.has(canon)) errors.push(`Duplicate canonical "${canon}": ${rel}`)
      canonicals.set(canon, rel)
    }

    if (onlyArg === 'all' || onlyArg === 'content') {
      const mainBody = html.match(/<main[\s\S]*?<\/main>/i)?.[0] || html
      const plainText = mainBody.replace(/<script[\s\S]*?<\/script>/gi, '').replace(/<style[\s\S]*?<\/style>/gi, '').replace(/<[^>]+>/g, '').replace(/\s+/g, '')
      if (plainText.length < 150) {
        thinPages++
        warnings.push(`Short page content (${plainText.length} chars) in ${rel}`)
      }
      assert(!/TODO|待补全空白页|Lorem ipsum/i.test(plainText), `Placeholder text found in ${rel}`)
      assert(!plainText.includes('**'), `Unparsed markdown '**' found in ${rel}`)
    }

    if (onlyArg === 'all' || onlyArg === 'links') {
      const hrefs = [...html.matchAll(/href="(\/[^"#?]*)(?:[#?][^"]*)?"/g)].map((m) => m[1])
      for (const h of hrefs) {
        if (h.startsWith('/assets/') || h.startsWith('/brand/') || h.startsWith('/evidence/') || h.startsWith('/pagefind/') || h === '/rss.xml') continue
        if (/\.(css|js|svg|png|jpg|webp|xml|json|txt)$/i.test(h)) {
          if (!fs.existsSync(path.join(DIST_DIR, h.slice(1)))) {
            brokenLinks++
            errors.push(`Broken static asset "${h}" in ${rel}`)
          }
          continue
        }
        const normalized = h.endsWith('/') ? h : `${h}/`
        if (!existingPaths.has(h) && !existingPaths.has(normalized)) {
          brokenLinks++
          errors.push(`Broken internal link "${h}" in ${rel}`)
        }
      }
    }
  }

  // Check private files did not leak into dist
  for (const priv of ['DATA-AUDIT.md', '推广机场品牌清单.txt', 'extract-data.py', 'keyword-research.csv']) {
    assert(!fs.existsSync(path.join(DIST_DIR, priv)), `Private file leaked into dist: ${priv}`)
  }

  // Check sitemap, robots, rss, pagefind
  assert(fs.existsSync(path.join(DIST_DIR, 'robots.txt')), 'Missing robots.txt in dist')
  assert(fs.existsSync(path.join(DIST_DIR, 'sitemap.xml')), 'Missing sitemap.xml in dist')
  assert(fs.existsSync(path.join(DIST_DIR, 'rss.xml')), 'Missing rss.xml in dist')
  assert(fs.existsSync(path.join(DIST_DIR, 'pagefind', 'pagefind.js')), 'Missing Pagefind index in dist/pagefind')

  console.log(`[AUDIT] Checked ${htmlFiles.length} HTML files | brokenLinks=${brokenLinks} | thinPages=${thinPages} | warnings=${warnings.length}`)
}

if (warnings.length > 0) {
  console.log('Warnings (first 10):')
  warnings.slice(0, 10).forEach((w) => console.log(' -', w))
}
if (errors.length > 0) {
  console.error('Audit Errors:')
  errors.slice(0, 20).forEach((e) => console.error(' x', e))
  process.exit(1)
}
console.log('ALL AUDITS PASSED.')
