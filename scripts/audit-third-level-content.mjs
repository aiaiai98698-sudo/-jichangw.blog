#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { parse } from 'node-html-parser'
import { analyzeHtmlContent, countHan } from './lib/content-counter.mjs'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const DIST_DIR = path.join(ROOT, 'docs', '.vitepress', 'dist')
const DOCS_DIR = path.join(ROOT, 'docs')
const REPORTS_DIR = path.join(ROOT, 'reports')
const DATA_DIR = path.join(ROOT, 'data')
fs.mkdirSync(REPORTS_DIR, { recursive: true })

const brands = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'brands.json'), 'utf8'))
const plans = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'plans.json'), 'utf8'))

const planCountByBrand = {}
for (const p of plans) {
  planCountByBrand[p.brandSlug] = (planCountByBrand[p.brandSlug] || 0) + 1
}

const ACADEMY_PRIORITIES = {
  'iepl-vs-iplc': { priority: 'S', parent: '/recommend/iepl/', primaryKeyword: 'IEPL与IPLC专线区别' },
  'airport-vs-vpn': { priority: 'S', parent: '/recommend/vpn-vs-airport/', primaryKeyword: '机场与VPN区别' },
  'protocols-guide': { priority: 'S', parent: '/clients/', primaryKeyword: 'VLESS与Trojan与AnyTLS协议对比' },
  'client-kernels-explained': { priority: 'S', parent: '/clients/', primaryKeyword: 'Mihomo与Xray与sing-box内核区别' },
  'system-proxy-vs-tun': { priority: 'S', parent: '/clients/windows/', primaryKeyword: '系统代理与TUN模式区别' },
  'native-ip-vs-shared-ip': { priority: 'S', parent: '/scenarios/chatgpt/', primaryKeyword: '原生IP与机房IP区别' },
  'monthly-reset-vs-onetime': { priority: 'S', parent: '/pricing/one-time/', primaryKeyword: '月重置与一次性不限时流量区别' },
  'troubleshooting-timeout': { priority: 'S', parent: '/clients/', primaryKeyword: '机场节点全部超时排查' },
  'airport-subscription-basics': { priority: 'A', parent: '/recommend/beginner/', primaryKeyword: '机场订阅导入使用教程' },
  'bandwidth-vs-download-speed': { priority: 'A', parent: '/recommend/high-speed/', primaryKeyword: '网络带宽Mbps与下载速度MB/s换算' },
  'bgp-transit-vs-direct': { priority: 'A', parent: '/recommend/iepl/', primaryKeyword: 'BGP中转与直连线路区别' },
  'client-compatibility-guide': { priority: 'A', parent: '/ranking/client-compat/', primaryKeyword: '代理客户端订阅兼容性' },
  'consumer-risk-guide': { priority: 'A', parent: '/recommend/stable/', primaryKeyword: '机场跑路风险与长期订阅避坑' },
  'dns-configuration': { priority: 'A', parent: '/clients/', primaryKeyword: 'Fake-IP与Redir-Host DNS防泄露' },
  'latency-jitter-packet-loss': { priority: 'A', parent: '/recommend/high-speed/', primaryKeyword: '机场延迟抖动与丢包率怎么看' },
  'network-congestion-peak': { priority: 'A', parent: '/recommend/stable/', primaryKeyword: '晚高峰网络拥塞测速真相' },
  'node-regions-latency': { priority: 'B', parent: '/scenarios/', primaryKeyword: '香港日本新加坡节点延迟选择' },
  'software-security-privacy': { priority: 'A', parent: '/clients/', primaryKeyword: '第三方代理软件安全与隐私' },
  'subscription-management': { priority: 'B', parent: '/recommend/backup/', primaryKeyword: '多机场订阅管理与规则覆写' },
  'traffic-multiplier': { priority: 'A', parent: '/pricing/monthly/', primaryKeyword: '机场流量倍率计算方法' }
}

const COMPARE_META = {
  'guangsuyun-vs-twilight': { name: '光速云 vs 暮光加速 对比', priority: 'S', parent: '/compare/', primaryKeyword: '光速云和暮光加速哪个好' },
  'guangsuyun-vs-flycat': { name: '光速云 vs 飞猫云 对比', priority: 'S', parent: '/compare/', primaryKeyword: '光速云和飞猫云对比' },
  'guangsuyun-vs-breezenet': { name: '光速云 vs 微风网络 对比', priority: 'A', parent: '/compare/', primaryKeyword: '光速云和微风网络哪个划算' },
  'guangsuyun-vs-xingdaomeng': { name: '光速云 vs 星岛梦 对比', priority: 'A', parent: '/compare/', primaryKeyword: '光速云和星岛梦对比' }
}

function getReviewPriority(brand) {
  if (brand.isPrimaryPromote) return 'S'
  if (brand.commercialRank && brand.commercialRank <= 6) return 'S'
  if (brand.commercialRank) return 'A'
  return 'B'
}

const applicableTargets = []
const blockedEvidence = []
const exceptions = []

