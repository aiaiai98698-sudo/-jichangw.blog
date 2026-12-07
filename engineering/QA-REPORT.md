# QA-REPORT.md — 机场王全站质量与构建验收报告

> 验收日期：2026-12-07｜结论：本地开发、静态构建、自动化审计与浏览器实测均已通过（当前处于未授权上线保护状态）。

## 1. 自动化构建与测试结果
| 检查项目 | 执行命令 | 实测结果 |
|---|---|---|
| TypeScript 类型校验 | `npm run typecheck` | 通过（0 errors） |
| Vitest 数据与计算边界单测 | `npm run test` | 通过（1 文件 / 11 用例全部 PASS，含 0/负数/NaN/无结果与隔离验证） |
| 生产构建 + Sitemap/Robots/RSS + Pagefind | `npm run build` | 通过（VitePress 6.15s + Pagefind 0.727s，索引 181 页 / 13,167 词） |
| 全站 SEO/内容/死链/防泄露审计 | `npm run verify` | 通过（182 HTML，brokenLinks=0，thinPages=0，warnings=0，0 私有文件泄露，0 未解析 `**`） |

## 2. 浏览器实测记录（Desktop 1440×900 & Mobile 390×844）
由 `browser` 子代理在 `http://localhost:4173/` 执行实测（已核对 `BROWSER_HOST_FACTS`）：
- **访问检查**：`/`、`/recommend/`、`/ranking/`、`/reviews/guangsuyun/`、`/reviews/twilight/`、`/pricing/guangsuyun/`、`/brands/`、`/clients/`、`/academy/troubleshooting-timeout/`、`/lab/guangsuyun/`、`/compare/`、`/tools/` 及 `/non-existent-page/` (404) 全部正常渲染。
- **控制台与网络错误**：JS 控制台 0 报错；除故意访问的 404 测试路径外，全部资源与图片请求 HTTP 200。
- **Pagefind 检索实测**：测试 `"光速云"`、`"年付机场"`、`"Clash Verge Rev"`、`"IEPL"` 均命中生产索引（`usesFallback: false`）并返回 20 条结果，点击跳转正常。
- **交互工具实测**：`/brands/` 筛选（33→1 / 17 / 4 / 20）与 `/tools/` 预算筛选器（22→3）、每 GB 单位成本（¥0.1196 → ¥0.5951）实时计算准确。
- **响应式与溢出**：Desktop 1440px 与 Mobile 390px 均无横向溢出，移动端“菜单”抽屉开关正常。
- **实测发现并已二次修复的问题**：浏览器观察到 6 个页面存在 CommonMark 中英文标点邻接粗体 `**` 未解析现象，已全部替换为语义化 `<strong>` 并在 `audit-site.mjs` 增加 `**` 防回归校验，随后重新完成 `npm run build && npm run verify` 全量通过。

## 3. 待核实与发布前审阅项（按真实资料保留）
1. `2026-08-11` 17 张品牌 PNG 与 `2026-08-19` 光速云 5 张 JPG 仍标为 `review-required`，正式大规模推广前需由人工补充测试执行主体、失败重试与复测周期说明；其中`可信云`图片底部完整日期需复核原始测试记录。
2. `12` 家无完整套餐表品牌、微风网络旧摘要冲突、快狸年付 30GB 重置周期、飞猫云第三方订阅政策以及各家官方退款/续费条款均已如实标为 `待核实`。
3. 本机未测真实线上用户 Core Web Vitals 现场数据（RUM），因此不声称线上 CWV 已通过。
