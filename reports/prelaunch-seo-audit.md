# 机场王 JichangW 上线前 SEO 基线审计与修复对照报告

- **执行日期**：2026-12-07
- **项目工作区**：`/Users/mac/Desktop/ jichangw.blog`
- **正式主域名（唯一配置源）**：`https://jichangw.blog`（来自 `data/site-config.json`）
- **技术栈**：VitePress `1.6.4` + Vue `3.5.13` + Pagefind `1.6.0`（静态 SSG + 多终端响应式架构）

---

## 一、初始化前基线 vs 初始化后结果对照

| 检查项 | 初始化前状态（基线） | 初始化后结果（已核验） | 修改文件 / 证据 |
| :--- | :--- | :--- | :--- |
| **`FAQPage` 隐藏 Schema 风险** | `27` 页共 `70` 条问题未在可见 DOM 呈现 | **`0 / 127` 隐藏不匹配**（仅从页面可见 `<FaqSection>` 或可见正文问题生成 `FAQPage`） | `docs/.vitepress/config.ts` (`extractVisibleFaqItems`) |
| **`Article / TechArticle` 作者与主实体归因** | `130 / 130` 篇缺失 `author`、`mainEntityOfPage` 与 `image` | **`0` 篇缺失**，全部关联 `@id: https://jichangw.blog/#organization` 编辑组作者与规范页 ID | `docs/.vitepress/config.ts` |
| **`BreadcrumbList` 节点可读性** | `160` 页二级面包屑暴露原始英文目录 slug | **`0` 处暴露英文目录 slug**，全部映射为中文栏目标题 | `docs/.vitepress/config.ts` (`SECTION_LABELS`) |
| **双环境索引开关与站长验证入口** | 仅支持静态 `indexable: false`；无站长验证码配置入口 | 新增 `SITE_INDEXABLE=true` 环境变量支持 + `data/site-config.json` `seoVerification` 入口（空值时不输出假标签） | `data/site-config.json`, `docs/.vitepress/config.ts` |
| **XML Sitemap & RSS** | `sitemap.xml` 全站共用单一 `lastUpdated`；缺少 `noindex` 过滤与 Atom 自引用 | 逐页提取 `dateModified` 输出精准 `<lastmod>`；生产模式自动剔除 `noindex`；`rss.xml` 增加 `xmlns:atom` 与 `atom:link` | `scripts/postbuild.mjs` |
| **HTML 网站地图 (`/sitemap/`)** | 仅包含约 20 条汇总文本链接 | 构建 `<HtmlSitemap />` SSR 组件，按十大分组完整列出全部规范路由 `<a href>` | `docs/.vitepress/theme/components/HtmlSitemap.vue`, `docs/sitemap/index.md` |
| **静态托管安全与缓存响应头** | 缺失 Cloudflare Pages / Netlify 托管 `_headers` 配置文件 | 新增 `docs/public/_headers`，配置 `/assets/*` 强缓存与全站安全头 | `docs/public/_headers` |
| **外链 `rel` 与图库尺寸细节** | `/contact/` 1 处 `t.me` 缺失 `noopener`；`SpeedtestGallery.vue` 缺宽高属性 | 全站外链统一规范；`SpeedtestGallery.vue` 增补 `width="480" height="220"` | `docs/contact/index.md`, `SpeedtestGallery.vue` |
| **自动化上线前校验脚本** | 仅有基础 `audit-site.mjs`，缺少 Schema 可见性与四象限发布门槛脚本 | 新增 `npm run audit:prelaunch`，输出 CSV/JSON 报告并在发现 S/A 级阻塞时返回非零退出码 | `scripts/audit-prelaunch-seo.mjs`, `package.json` |

---

## 二、本地四象限验收记录（`prelaunch-seo-validation.json`）

- **A｜正文完整性与万字保护**：`PASS` — 一级 Pillar `7/7`（`10,013–10,657` 有效汉字，`dup=0`）、二级 Topic Hub `41/41`（`10,005–10,826` 有效汉字）、三级长尾及品牌专题 `42/42`（光速云 `23,005` 汉字，其余 `10,010–11,663` 汉字）；另有 `15` 个缺少一手截图证据的品牌评测保留 `blocked_evidence` 诚实标注。
- **B｜技术 SEO / GEO / AEO**：`PASS` — `181` 条规范 URL、`0` 条隐藏 FAQ（`0/127`）、`0` 缺失 `author`、`0` 英文目录面包屑、`0` 本地路径或预览域名泄露；`sitemap.xml` `181` 条全部校验合法。
- **C｜内链图谱、资源与外链合规**：`PASS` — `brokenInternalCount = 0`、`orphanCount = 0`、`unreachableCount = 0`、首页全站最大点击深度 `MaxDepth = 2`、商业推广链接 `100%` 含 `rel="nofollow sponsored noopener"`、`missingImgAssetCount = 0`、`missingAltCount = 0`。
- **D｜部署与搜索平台接入准备**：`blocked_awaiting_deployment` — 本地预览（`http://127.0.0.1:4173`）验证正常；正式线上部署、域名 HTTPS/301、Google/Bing/百度/神马验证需用户完成线上托管与站长后台操作。