// 1. 33 Brand Reviews & 33 Brand Entity Dossiers
for (const b of brands) {
  const plansCount = planCountByBrand[b.slug] || 0
  const reviewUrl = `/reviews/${b.slug}/`
  const brandUrl = `/brands/${b.slug}/`

  exceptions.push({
    url: brandUrl,
    type: 'brand-entity',
    name: `${b.name} 品牌事实档案`,
    reason: '纯品牌实体事实与结构化参数档案（Entity Dossier），与 /reviews/ 深度评测明确分工，不重复万字评测正文'
  })

  if (b.operatingStatus === 'historical') {
    blockedEvidence.push({
      id: `rev-${b.slug}`,
      url: reviewUrl,
      type: 'brand-review',
      name: `${b.name} 深度评测`,
      parent: '/reviews/',
      primaryKeyword: `${b.name}机场评测`,
      priority: 'C',
      targetMinHan: 0,
      targetGoalHan: 0,
      planCount: plansCount,
      blockReason: 'historical_brand',
      blockDetail: '原始资料标为 historical 历史档案，未核实当前在售状态，严禁编造现行评测或强行凑万字。'
    })
    continue
  }

  if (plansCount === 0) {
    blockedEvidence.push({
      id: `rev-${b.slug}`,
      url: reviewUrl,
      type: 'brand-review',
      name: `${b.name} 深度评测`,
      parent: '/reviews/',
      primaryKeyword: `${b.name}机场怎么样`,
      priority: b.commercialRank ? 'B' : 'C',
      targetMinHan: 0,
      targetGoalHan: 0,
      planCount: 0,
      blockReason: 'missing_plan_table',
      blockDetail: '原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。'
    })
    continue
  }

  applicableTargets.push({
    id: `rev-${b.slug}`,
    url: reviewUrl,
    type: 'brand-review',
    name: `${b.name} 深度评测`,
    parent: '/reviews/',
    primaryKeyword: `${b.name}机场评测`,
    priority: getReviewPriority(b),
    targetMinHan: b.isPrimaryPromote ? 20000 : 10000,
    targetGoalHan: b.isPrimaryPromote ? 24000 : 14000,
    commercialRank: b.commercialRank,
    planCount: plansCount
  })
}

// 2. 4 Comparison Pages
const compareSlugs = fs
  .readdirSync(path.join(DOCS_DIR, 'compare'), { withFileTypes: true })
  .filter((d) => d.isDirectory())
  .map((d) => d.name)
  .sort()

for (const slug of compareSlugs) {
  const meta = COMPARE_META[slug] || { name: `${slug} 对比`, priority: 'B', parent: '/compare/', primaryKeyword: slug }
  applicableTargets.push({
    id: `cmp-${slug}`,
    url: `/compare/${slug}/`,
    type: 'comparison',
    name: meta.name,
    parent: meta.parent,
    primaryKeyword: meta.primaryKeyword,
    priority: meta.priority,
    targetMinHan: 10000,
    targetGoalHan: 14000
  })
}

// 3. 20 Academy Long-Tail Articles
const academySlugs = fs
  .readdirSync(path.join(DOCS_DIR, 'academy'), { withFileTypes: true })
  .filter((d) => d.isDirectory())
  .map((d) => d.name)
  .sort()

for (const slug of academySlugs) {
  const meta = ACADEMY_PRIORITIES[slug] || { priority: 'B', parent: '/academy/', primaryKeyword: slug }
  applicableTargets.push({
    id: `aca-${slug}`,
    url: `/academy/${slug}/`,
    type: 'academy-article',
    name: slug,
    parent: meta.parent,
    primaryKeyword: meta.primaryKeyword,
    priority: meta.priority,
    targetMinHan: 10000,
    targetGoalHan: 13000
  })
}

function estimateSourceHan(mdPath) {
  if (!fs.existsSync(mdPath)) return 0
  const raw = fs.readFileSync(mdPath, 'utf8')
  const withoutFrontmatter = raw.replace(/^---[\s\S]*?---\s*/, '')
  return countHan(withoutFrontmatter)
}

