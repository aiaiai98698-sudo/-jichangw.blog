import { parse } from 'node-html-parser'

const EXCLUDE_SELECTORS = [
  'script',
  'style',
  'noscript',
  'svg',
  'pre',
  'code',
  'h1',
  'h2',
  'h3',
  'h4',
  'h5',
  'h6',
  'table',
  'nav',
  'header',
  'footer',
  'aside',
  'button',
  'input',
  'select',
  'textarea',
  '[hidden]',
  '[aria-hidden="true"]',
  '[data-pagefind-ignore]',
  '[data-non-prose]',
  '.jw-cta-box',
  '.jw-topic-grid',
  '.jw-card',
  '.jw-breadcrumb',
  '.jw-tool-card',
  '.jw-ranking-board',
  '.jw-lab-panel',
  '.jw-dir',
  '.jw-client-grid',
  '.sr-only'
]

export function countHan(text) {
  if (!text) return 0
  const m = text.match(/\p{Script=Han}/gu)
  return m ? m.length : 0
}

function normalizeText(text) {
  return text.replace(/\s+/g, ' ').trim()
}

function isHiddenNode(el) {
  const style = (el.getAttribute('style') || '').toLowerCase().replace(/\s+/g, '')
  if (style.includes('display:none') || style.includes('visibility:hidden')) return true
  if (el.hasAttribute('hidden')) return true
  return false
}

/**
 * Extracts readable prose from a target selector inside rendered HTML,
 * removing excluded non-prose DOM nodes, hidden elements, headings, tables,
 * code blocks, and deduplicating identical text blocks.
 */
export function analyzeHtmlContent(html, containerSelector) {
  const root = parse(html)
  const matches = root.querySelectorAll(containerSelector)
  if (matches.length === 0) {
    return {
      found: false,
      ambiguous: false,
      rawHan: 0,
      effectiveHan: 0,
      duplicateBlockCount: 0,
      blockCount: 0,
      h2Sections: []
    }
  }
  if (matches.length > 1) {
    return {
      found: true,
      ambiguous: true,
      rawHan: 0,
      effectiveHan: 0,
      duplicateBlockCount: 0,
      blockCount: 0,
      h2Sections: []
    }
  }

  const container = matches[0]

  // Capture H2 section breakdown before stripping H2 headings
  const h2Sections = []
  let currentSection = { title: '导语与核心答案', rawHan: 0, effectiveHan: 0 }
  const seenBlocks = new Set()
  let rawHan = 0
  let effectiveHan = 0
  let duplicateBlockCount = 0
  let blockCount = 0

  // Clone-like traversal: walk children or remove excluded elements first?
  // First mark hidden nodes and remove excluded subtrees except H2 (we use H2 to split sections)
  const removeSel = EXCLUDE_SELECTORS.filter((s) => s !== 'h2').join(',')
  for (const el of container.querySelectorAll(removeSel)) {
    el.remove()
  }
  for (const el of container.querySelectorAll('*')) {
    if (isHiddenNode(el)) el.remove()
  }

  // Extract prose blocks (p, li, blockquote, figcaption, dd) in document order, tracking H2 boundaries
  const walkerNodes = container.querySelectorAll('h2, p, li, blockquote')
  for (const node of walkerNodes) {
    if (node.tagName === 'H2') {
      if (currentSection.rawHan > 0 || currentSection.title !== '导语与核心答案') {
        h2Sections.push(currentSection)
      }
      currentSection = { title: normalizeText(node.text), rawHan: 0, effectiveHan: 0 }
      continue
    }
    // Skip nested <p> inside <li> or <blockquote> to prevent double counting
    if (node.tagName === 'P' && node.closest('li, blockquote')) continue
    if (node.tagName === 'LI' && node.closest('blockquote')) continue

    const text = normalizeText(node.text)
    if (!text) continue
    const han = countHan(text)
    if (han === 0) continue

    blockCount++
    rawHan += han
    currentSection.rawHan += han

    const dedupKey = text.replace(/[\s，。；：、！？（）()《》“”"']/g, '')
    if (seenBlocks.has(dedupKey)) {
      duplicateBlockCount++
      continue
    }
    seenBlocks.add(dedupKey)
    effectiveHan += han
    currentSection.effectiveHan += han
  }
  h2Sections.push(currentSection)

  return {
    found: true,
    ambiguous: false,
    rawHan,
    effectiveHan,
    duplicateBlockCount,
    blockCount,
    h2Sections
  }
}
