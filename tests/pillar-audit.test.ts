import { describe, expect, it } from 'vitest'
import { analyzeHtmlContent, countHan } from '../scripts/lib/content-counter.mjs'

describe('DOM Content Counter (Pillar & Secondary Audits)', () => {
  it('excludes navigation, cards, code, tables, hidden text, headings and deduplicates repeated paragraphs', () => {
    const sampleHtml = `
      <html><body>
        <header><nav><a href="/">机场王导航不计入</a></nav></header>
        <main>
          <div data-pillar-body>
            <h1>主标题不算正文</h1>
            <h2>第一章</h2>
            <p>这是真实有效的原创中文正文内容。</p>
            <p>这是真实有效的原创中文正文内容。</p>
            <p style="display: none">隐藏的文字绝对不能被计入。</p>
            <div class="jw-cta-box"><p>商业广告声明不计入。</p></div>
            <div class="jw-card"><p>卡片摘要不计入。</p></div>
            <pre><code>中文注释在代码块里也不计入</code></pre>
            <table><tr><th>表头</th><td>表格单元格不计入</td></tr></table>
            <h2>第二章</h2>
            <ul><li>列表里的实质性知识条目应当计入。</li></ul>
          </div>
        </main>
        <footer><p>页脚版权声明不计入。</p></footer>
      </body></html>
    `
    const res = analyzeHtmlContent(sampleHtml, '[data-pillar-body]')
    expect(res.found).toBe(true)
    expect(res.ambiguous).toBe(false)
    expect(res.duplicateBlockCount).toBe(1)

    const expectedP1 = countHan('这是真实有效的原创中文正文内容。')
    const expectedLi = countHan('列表里的实质性知识条目应当计入。')
    expect(res.effectiveHan).toBe(expectedP1 + expectedLi)
    expect(res.rawHan).toBe(expectedP1 * 2 + expectedLi)
  })

  it('flags missing or ambiguous containers', () => {
    expect(analyzeHtmlContent('<div>无容器</div>', '[data-pillar-body]').found).toBe(false)
    expect(
      analyzeHtmlContent('<div data-pillar-body>甲</div><div data-pillar-body>乙</div>', '[data-pillar-body]')
        .ambiguous
    ).toBe(true)
  })
})
