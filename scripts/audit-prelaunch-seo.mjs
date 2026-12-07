#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { parse } from 'node-html-parser'
import { analyzeHtmlContent, countHan } from './lib/content-counter.mjs'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const DIST_DIR = path.join(ROOT, 'docs', '.vitepress', 'dist')
const REPORTS_DIR = path.join(ROOT, 'reports')
fs.mkdirSync(REPORTS_DIR, { recursive: true })

const SITE_CFG = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'site-config.json'), 'utf8'))
const DOMAIN = SITE_CFG.domain
const IS_INDEXABLE = process.env.SITE_INDEXABLE === 'true' || SITE_CFG.indexable === true
const REQUIRE_PRODUCTION = process.argv.includes('--production')

const RAW_SECTION_SLUGS = new Set([
  'academy',
  'brands',
  'clients',
  'compare',
  'lab',
  'pricing',
  'ranking',
  'recommend',
  'reviews',
  'scenarios'
])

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

function csvCell(v) {
  const s = String(v ?? '')
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s
}

function loadJsonIfExists(relPath) {
  const p = path.join(ROOT, relPath)
  return fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, 'utf8')) : null
}

// Load V5.0 pillar / secondary / tertiary audits
const pillarReport = loadJsonIfExists('reports/pillar-content-count.json')
const secondaryReport = loadJsonIfExists('reports/secondary-content-count.json')
const tertiaryReport = loadJsonIfExists('reports/third-level-content-audit.json')
const pillarMap = new Map((pillarReport?.pillars || []).map((p) => [p.url, p]))
const secondaryMap = new Map((secondaryReport?.hubs || []).map((s) => [s.url, s]))
const tertiaryMap = new Map((tertiaryReport?.pages || []).map((t) => [t.url, t]))

const htmlFiles = walkHtml(DIST_DIR).sort()
const pathSet = new Set()

function toUrlPath(filePath) {
  const rel = path.relative(DIST_DIR, filePath).replace(/\\/g, '/')
  if (rel === 'index.html') return '/'
  if (rel === '404.html') return '/404.html'
  if (rel.endsWith('/index.html')) return '/' + rel.slice(0, -'index.html'.length)
  return '/' + rel.replace(/\.html$/, '/')
}

for (const f of htmlFiles) {
  pathSet.add(toUrlPath(f))
}

const sBlockers = []
const aBlockers = []
const bNotices = []

const urlRows = []
const contentRows = []
const repairQueue = []
const graph = new Map()
const inDegree = new Map()
for (const p of pathSet) {
  if (p !== '/404.html') inDegree.set(p, 0)
}

const titlesSeen = new Map()
const descsSeen = new Map()
let totalFaqQuestions = 0
let faqHiddenMismatchCount = 0
let schemaAuthorMissingCount = 0
let breadcrumbRawSlugCount = 0
let affiliateMissingRelCount = 0
let brokenInternalCount = 0
let missingImgAssetCount = 0
let missingAltCount = 0
let forbiddenLeakCount = 0

