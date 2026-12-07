export function countHan(text: string): number
export function analyzeHtmlContent(
  html: string,
  containerSelector: string
): {
  found: boolean
  ambiguous: boolean
  rawHan: number
  effectiveHan: number
  duplicateBlockCount: number
  blockCount: number
  h2Sections: Array<{ title: string; rawHan: number; effectiveHan: number }>
}
