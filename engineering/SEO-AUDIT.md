# SEO-AUDIT.md — 机场王（jichangw.blog）技术 SEO / GEO / AEO 审计报告

> 审计时间：2026-12-07｜构建版本：`docs/.vitepress/dist/`

## 1. 全站索引与结构审计（脚本实测）
- **HTML 生成页面**：`182` 个（含 `181` 个规范公开页 + `1` 个 `404.html`）
- **索引开关控制**：`data/site-config.json` 中 `indexable: false`
  - 所有公开页面当前输出 `<meta name="robots" content="noindex, nofollow">`
  - `docs/.vitepress/dist/robots.txt` 当前为 `Disallow: /`
- **规范化（Canonical）与唯一性**：全站 181 个公开页均具备唯一 `<title>`、唯一 `<meta name="description">`、唯一 `<h1>` 及 `https://jichangw.blog/.../` 目录型 `<link rel="canonical">`（`audit-site.mjs` 0 错误、0 重复、0 警告）。
- **结构化数据（JSON-LD）**：181/181 公开页注入有效 JSON-LD（含 `Organization`、`WebSite`、`BreadcrumbList`、`Article`/`TechArticle`/`CollectionPage`/`Dataset`/`WebApplication` 及适用页面的 `FAQPage`）。
- **Sitemap & RSS**：`/sitemap.xml` 收录 181 条规范 URL；`/rss.xml` 收录 30 条重点评测与学院文章。
- **Pagefind 中文分词检索**：`Pagefind v1.6.0 (Extended)` 成功索引 `181 pages`、`13,167 words`（语言 `zh-cn`），排除页眉/页脚/重复 CTA（`data-pagefind-ignore`），仅索引正文（`data-pagefind-body`）。

## 2. 关键词与 GEO 资产说明
- **关键词研究数量**：`130` 组（覆盖核心大词、商业词、33 家品牌词、24 款客户端词、场景词、线路性能及排障词）。
- **实时搜索量 / KD 限制**：因本项目以离线构建交付、未联网抓包第三方商业词库，真实搜索量与 KD 标注为 `待联网核实(offline)`，不伪造搜索量数字。
- **GEO 自然语言问题库**：`42` 条（`research/geo-question-bank.json`），采用 Answer-First 结构融入相关页面与 FAQ。
