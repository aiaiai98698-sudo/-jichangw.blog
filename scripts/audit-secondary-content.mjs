#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { analyzeHtmlContent } from './lib/content-counter.mjs'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const DIST_DIR = path.join(ROOT, 'docs', '.vitepress', 'dist')
const REPORTS_DIR = path.join(ROOT, 'reports')
const DATA_DIR = path.join(ROOT, 'data')
fs.mkdirSync(REPORTS_DIR, { recursive: true })

const clients = JSON.parse(fs.readFileSync(path.join(DATA_DIR, 'clients.json'), 'utf8'))

// 40 Applicable Topic Hubs (minimum 10,000 deduplicated effective Han characters)
const TOPIC_HUBS = [
  // /recommend/* (12)
  { url: '/recommend/value/', parent: '/recommend/', name: '高性价比机场推荐', priority: 'S', targetMinHan: 10000 },
  { url: '/recommend/stable/', parent: '/recommend/', name: '稳定机场与风险控制', priority: 'S', targetMinHan: 10000 },
  { url: '/recommend/clash/', parent: '/recommend/', name: 'Clash 兼容机场推荐', priority: 'S', targetMinHan: 10000 },
  { url: '/recommend/beginner/', parent: '/recommend/', name: '新手机场入门选择', priority: 'A', targetMinHan: 10000 },
  { url: '/recommend/established/', parent: '/recommend/', name: '老牌机场档案研究', priority: 'A', targetMinHan: 10000 },
  { url: '/recommend/iepl/', parent: '/recommend/', name: 'IEPL / IPLC 专线机场', priority: 'A', targetMinHan: 10000 },
  { url: '/recommend/high-speed/', parent: '/recommend/', name: '高速节点与大带宽', priority: 'B', targetMinHan: 10000 },
  { url: '/recommend/large-traffic/', parent: '/recommend/', name: '大流量与重度视频', priority: 'B', targetMinHan: 10000 },
  { url: '/recommend/multi-device/', parent: '/recommend/', name: '多设备与软路由家庭', priority: 'B', targetMinHan: 10000 },
  { url: '/recommend/backup/', parent: '/recommend/', name: '备用机场与一次性包', priority: 'B', targetMinHan: 10000 },
  { url: '/recommend/free-research/', parent: '/recommend/', name: '免费与超低价机场研究', priority: 'C', targetMinHan: 10000 },
  { url: '/recommend/vpn-vs-airport/', parent: '/recommend/', name: 'VPN 与机场怎么选', priority: 'B', targetMinHan: 10000 },
  // /ranking/* (7 applicable; editorial is exception)
  { url: '/ranking/monthly-price/', parent: '/ranking/', name: '月付入门门槛客观榜', priority: 'S', targetMinHan: 10000 },
  { url: '/ranking/annual-price/', parent: '/ranking/', name: '年付实付门槛客观榜', priority: 'S', targetMinHan: 10000 },
  { url: '/ranking/unit-cost/', parent: '/ranking/', name: '每GB单位成本客观榜', priority: 'A', targetMinHan: 10000 },
  { url: '/ranking/large-traffic/', parent: '/ranking/', name: '大流量套餐客观榜', priority: 'B', targetMinHan: 10000 },
  { url: '/ranking/one-time/', parent: '/ranking/', name: '不限时一次性包客观榜', priority: 'B', targetMinHan: 10000 },
  { url: '/ranking/client-compat/', parent: '/ranking/', name: '客户端兼容性核实榜', priority: 'A', targetMinHan: 10000 },
  { url: '/ranking/evidence-coverage/', parent: '/ranking/', name: '数据与证据完整度榜', priority: 'B', targetMinHan: 10000 },
  // /pricing/* (6 applicable; guangsuyun is brand conversion page, /pricing/all/ is pure search table)
  { url: '/pricing/monthly/', parent: '/pricing/', name: '月付套餐专题', priority: 'S', targetMinHan: 10000 },
  { url: '/pricing/annual/', parent: '/pricing/', name: '年付套餐专题', priority: 'S', targetMinHan: 10000 },
  { url: '/pricing/one-time/', parent: '/pricing/', name: '不限时一次性流量包专题', priority: 'A', targetMinHan: 10000 },
  { url: '/pricing/low-budget/', parent: '/pricing/', name: '20-30元低预算专题', priority: 'A', targetMinHan: 10000 },
  { url: '/pricing/large-traffic/', parent: '/pricing/', name: '500GB+大流量套餐研究', priority: 'B', targetMinHan: 10000 },
  { url: '/pricing/coupons/', parent: '/pricing/', name: '优惠码与折扣排除台账', priority: 'B', targetMinHan: 10000 },
  // /scenarios/* (10)
  { url: '/scenarios/ai-office/', parent: '/scenarios/', name: 'AI办公网络选型专题', priority: 'S', targetMinHan: 10000 },
  { url: '/scenarios/chatgpt/', parent: '/scenarios/', name: 'ChatGPT / OpenAI 节点适配', priority: 'S', targetMinHan: 10000 },
  { url: '/scenarios/claude/', parent: '/scenarios/', name: 'Claude 与编程网络', priority: 'A', targetMinHan: 10000 },
  { url: '/scenarios/gemini/', parent: '/scenarios/', name: 'Google Gemini 解锁分化研究', priority: 'A', targetMinHan: 10000 },
  { url: '/scenarios/netflix/', parent: '/scenarios/', name: 'Netflix 与流媒体解锁', priority: 'A', targetMinHan: 10000 },
  { url: '/scenarios/youtube/', parent: '/scenarios/', name: 'YouTube 4K 与送中排查', priority: 'B', targetMinHan: 10000 },
  { url: '/scenarios/disney-plus/', parent: '/scenarios/', name: 'Disney+ 区域差异研究', priority: 'C', targetMinHan: 10000 },
  { url: '/scenarios/tiktok/', parent: '/scenarios/', name: 'TikTok 跨区与直播边界', priority: 'A', targetMinHan: 10000 },
  { url: '/scenarios/multi-device/', parent: '/scenarios/', name: '跨设备与家庭软路由方案', priority: 'B', targetMinHan: 10000 },
  { url: '/scenarios/vpn-accelerator/', parent: '/scenarios/', name: '商业VPN与游戏加速器边界', priority: 'C', targetMinHan: 10000 },
  // /clients/* 6 platforms (24 single client pages are Entity exceptions)
  { url: '/clients/windows/', parent: '/clients/', name: 'Windows 代理客户端指南', priority: 'S', targetMinHan: 10000 },
  { url: '/clients/macos/', parent: '/clients/', name: 'macOS 苹果电脑客户端指南', priority: 'A', targetMinHan: 10000 },
  { url: '/clients/android/', parent: '/clients/', name: 'Android 安卓客户端指南', priority: 'A', targetMinHan: 10000 },
  { url: '/clients/ios/', parent: '/clients/', name: 'iPhone / iPad 客户端指南', priority: 'S', targetMinHan: 10000 },
  { url: '/clients/linux/', parent: '/clients/', name: 'Linux 桌面与主机客户端指南', priority: 'C', targetMinHan: 10000 },
  { url: '/clients/openwrt/', parent: '/clients/', name: 'OpenWrt 与软路由客户端指南', priority: 'A', targetMinHan: 10000 }
]