for (const f of htmlFiles) {
  const urlPath = toUrlPath(f)
  const html = fs.readFileSync(f, 'utf8')
  const root = parse(html)

  if (urlPath === '/404.html') continue

  const expectedCanonical = `${DOMAIN}${urlPath}`
  const expectedRobots = IS_INDEXABLE ? 'index, follow' : 'noindex, nofollow'

  const titleEls = root.querySelectorAll('head > title')
  const title = titleEls[0]?.text?.trim() || ''
  const descEls = root.querySelectorAll('head > meta[name="description"]')
  const desc = descEls[0]?.getAttribute('content')?.trim() || ''
  const canonicalEls = root.querySelectorAll('head > link[rel="canonical"]')
  const canonical = canonicalEls[0]?.getAttribute('href')?.trim() || ''
  const robotsEls = root.querySelectorAll('head > meta[name="robots"]')
  const robotsMeta = robotsEls[0]?.getAttribute('content')?.trim() || ''
  const h1Els = root.querySelectorAll('h1')
  const ogTitle = root.querySelector('head > meta[property="og:title"]')?.getAttribute('content') || ''
  const ogUrl = root.querySelector('head > meta[property="og:url"]')?.getAttribute('content') || ''

  if (titleEls.length !== 1 || !title) sBlockers.push({ url: urlPath, issue: `Invalid title count/empty (${titleEls.length})` })
  if (descEls.length !== 1 || !desc) aBlockers.push({ url: urlPath, issue: `Invalid description count/empty (${descEls.length})` })
  if (canonicalEls.length !== 1 || canonical !== expectedCanonical) {
    sBlockers.push({ url: urlPath, issue: `Canonical mismatch: got "${canonical}", expected "${expectedCanonical}"` })
  }
  if (robotsEls.length !== 1 || robotsMeta !== expectedRobots) {
    sBlockers.push({ url: urlPath, issue: `Robots meta mismatch: got "${robotsMeta}", expected "${expectedRobots}"` })
  }
  if (h1Els.length !== 1) {
    sBlockers.push({ url: urlPath, issue: `Expected 1 H1, found ${h1Els.length}` })
  }
  if (!ogTitle || ogUrl !== expectedCanonical) {
    aBlockers.push({ url: urlPath, issue: `Missing/mismatched OG metadata` })
  }

  if (titlesSeen.has(title)) {
    aBlockers.push({ url: urlPath, issue: `Duplicate title with ${titlesSeen.get(title)}` })
  } else {
    titlesSeen.set(title, urlPath)
  }

  if (descsSeen.has(desc)) {
    aBlockers.push({ url: urlPath, issue: `Duplicate description with ${descsSeen.get(desc)}` })
  } else {
    descsSeen.set(desc, urlPath)
  }

  // Visible text extraction (excluding script/style)
  const visibleClone = parse(html)
  visibleClone.querySelectorAll('script, style').forEach((n) => n.remove())
  const visibleText = visibleClone.textContent.replace(/\s+/g, ' ').trim()
  const normalizedVisible = visibleText.replace(/\s+/g, '')

  // Leak checks (host paths / preview URLs / tracking scripts)
  if (/\/Users\/|localhost:4173|localhost:5173|\.pages\.dev|\.vercel\.app|jichangvpn\.club/i.test(html)) {
    forbiddenLeakCount++
    sBlockers.push({ url: urlPath, issue: 'Detected prohibited preview domain or local filesystem path leak' })
  }

  // JSON-LD deep validation
  const ldScripts = root.querySelectorAll('script[type="application/ld+json"]')
  const schemaTypes = []
  for (const sc of ldScripts) {
    let data
    try {
      data = JSON.parse(sc.textContent)
    } catch (e) {
      sBlockers.push({ url: urlPath, issue: `Malformed JSON-LD: ${e.message}` })
      continue
    }
    const items = Array.isArray(data) ? data : data['@graph'] ? data['@graph'] : [data]
    for (const item of items) {
      if (!item || !item['@type']) continue
      const t = Array.isArray(item['@type']) ? item['@type'].join(',') : item['@type']
      schemaTypes.push(t)

      if ((t === 'Article' || t === 'TechArticle') && !item.author) {
        schemaAuthorMissingCount++
        aBlockers.push({ url: urlPath, issue: `${t} JSON-LD missing author` })
      }
      if (t === 'BreadcrumbList' && Array.isArray(item.itemListElement)) {
        for (let i = 0; i < item.itemListElement.length - 1; i++) {
          const crumbName = String(item.itemListElement[i]?.name || '').trim()
          if (RAW_SECTION_SLUGS.has(crumbName)) {
            breadcrumbRawSlugCount++
            aBlockers.push({ url: urlPath, issue: `BreadcrumbList exposes raw English slug "${crumbName}"` })
          }
        }
      }
      if (t === 'FAQPage' && Array.isArray(item.mainEntity)) {
        for (const q of item.mainEntity) {
          totalFaqQuestions++
          const qProbe = String(q.name || '').trim().replace(/\s+/g, '').slice(0, 14)
          if (qProbe && !normalizedVisible.includes(qProbe)) {
            faqHiddenMismatchCount++
            sBlockers.push({ url: urlPath, issue: `Hidden FAQPage question not visible in DOM: "${q.name}"` })
          }
        }
      }
    }
  }

  // Internal link graph & external affiliate compliance
  const outLinks = new Set()
  for (const a of root.querySelectorAll('a[href]')) {
    const href = a.getAttribute('href') || ''
    if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('javascript:')) continue
    if (href.startsWith('http://') || href.startsWith('https://')) {
      try {
        const u = new URL(href)
        if (u.hostname !== 'jichangw.blog' && !u.hostname.endsWith('.jichangw.blog')) {
          const relAttr = (a.getAttribute('rel') || '').toLowerCase()
          const isAffiliate = /aff\.|kuailicloud|civetnet|xingdaomeng|xiaomingtg|guangsuyun|2maoyun|firefly|flycat/i.test(u.hostname)
          if (isAffiliate && (!relAttr.includes('nofollow') || !relAttr.includes('sponsored') || !relAttr.includes('noopener'))) {
            affiliateMissingRelCount++
            aBlockers.push({ url: urlPath, issue: `Affiliate link missing rel="nofollow sponsored noopener": ${href}` })
          }
        }
      } catch {
        // ignore invalid external url
      }
      continue
    }
    if (href.startsWith('/')) {
      const clean = href.split('#')[0].split('?')[0]
      if (
        clean === '/sitemap.xml' ||
        clean === '/rss.xml' ||
        clean === '/robots.txt' ||
        clean.startsWith('/assets/') ||
        clean.startsWith('/brand/') ||
        clean.startsWith('/evidence/') ||
        clean.startsWith('/pagefind/')
      ) {
        const diskPath = path.join(DIST_DIR, clean.slice(1))
        if (!fs.existsSync(diskPath) && !['/sitemap.xml', '/rss.xml', '/robots.txt'].includes(clean)) {
          brokenInternalCount++
          aBlockers.push({ url: urlPath, issue: `Broken asset href: ${clean}` })
        }
        continue
      }
      const norm = clean.endsWith('/') ? clean : `${clean}/`
      if (!pathSet.has(norm)) {
        brokenInternalCount++
        aBlockers.push({ url: urlPath, issue: `Broken internal link: ${href}` })
      } else if (norm !== urlPath) {
        outLinks.add(norm)
      }
    }
  }
  graph.set(urlPath, [...outLinks])
  for (const target of outLinks) {
    if (inDegree.has(target)) inDegree.set(target, inDegree.get(target) + 1)
  }

  // Image asset & alt checks
  for (const img of root.querySelectorAll('img')) {
    const src = img.getAttribute('src') || ''
    const alt = img.getAttribute('alt')
    if (alt === undefined || alt.trim() === '') {
      missingAltCount++
      aBlockers.push({ url: urlPath, issue: `Image missing alt: ${src}` })
    }
    if (src.startsWith('/')) {
      const diskPath = path.join(DIST_DIR, src.split('?')[0].slice(1))
      if (!fs.existsSync(diskPath)) {
        missingImgAssetCount++
        aBlockers.push({ url: urlPath, issue: `Missing image file in dist: ${src}` })
      }
    }
  }

  // Content depth tracking
  const mainEl = root.querySelector('main')
  const mainHan = countHan(mainEl ? mainEl.textContent : visibleText)
  let tier = 'utility'
  let effectiveHan = mainHan
  let depthStatus = 'exempt_utility'
  let targetMin = 0

  if (pillarMap.has(urlPath)) {
    const p = pillarMap.get(urlPath)
    tier = 'pillar_L1'
    effectiveHan = p.effectiveHan
    targetMin = p.targetMinHan
    depthStatus = p.passed ? 'passed' : 'failed'
  } else if (secondaryMap.has(urlPath)) {
    const s = secondaryMap.get(urlPath)
    tier = 'secondary_L2'
    effectiveHan = s.effectiveHan
    targetMin = s.targetMinHan
    depthStatus = s.status
  } else if (tertiaryMap.has(urlPath)) {
    const t = tertiaryMap.get(urlPath)
    tier = 'tertiary_L3'
    effectiveHan = t.effectiveHan
    targetMin = t.targetMinHan || 10000
    depthStatus = t.status
    if (t.status === 'blocked_evidence') {
      repairQueue.push({
        url: urlPath,
        tier,
        reason: 'Missing primary speedtest/unlock screenshot evidence (诚实标注待补充，禁止虚构)',
        nextStage: 'awaiting-evidence'
      })
    }
  } else if (urlPath.startsWith('/brands/')) {
    tier = 'brand_dossier'
    depthStatus = 'exempt_entity_dossier'
  } else if (urlPath.startsWith('/clients/') && urlPath !== '/clients/') {
    tier = 'client_entity'
    depthStatus = 'exempt_entity_dossier'
  }

  if (depthStatus === 'failed' || depthStatus === 'pending' || depthStatus === 'below_threshold') {
    aBlockers.push({ url: urlPath, issue: `Content depth below V5.0 threshold (${effectiveHan}/${targetMin})` })
  }

  contentRows.push({
    url: urlPath,
    tier,
    mainHan,
    effectiveHan,
    targetMin,
    status: depthStatus
  })

  urlRows.push({
    url: expectedCanonical,
    path: urlPath,
    tier,
    indexPolicy: IS_INDEXABLE ? 'index,follow' : 'noindex,nofollow(staging)',
    canonical,
    titleLen: title.length,
    descLen: desc.length,
    h1Count: h1Els.length,
    schemas: schemaTypes.join('|'),
    mainHan,
    inSitemap: true
  })
}