function extractParagraphFingerprints(html) {
  const root = parse(html)
  const container = root.querySelector('[data-article-body]')
  if (!container) return []
  const out = []
  for (const node of container.querySelectorAll('p, li')) {
    if (node.closest('.jw-cta-box, .jw-card, table, pre, code, [data-non-prose]')) continue
    const t = node.text.replace(/\s+/g, ' ').trim()
    const han = countHan(t)
    if (han >= 24) {
      out.push(t.replace(/[\s，。；：、！？（）()《》“”"']/g, ''))
    }
  }
  return out
}

const onlyUrl = process.argv.find((a) => a.startsWith('--url='))?.split('=')[1] || null
const reportOnly = process.argv.includes('--report-only')

const targets = onlyUrl ? applicableTargets.filter((t) => t.url === onlyUrl) : applicableTargets
if (onlyUrl && targets.length === 0) {
  console.error(`Unknown or non-applicable Level-3 url: ${onlyUrl}`)
  process.exit(1)
}

const results = []
let failed = false
const crossPageMap = new Map()

for (const t of targets) {
  const relHtml = path.join(t.url.replace(/^\/|\/$/g, ''), 'index.html')
  const fullHtmlPath = path.join(DIST_DIR, relHtml)
  const sourceMdPath = path.join(DOCS_DIR, t.url.replace(/^\/|\/$/g, ''), 'index.md')
  const sourceEstHan = estimateSourceHan(sourceMdPath)

  if (!fs.existsSync(fullHtmlPath)) {
    results.push({
      ...t,
      sourcePath: `docs/${t.url.replace(/^\/|\/$/g, '')}/index.md`,
      artifactPath: `docs/.vitepress/dist/${relHtml}`,
      hasArticleBody: false,
      sourceEstHan,
      baselineOrSurfaceHan: 0,
      rawHan: 0,
      effectiveHan: 0,
      duplicateBlockCount: 0,
      crossPageDupCount: 0,
      remainingHan: t.targetMinHan,
      passed: false,
      status: 'missing_artifact'
    })
    failed = true
    continue
  }

  const html = fs.readFileSync(fullHtmlPath, 'utf8')
  let res = analyzeHtmlContent(html, '[data-article-body]')
  const hasArticleBody = res.found
  if (!res.found) {
    res = analyzeHtmlContent(html, '.jw-article-surface')
  }

  const effectiveHan = hasArticleBody ? res.effectiveHan : 0
  const baselineOrSurfaceHan = res.effectiveHan
  const remainingHan = Math.max(0, t.targetMinHan - effectiveHan)

  let crossPageDupCount = 0
  if (hasArticleBody) {
    for (const fp of extractParagraphFingerprints(html)) {
      const prev = crossPageMap.get(fp)
      if (prev && prev !== t.url) {
        crossPageDupCount++
      } else if (!prev) {
        crossPageMap.set(fp, t.url)
      }
    }
  }

  const passed = hasArticleBody && !res.ambiguous && effectiveHan >= t.targetMinHan && crossPageDupCount === 0
  if (!passed) failed = true

  results.push({
    ...t,
    sourcePath: `docs/${t.url.replace(/^\/|\/$/g, '')}/index.md`,
    artifactPath: `docs/.vitepress/dist/${relHtml}`,
    hasArticleBody,
    sourceEstHan,
    baselineOrSurfaceHan,
    rawHan: hasArticleBody ? res.rawHan : baselineOrSurfaceHan,
    effectiveHan,
    duplicateBlockCount: res.duplicateBlockCount,
    crossPageDupCount,
    remainingHan,
    passed,
    status: passed ? 'word_count_passed' : 'needs_expansion'
  })

  if (onlyUrl || passed) {
    console.log(
      `[${passed ? 'PASS' : 'PENDING'}] ${t.url.padEnd(36)} | eff=${String(effectiveHan).padStart(6)} | base=${String(baselineOrSurfaceHan).padStart(5)} | min=${t.targetMinHan} | gap=${remainingHan} | dup=${res.duplicateBlockCount}/${crossPageDupCount}`
    )
  }
}

if (!onlyUrl) {
  const passedCount = results.filter((r) => r.passed).length
  const pendingCount = results.length - passedCount
  console.log(
    `Summary: ${results.length} Applicable Level-3 Pages | PASSED=${passedCount} | PENDING=${pendingCount} | BLOCKED_EVIDENCE=${blockedEvidence.length} | EXCEPTIONS=${exceptions.length}`
  )

  const auditPayload = {
    generatedAt: new Date().toISOString(),
    summary: {
      totalApplicable: results.length,
      passedCount,
      pendingCount,
      blockedEvidenceCount: blockedEvidence.length,
      exceptionCount: exceptions.length
    },
    pages: results,
    blockedEvidence,
    exceptions
  }
  fs.writeFileSync(path.join(REPORTS_DIR, 'third-level-content-audit.json'), JSON.stringify(auditPayload, null, 2), 'utf8')

  const csvHeader = [
    'id',
    'url',
    'type',
    'priority',
    'primaryKeyword',
    'targetMinHan',
    'targetGoalHan',
    'sourceEstHan',
    'baselineOrSurfaceHan',
    'rawHan',
    'effectiveHan',
    'remainingHan',
    'duplicateBlockCount',
    'crossPageDupCount',
    'hasArticleBody',
    'status',
    'sourcePath',
    'artifactPath'
  ].join(',')
  const csvEsc = (v) => `"${String(v ?? '').replace(/"/g, '""')}"`
  const csvRows = results.map((r) =>
    [
      r.id,
      r.url,
      r.type,
      r.priority,
      r.primaryKeyword,
      r.targetMinHan,
      r.targetGoalHan,
      r.sourceEstHan,
      r.baselineOrSurfaceHan,
      r.rawHan,
      r.effectiveHan,
      r.remainingHan,
      r.duplicateBlockCount,
      r.crossPageDupCount,
      r.hasArticleBody,
      r.status,
      r.sourcePath,
      r.artifactPath
    ]
      .map(csvEsc)
      .join(',')
  )
  fs.writeFileSync(path.join(REPORTS_DIR, 'third-level-content-length.csv'), [csvHeader, ...csvRows].join('\n') + '\n', 'utf8')
}

if (failed && !reportOnly) {
  process.exit(1)
}
