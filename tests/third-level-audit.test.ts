import { describe, expect, it } from 'vitest'
import { analyzeHtmlContent, countHan } from '../scripts/lib/content-counter.mjs'

describe('Level-3 DOM Content Counter ([data-article-body])', () => {
  it('extracts effective prose inside [data-article-body], excludes tables/code/CTAs/hidden blocks, and strips duplicates', () => {
    const html = `
      <html><body>
        <aside><p>侧边栏目录不应该被计入文章正文字数。</p></aside>
        <main class="jw-article-surface">
          <div data-article-body>
            <h1>光速云深度评测</h1>
            <h2>01｜答案优先核心结论</h2>
            <p>第一段真实有效的原创评测分析文本内容。</p>
            <p>第一段真实有效的原创评测分析文本内容。</p>
            <div data-non-prose><p>非正文交互卡片注释不计入。</p></div>
            <div class="jw-cta-box"><p>商业推广声明不计入。</p></div>
            <table><tr><th>套餐</th><td>轻量版不计入</td></tr></table>
            <pre><code>YAML配置片段说明不计入</code></pre>
            <p hidden>隐藏占位段落绝对不能计入。</p>
            <h2>02｜实测与客户端兼容性</h2>
            <ul><li>真实排错步骤与操作说明应当计入有效正文。</li></ul>
          </div>
        </main>
      </body></html>
    `
    const res = analyzeHtmlContent(html, '[data-article-body]')
    expect(res.found).toBe(true)
    expect(res.ambiguous).toBe(false)
    expect(res.duplicateBlockCount).toBe(1)

    const pHan = countHan('第一段真实有效的原创评测分析文本内容。')
    const liHan = countHan('真实排错步骤与操作说明应当计入有效正文。')
    expect(res.effectiveHan).toBe(pHan + liHan)
    expect(res.rawHan).toBe(pHan * 2 + liHan)
    expect(res.h2Sections.length).toBeGreaterThanOrEqual(2)
  })

  it('rejects missing [data-article-body] container and flags insufficient word count', () => {
    const noContainerHtml = '<main class="jw-article-surface"><p>尚未建立专用容器的旧文章正文。</p></main>'
    const res = analyzeHtmlContent(noContainerHtml, '[data-article-body]')
    expect(res.found).toBe(false)
    expect(res.effectiveHan).toBe(0)

    const shortArticle = '<div data-article-body><h2>短篇</h2><p>仅有少量测试文字。</p></div>'
    const shortRes = analyzeHtmlContent(shortArticle, '[data-article-body]')
    expect(shortRes.found).toBe(true)
    expect(shortRes.effectiveHan).toBeLessThan(10000)
  })
})