// BFS click depth from '/'
const clickDepth = new Map([['/', 0]])
const queue = ['/']
while (queue.length > 0) {
  const cur = queue.shift()
  const d = clickDepth.get(cur)
  for (const nxt of graph.get(cur) || []) {
    if (!clickDepth.has(nxt)) {
      clickDepth.set(nxt, d + 1)
      queue.push(nxt)
    }
  }
}

const unreachablePages = []
const orphanPages = []
for (const p of pathSet) {
  if (p === '/404.html') continue
  if (!clickDepth.has(p)) unreachablePages.push(p)
  if (p !== '/' && (inDegree.get(p) || 0) === 0) orphanPages.push(p)
}
if (unreachablePages.length > 0) aBlockers.push({ url: 'GRAPH', issue: `Unreachable pages from /: ${unreachablePages.join(', ')}` })
if (orphanPages.length > 0) aBlockers.push({ url: 'GRAPH', issue: `Orphan pages (inDegree=0): ${orphanPages.join(', ')}` })

// Sitemap, Robots, RSS, Deployment artifacts
const robotsPath = path.join(DIST_DIR, 'robots.txt')
const sitemapPath = path.join(DIST_DIR, 'sitemap.xml')
const rssPath = path.join(DIST_DIR, 'rss.xml')
const headersPath = path.join(DIST_DIR, '_headers')
const notFoundPath = path.join(DIST_DIR, '404.html')