const EXCEPTIONS = [
  { url: '/pricing/all/', reason: '纯全库 225 条套餐交互检索表（Pure Data Table），按实际交互检索用途建设' },
  { url: '/pricing/guangsuyun/', reason: '光速云品牌专属商业价格与套餐转化页（Conversion/Entity Page），非行业二级 Topic Hub' },
  { url: '/ranking/editorial/', reason: '14 家商业合作展示名单页（Editorial Showcase），按透明披露用途建设，严禁扩写冒充客观知识枢纽' },
  ...clients.map((c) => ({
    url: `/clients/${c.slug}/`,
    reason: `单款客户端软件实体百科页（Entity Page: ${c.name}），按第 03/09.1 节实体资料定位建设`
  }))
]

const onlyUrl = process.argv.find((a) => a.startsWith('--url='))?.split('=')[1] || null
const reportOnly = process.argv.includes('--report-only')

const targets = onlyUrl ? TOPIC_HUBS.filter((t) => t.url === onlyUrl) : TOPIC_HUBS
if (onlyUrl && targets.length === 0) {
  console.error(`Unknown secondary topic url: ${onlyUrl}`)
  process.exit(1)
}

const results = []
let failed = false

for (const t of targets) {
  const relHtml = path.join(t.url.replace(/^\/|\/$/g, ''), 'index.html')
  const fullHtmlPath = path.join(DIST_DIR, relHtml)
  if (!fs.existsSync(fullHtmlPath)) {
    results.push({ ...t, status: 'missing_artifact', rawHan: 0, effectiveHan: 0, remainingHan: t.targetMinHan, passed: false })
    failed = true
    continue
  }
  const html = fs.readFileSync(fullHtmlPath, 'utf8')
  // Try [data-topic-content], fall back to .jw-article-surface for baseline count if not yet upgraded
  let res = analyzeHtmlContent(html, '[data-topic-content]')
  const hasTopicContainer = res.found
  if (!res.found) {
    res = analyzeHtmlContent(html, '.jw-article-surface')
  }
  const effectiveHan = hasTopicContainer ? res.effectiveHan : 0
  const baselineHan = res.effectiveHan
  const remainingHan = Math.max(0, t.targetMinHan - effectiveHan)
  const passed = hasTopicContainer && !res.ambiguous && effectiveHan >= t.targetMinHan
  if (!passed) failed = true

  results.push({
    ...t,
    artifactPath: `docs/.vitepress/dist/${relHtml}`,
    hasTopicContainer,
    baselineOrSurfaceHan: baselineHan,
    rawHan: hasTopicContainer ? res.rawHan : baselineHan,
    effectiveHan,
    duplicateBlockCount: res.duplicateBlockCount,
    remainingHan,
    passed,
    status: passed ? 'passed' : 'pending_upgrade'
  })

  if (onlyUrl || passed) {
    console.log(
      `[${passed ? 'PASS' : 'PENDING'}] ${t.url.padEnd(28)} | effective=${String(effectiveHan).padStart(6)} | surfaceBaseline=${String(baselineHan).padStart(5)} | gap=${remainingHan}`
    )
  }
}

if (!onlyUrl) {
  const passedCount = results.filter((r) => r.passed).length
  const pendingCount = results.length - passedCount
  console.log(`Summary: ${results.length} Topic Hubs | PASSED=${passedCount} | PENDING=${pendingCount} | EXCEPTIONS=${EXCEPTIONS.length}`)
  fs.writeFileSync(
    path.join(REPORTS_DIR, 'secondary-content-count.json'),
    JSON.stringify(
      {
        generatedAt: new Date().toISOString(),
        summary: {
          totalApplicableHubs: results.length,
          passedCount,
          pendingCount,
          exceptionCount: EXCEPTIONS.length
        },
        hubs: results,
        exceptions: EXCEPTIONS
      },
      null,
      2
    ),
    'utf8'
  )
}

if (failed && !reportOnly) {
  process.exit(1)
}
