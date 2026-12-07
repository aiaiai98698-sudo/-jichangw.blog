#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { analyzeHtmlContent } from './lib/content-counter.mjs'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const DIST_DIR = path.join(ROOT, 'docs', '.vitepress', 'dist')
const REPORTS_DIR = path.join(ROOT, 'reports')
fs.mkdirSync(REPORTS_DIR, { recursive: true })

const PILLARS = [
  { url: '/recommend/', name: '机场推荐', priority: 'S', targetMinHan: 10000, recommendedRange: '12000-18000' },
  { url: '/pricing/', name: '价格研究', priority: 'S', targetMinHan: 10000, recommendedRange: '12000-16000' },
  { url: '/ranking/', name: '机场排行榜', priority: 'S', targetMinHan: 10000, recommendedRange: '12000-16000' },
  { url: '/reviews/', name: '深度评测总览', priority: 'A', targetMinHan: 10000, recommendedRange: '11000-15000' },
  { url: '/scenarios/', name: '场景指南', priority: 'A', targetMinHan: 10000, recommendedRange: '11000-15000' },
  { url: '/clients/', name: '客户端百科总库', priority: 'A', targetMinHan: 10000, recommendedRange: '11000-15000' },
  { url: '/academy/', name: '网络学院总门户', priority: 'B', targetMinHan: 10000, recommendedRange: '11000-15000' }
]

const onlyUrl = process.argv.find((a) => a.startsWith('--url='))?.split('=')[1] || null
const reportOnly = process.argv.includes('--report-only')

const targets = onlyUrl ? PILLARS.filter((p) => p.url === onlyUrl) : PILLARS
if (targets.length === 0) {
  console.error(`Unknown pillar url: ${onlyUrl}`)
  process.exit(1)
}

const results = []
let failed = false

for (const p of targets) {
  const relHtml = path.join(p.url.replace(/^\/|\/$/g, ''), 'index.html')
  const fullHtmlPath = path.join(DIST_DIR, relHtml)
  if (!fs.existsSync(fullHtmlPath)) {
    results.push({ ...p, status: 'missing_artifact', effectiveHan: 0, rawHan: 0, remainingHan: p.targetMinHan })
    failed = true
    continue
  }

  const html = fs.readFileSync(fullHtmlPath, 'utf8')
  const res = analyzeHtmlContent(html, '[data-pillar-body]')
  const remainingHan = Math.max(0, p.targetMinHan - res.effectiveHan)
  const passed = res.found && !res.ambiguous && res.effectiveHan >= p.targetMinHan

  if (!passed) failed = true

  results.push({
    url: p.url,
    name: p.name,
    priority: p.priority,
    targetMinHan: p.targetMinHan,
    recommendedRange: p.recommendedRange,
    artifactPath: `docs/.vitepress/dist/${relHtml}`,
    containerFound: res.found,
    containerAmbiguous: res.ambiguous,
    rawHan: res.rawHan,
    effectiveHan: res.effectiveHan,
    duplicateBlockCount: res.duplicateBlockCount,
    remainingHan,
    passed,
    status: passed ? 'passed' : 'below_threshold',
    h2Sections: res.h2Sections
  })

  console.log(
    `[${passed ? 'PASS' : 'FAIL'}] ${p.url.padEnd(13)} | effective=${String(res.effectiveHan).padStart(6)} | raw=${String(res.rawHan).padStart(6)} | dup=${res.duplicateBlockCount} | gap=${remainingHan}`
  )
}

if (!onlyUrl) {
  fs.writeFileSync(
    path.join(REPORTS_DIR, 'pillar-content-count.json'),
    JSON.stringify(
      {
        generatedAt: new Date().toISOString(),
        method: 'node-html-parser DOM extraction on [data-pillar-body], excluding headings/tables/code/cards/hidden/duplicate blocks, counting Unicode Script=Han',
        summary: {
          totalPillars: results.length,
          passedCount: results.filter((r) => r.passed).length,
          failedCount: results.filter((r) => !r.passed).length
        },
        pillars: results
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