const robotsContent = fs.existsSync(robotsPath) ? fs.readFileSync(robotsPath, 'utf8') : ''
const sitemapContent = fs.existsSync(sitemapPath) ? fs.readFileSync(sitemapPath, 'utf8') : ''
const rssContent = fs.existsSync(rssPath) ? fs.readFileSync(rssPath, 'utf8') : ''

const sitemapLocs = [...sitemapContent.matchAll(/<loc>(.*?)<\/loc>/g)].map((m) => m[1])
const sitemapUnique = new Set(sitemapLocs)
if (!sitemapContent.includes('<urlset') || sitemapLocs.length !== urlRows.length || sitemapUnique.size !== sitemapLocs.length) {
  sBlockers.push({
    url: '/sitemap.xml',
    issue: `Sitemap count/uniqueness mismatch: locs=${sitemapLocs.length}, unique=${sitemapUnique.size}, expected=${urlRows.length}`
  })
}
for (const loc of sitemapLocs) {
  if (!loc.startsWith(`${DOMAIN}/`)) {
    sBlockers.push({ url: '/sitemap.xml', issue: `Non-canonical domain in sitemap: ${loc}` })
  }
}

if (IS_INDEXABLE) {
  if (!robotsContent.includes('Allow: /') || /Disallow:\s*\/\s*$/m.test(robotsContent) || !robotsContent.includes(`Sitemap: ${DOMAIN}/sitemap.xml`)) {
    sBlockers.push({ url: '/robots.txt', issue: 'Production build robots.txt must Allow: / and declare Sitemap' })
  }
} else {
  bNotices.push('Pre-launch staging lock active: data/site-config.json indexable=false -> robots.txt Disallow: / & meta noindex.')
  if (REQUIRE_PRODUCTION) {
    sBlockers.push({ url: '/robots.txt', issue: '--production flag set while indexable=false' })
  }
}

if (!rssContent.includes('<rss') || !rssContent.includes('atom:link')) {
  aBlockers.push({ url: '/rss.xml', issue: 'RSS feed missing valid <rss> or <atom:link>' })
}
if (!fs.existsSync(headersPath)) bNotices.push('Missing _headers static hosting rule file in dist.')
if (!fs.existsSync(notFoundPath)) aBlockers.push({ url: '/404.html', issue: 'Missing custom 404.html' })

const verifyCfg = SITE_CFG.seoVerification || {}
const unconfiguredPlatforms = Object.entries(verifyCfg)
  .filter(([, val]) => !val)
  .map(([k]) => k)
if (unconfiguredPlatforms.length > 0) {
  bNotices.push(`Search console verification tokens not yet provided (awaiting manual owner config): ${unconfiguredPlatforms.join(', ')}`)
}

// Write CSVs and JSON reports
const inventoryCsv = [
  ['url', 'path', 'tier', 'index_policy', 'canonical', 'title_len', 'desc_len', 'h1_count', 'schemas', 'main_han', 'click_depth', 'in_sitemap'].join(','),
  ...urlRows.map((r) =>
    [
      csvCell(r.url),
      csvCell(r.path),
      csvCell(r.tier),
      csvCell(r.indexPolicy),
      csvCell(r.canonical),
      r.titleLen,
      r.descLen,
      r.h1Count,
      csvCell(r.schemas),
      r.mainHan,
      clickDepth.get(r.path) ?? -1,
      r.inSitemap
    ].join(',')
  )
].join('\n')
fs.writeFileSync(path.join(REPORTS_DIR, 'site-url-inventory.csv'), inventoryCsv + '\n', 'utf8')

const depthCsv = [
  ['url', 'tier', 'main_han', 'effective_han', 'target_min_han', 'status'].join(','),
  ...contentRows.map((r) => [csvCell(r.url), csvCell(r.tier), r.mainHan, r.effectiveHan, r.targetMin, csvCell(r.status)].join(','))
].join('\n')
fs.writeFileSync(path.join(REPORTS_DIR, 'site-content-depth-audit.csv'), depthCsv + '\n', 'utf8')

fs.writeFileSync(
  path.join(REPORTS_DIR, 'content-repair-queue.json'),
  JSON.stringify(
    {
      generatedAt: new Date().toISOString(),
      policy: 'Blocked-evidence brand reviews honestly mark missing measurements instead of fabricating speedtests.',
      items: repairQueue
    },
    null,
    2
  ),
  'utf8'
)

const localPassed = sBlockers.length === 0 && aBlockers.length === 0
const maxDepth = Math.max(...[...clickDepth.values()])

const validationSummary = {
  generatedAt: new Date().toISOString(),
  domain: DOMAIN,
  indexable: IS_INDEXABLE,
  totalIndexedRoutes: urlRows.length,
  quadrants: {
    A_contentDepth: {
      status: pillarReport?.summary?.failedCount === 0 && secondaryReport?.summary?.pendingCount === 0 && tertiaryReport?.summary?.pendingCount === 0 ? 'PASS' : 'CHECK',
      pillarsPassed: `${pillarReport?.summary?.passedCount ?? 'unknown'}/${pillarReport?.summary?.totalPillars ?? 'unknown'}`,
      secondaryPassed: `${secondaryReport?.summary?.passedCount ?? 'unknown'}/${secondaryReport?.summary?.totalApplicableHubs ?? 'unknown'}`,
      tertiaryPassed: `${tertiaryReport?.summary?.passedCount ?? 'unknown'}/${tertiaryReport?.summary?.totalApplicable ?? 'unknown'}`,
      blockedEvidenceReviews: tertiaryReport?.summary?.blockedEvidenceCount ?? repairQueue.length
    },
    B_technicalSeo: {
      status: sBlockers.length === 0 && faqHiddenMismatchCount === 0 && schemaAuthorMissingCount === 0 && breadcrumbRawSlugCount === 0 ? 'PASS' : 'FAIL',
      faqQuestionsChecked: totalFaqQuestions,
      faqHiddenMismatchCount,
      schemaAuthorMissingCount,
      breadcrumbRawSlugCount,
      forbiddenLeakCount,
      sitemapUrlCount: sitemapLocs.length,
      robotsMode: IS_INDEXABLE ? 'allow_all' : 'staging_disallow'
    },
    C_internalLinksAndAssets: {
      status: brokenInternalCount === 0 && unreachablePages.length === 0 && orphanPages.length === 0 && affiliateMissingRelCount === 0 && missingImgAssetCount === 0 && missingAltCount === 0 ? 'PASS' : 'FAIL',
      brokenInternalCount,
      unreachableCount: unreachablePages.length,
      orphanCount: orphanPages.length,
      maxClickDepth: maxDepth,
      affiliateMissingRelCount,
      missingImgAssetCount,
      missingAltCount
    },
    D_deploymentAndPlatforms: {
      status: 'blocked_awaiting_deployment',
      headersFileInDist: fs.existsSync(headersPath),
      custom404InDist: fs.existsSync(notFoundPath),
      seoVerification: Object.fromEntries(Object.entries(verifyCfg).map(([k, v]) => [k, v ? 'configured' : 'unconfigured'])),
      onlineVerification: 'not-run (awaiting production deploy)'
    }
  },
  blockers: {
    S_critical: sBlockers,
    A_high: aBlockers,
    B_notices: bNotices
  },
  localGate: localPassed ? 'PASS' : 'FAIL'
}
fs.writeFileSync(path.join(REPORTS_DIR, 'prelaunch-seo-validation.json'), JSON.stringify(validationSummary, null, 2), 'utf8')

const progressState = {
  project: 'jichangw.blog',
  domain: DOMAIN,
  domainSource: 'data/site-config.json',
  stage: localPassed ? 'local-pass' : 'local-fail',
  nextMilestone: IS_INDEXABLE ? 'awaiting-deployment' : 'awaiting-release-switch-and-deployment',
  updatedAt: new Date().toISOString(),
  localChecks: validationSummary.quadrants,
  pendingManualActions: [
    'Switch data/site-config.json indexable=true (or run SITE_INDEXABLE=true npm run build) when ready to launch publicly',
    'Deploy docs/.vitepress/dist to production host (e.g. Cloudflare Pages) and configure apex/www + trailing-slash 301 rules',
    'Verify live HTTPS status headers for /, /robots.txt, /sitemap.xml, /rss.xml, /404-test',
    'Add Search Console / Bing / Baidu / Shenma verification tokens if using meta verification and submit sitemap.xml'
  ]
}
fs.writeFileSync(path.join(REPORTS_DIR, 'prelaunch-seo-progress.json'), JSON.stringify(progressState, null, 2), 'utf8')

console.log(
  `[PRELAUNCH-SEO] Routes=${urlRows.length} | S=${sBlockers.length} A=${aBlockers.length} Notices=${bNotices.length} | ` +
    `FAQ_hidden=${faqHiddenMismatchCount}/${totalFaqQuestions} | MissingAuthor=${schemaAuthorMissingCount} | RawBreadcrumbs=${breadcrumbRawSlugCount} | ` +
    `BrokenLinks=${brokenInternalCount} | Orphans=${orphanPages.length} | MaxDepth=${maxDepth}`
)

if (!localPassed) {
  console.error('Prelaunch SEO blockers found:')
  ;[...sBlockers, ...aBlockers].slice(0, 20).forEach((b) => console.error(` - [${b.url}] ${b.issue}`))
  process.exit(1)
}
console.log('LOCAL PRELAUNCH SEO GATE PASSED.')
