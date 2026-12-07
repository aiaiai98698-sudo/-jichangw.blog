# 机场王 JichangW (`https://jichangw.blog`) 高级预防性 SEO 与 GEO 全站审计报告

- **审计日期**：2026-12-07
- **目标域名**：`https://jichangw.blog`
- **构建扫描范围**：`docs/.vitepress/dist/` 全量构建产物（`182` 份 HTML 文件，包含 `181` 个正式索引路由与 `/404.html`；`373` 个 JS Chunk，总未压缩体积 `6,246.1 KB`；`sitemap.xml` 与 `robots.txt`）
- **实测预览环境**：`http://127.0.0.1:4173`（VitePress Preview HTTP 响应头核查）
- **审计模式**：**只读全站源码与构建产物诊断审计**（未对站点源代码、配置或数据文件做任何修改）

---

## 一、核心健康评分表 (0–100分)

| 评估维度 | 权重 | 维度得分 | 加权得分 | 核心判定摘要 |
| :--- | :---: | :---: | :---: | :--- |
| **1. 索引与抓取机制** | 25% | **82 / 100** | **20.50** | 全站 Canonical（`181/181`）、内链完整性（`brokenLinks=0`）、首页及核心组件 SSR 直出全部 `PASS`；扣分点在于预发布期 `robots.txt`/`noindex` 与 `sitemap.xml` 的门禁状态冲突，以及预览服务器非尾斜杠 URL 未做 301 重定向。 |
| **2. 站群风控与合规** | 25% | **86 / 100** | **21.50** | 商业推介链接 100% 标注 `rel="nofollow sponsored noopener"`，无追踪 ID 泄露、无本地绝对路径（`/Users/`）泄露、无伪造星级评分；主要扣分点为 `72` 个档案/客户端/待核实评测页存在高度雷同的“模板指纹”。 |
| **3. 内容深度与 GEO** | 20% | **88 / 100** | **17.60** | 一二级与实证评测长文密度极高（`129` 页具备 Answer-First 结论前置、`117` 页含结构化表格、`54` 页含 `<details>` 问答折叠），Pagefind 中文索引库达 `156,344` 词；扣分点在于 `89` 页字数低于 `2,000` 汉字（多为实体卡片页）及 `brands` 与 `reviews` 间的意图重叠。 |
| **4. E-E-A-T 与信任体系** | 15% | **84 / 100** | **12.60** | 完整配备 `/about/`、`/editorial-policy/`、`/methodology/`、`/disclosure/`、`/privacy/`、`/contact/`、`/changelog/`、`/intel/` 等信任页面，且对缺失实测的品牌诚实标注“待补充”；扣分点在于全站 `130` 篇 `Article/TechArticle` JSON-LD 缺失 `author` 字段绑定。 |
| **5. Schema 与 SERP 表现** | 15% | **64 / 100** | **9.60** | 全站 JSON-LD 语法零报错，Title/Desc/OG/Alt 覆盖率极高；但存在 `27` 页 `FAQPage` 隐藏结构化数据违规（`70` 条问答未在可见 DOM 完整渲染）及 `160` 页 `BreadcrumbList` 暴露英文目录 slug，风险集中。 |
| **综合总分** | **100%** | — | **81.8 / 100** | **整体底座扎实（SSR 完整、外链风控极严），上线前必须优先清零 `FAQPage` 隐藏 Schema 与索引门禁风险。** |

### 全站基线 `PASS` 项核验清单

以下关键 SEO 与风控基线经全量构建产物实测确认处于健康状态（`PASS`）：

| 核验项目 | 实测结果 | 状态 |
| :--- | :--- | :---: |
| **Canonical 自引用规范** | `181 / 181` 正式页面均输出精确自引用 `<link rel="canonical" href="https://jichangw.blog/.../">`（`canonicalIssues = 0`） | `PASS` |
| **站内死链与空锚点** | `brokenInternal = 0`，`emptyHrefs = 0` | `PASS` |
| **商业外链合规性** | `255` 个站外链接中全部商业/推介域名（如 `sahude.gsyvipaff.com`、`edp01.breezenetaff.com` 等）均 100% 携带 `rel="nofollow sponsored noopener"`（`affMissingRel = 0`） | `PASS` |
| **追踪指纹与内网路径泄露** | 零 Google Analytics / 百度统计 / Clarity / Umami 等追踪脚本残留（`/academy/subscription-management/` 命中 `g-shadowrocket` 为客户端锚点词，属误报）；零 `/Users/`、`localhost:4173` 构建路径泄露（`jsLeaks = 0`）；`18` 页出现 `127.0.0.1` 均为代理端口教学文本 | `PASS` |
| **伪造评分与欺诈 Schema** | 零 `AggregateRating` 或虚假星级评分结构（`fakeRatingHits = 0`） | `PASS` |
| **SSR 首屏渲染完整性** | 首页 `/` SSR HTML 直出 `3,433` 个汉字（`<main>` 内 `2,592` 汉字），各页面核心表格、数据与内链均非 CSR 空壳 | `PASS` |
| **TDK、H1 与图片基础标签** | `dupTitles = 0`、`dupDescs = 0`、`missingOg = 0`、`missingAlt = 0`；全部 `181` 个正式页面均严格保持单 `<h1>`（`h1Issues = 0`）；全站 JSON-LD 语法解析错误为 `0` | `PASS` |

---

## 二、漏洞与降权风险清单

### 🚨 P0 (致命红线 - 立即修复 / 上线前强制清零)

#### [P0-1] 全站 `FAQPage` 结构化数据存在“隐藏 Schema”违规（`27 / 27` 页命中，`70` 条问答未在可见 DOM 呈现）
- **具体 URL 示例与代码特征**：
  - 扫描发现全站全部 `27` 个包含 `@type: "FAQPage"` JSON-LD 的页面均存在问答未在可见 `<article>`/`<body>` DOM 中完整渲染的问题，累计涉及 `70` 条问答（部分页面仅渲染了 1 条或 0 条）：
  - `/academy/monthly-reset-vs-onetime/`（3/3 缺失，示例：`"为什么买 ¥147/247GB 的不限时套餐，单位流量单价反而比 ¥25/168GB 的月重置套餐贵四倍？"`）
  - `/academy/protocols-guide/`（3/3 缺失）、`/academy/system-proxy-vs-tun/`（3/3 缺失）、`/academy/troubleshooting-timeout/`（3/3 缺失）、`/academy/native-ip-vs-shared-ip/`（3/3 缺失）、`/academy/client-kernels-explained/`（2/3 缺失）
  - `/compare/guangsuyun-vs-breezenet/`（3/3 缺失）、`/compare/guangsuyun-vs-xingdaomeng/`（3/3 缺失）、`/pricing/guangsuyun/`（2/2 缺失）
  - `/reviews/guangsuyun/`（3/4 缺失）、`/reviews/breezenet/`（3/3 缺失）、`/reviews/ermaoyun/`（2/3 缺失）、`/reviews/firefly/`（2/3 缺失）、`/reviews/flycat/`（3/3 缺失）、`/reviews/kuaili/`（3/3 缺失）、`/reviews/lingmao/`（3/3 缺失）、`/reviews/quanqiuyun/`（3/3 缺失）、`/reviews/wuyou/`（3/3 缺失）、`/reviews/xiaoming-cloud/`（3/3 缺失）、`/reviews/xingdaomeng/`（3/3 缺失）、`/reviews/yifanyun/`（3/3 缺失）、`/reviews/yinxingren/`（2/3 缺失）等共计 `27` 页。
  - 代码特征：JSON-LD `<script type="application/ld+json">` 中声明了 `FAQPage.mainEntity` 问题与答案，但构建后的可见 HTML 文本（剔除 `<script>`/`<style>` 后）中不存在对应问题原文。
- **影响的算法机制**：
  - **Google Structured Data Guidelines — Hidden / Invisible Structured Data 政策**：Google 明确规定，标记在结构化数据中的所有内容（尤其是 `FAQPage` 的 `Question` 与 `Answer`）必须对用户在该页面可见 DOM 中真实可读。仅存于 JSON-LD 而未在页面渲染的 FAQ 属于高危违规，轻则剥夺全站 Rich Results 展示资格，重则触发 Search Console 手动处罚（Manual Action: Spammy Structured Markup）。
- **可执行修复建议**：
  1. **方案 A（推荐）**：在对应页面模板或 Markdown 正文中挂载可见的 `<FaqSection>` / `<details>` 问答区块，使 JSON-LD 的每条问题与答案在 SSR HTML 中 100% 对用户可见。
  2. **方案 B（快速止血）**：对正文中未实际渲染的问答，在构建阶段禁止生成对应的 `FAQPage` JSON-LD 节点，确保“页面所见即 Schema 所报”。

---

#### [P0-2] 预发布索引锁（`Disallow: /` + `noindex, nofollow`）与 `sitemap.xml` 的状态冲突与上线漏切风险
- **具体 URL 示例与代码特征**：
  - `docs/.vitepress/dist/robots.txt` 内容当前为 `User-agent: *` 与 `Disallow: /`（对应 `indexable: false` 预发布保护状态）。
  - 全站 `182` 份 HTML 头部均包含 `<meta name="robots" content="noindex, nofollow">`。
  - 与此同时，`docs/.vitepress/dist/sitemap.xml` 已生成并包含 `181` 条 `https://jichangw.blog/.../` 正式 URL。
- **影响的算法机制**：
  - **Googlebot 抓取预算与索引指令冲突机制**：在当前预发布阶段阻止抓取可有效防止测试站点提前被收录（设计合理）；但同时向搜索引擎暴露包含 `181` 个被 `Disallow` 且标记 `noindex` URL 的 `sitemap.xml`，一旦正式发布后若漏切开关或 `robots.txt` 仍封禁导致爬虫无法读取页面 `noindex` 移除信号，将直接导致全站长时间“零收录”与抓取报错。
- **可执行修复建议**：
  1. 维持当前预发布锁直到 P0-1 修复完毕；正式上线切换前，建立 **上线发布检查清单（Release Gate）**：将站点配置中的 `indexable` 切换为 `true` 并执行全量构建。
  2. 上线构建后自动化校验 `docs/.vitepress/dist/robots.txt` 不再出现 `Disallow: /`，且任意抽检 HTML 确认已移除 `<meta name="robots" content="noindex, nofollow">`，再向 Google Search Console 提交 `sitemap.xml`。

---

### ⚠️ P1 (高危隐患 - 本周修复)

#### [P1-1] 全站 `130` 篇 `Article` / `TechArticle` JSON-LD 缺失 `author`、`mainEntityOfPage` 与 `image` 字段
- **具体 URL 示例与代码特征**：
  - 全站共 `86` 个 `Article` 与 `44` 个 `TechArticle` JSON-LD 节点（合计 `130` 篇，实测例如 `/reviews/guangsuyun/` 的 JSON-LD 键名仅包含 `["@context", "@type", "headline", "description", "url", "inLanguage", "datePublished", "dateModified", "publisher"]`）。
  - 统计结果显示：`schemaAuthorTypes = { "MISSING": 130 }`，全站 `100%` 的文章类结构化数据缺失 `author` 字段，同时缺少 `mainEntityOfPage` 与 `image` 属性。
- **影响的算法机制**：
  - **Google E-E-A-T（经验、专业、权威、可信度）实体图谱评估**及 **Article Rich Results 推荐字段校验**：缺少 `author` 导致搜索引擎与 AI 引擎（GEO）无法将评测文章与站点编辑团队或实测人员实体（`/about/`、`/methodology/`）建立机器可读的归因关系；缺少 `image` 与 `mainEntityOfPage` 也会削弱富媒体卡片与 Discover 推荐资格。
- **可执行修复建议**：
  1. 在 JSON-LD 生成逻辑中为所有 `Article` 和 `TechArticle` 补充 `author` 对象，指向明确的组织编辑实体或具名评测组（例如 `@type: "Organization"` 或 `"Person"`，`name: "机场王评测实验室编辑组"`，`url: "https://jichangw.blog/about/"`）。
  2. 同步补全 `mainEntityOfPage: { "@type": "WebPage", "@id": "<canonical_url>" }` 与 `image`（优先使用该评测的首张实测截图，兜底使用品牌分享图）。

---

#### [P1-2] `160 / 180` 页 `BreadcrumbList` JSON-LD 二级节点暴露原始英文目录 slug
- **具体 URL 示例与代码特征**：
  - 在包含 `BreadcrumbList` 的 `180` 个页面中，有 `160` 个页面的 `itemListElement[1].name` 直接使用了原始 URL 目录名（如 `academy`、`brands`、`clients`、`compare`、`lab`、`pricing`、`ranking`、`recommend`、`reviews`、`scenarios`），而未映射为对应的中文栏目标题（例如“客户端”、“网络学院”、“深度评测”）。
- **影响的算法机制**：
  - **SERP 面包屑富结果展示（Breadcrumb Rich Result）与点击率（CTR）**：中文搜索结果页中显示 `首页 > clients > OpenWrt` 相较于 `首页 > 客户端 > OpenWrt` 会降低用户第一眼语义识别度与专业感，弱化栏目词在语义路径上的权重传递。
- **可执行修复建议**：
  1. 在构建脚本或 VitePress 头部钩子中建立全站一级目录 slug 到中文名称的字典映射（如 `clients -> 客户端`、`academy -> 网络学院`、`reviews -> 深度评测`、`brands -> 品牌档案库`、`pricing -> 套餐价格研究`、`compare -> 对比评测`、`ranking -> 机场排行榜`、`recommend -> 场景推荐`、`scenarios -> 场景指南`、`lab -> 评测实验室`）。
  2. 确保 `BreadcrumbList` 的中文 `name` 与页面顶部实际可见面包屑导航保持 100% 一致。

---

#### [P1-3] `72` 个程序化档案/待核实页面存在“模板指纹”高度雷同，且 `/brands/` 与 `/reviews/` 存在关键词蚕食风险
- **具体 URL 示例与代码特征**：
  - 扫描识别出三组跨大量页面 `100%` 共用同一套 H2 骨架结构的页面群组（共 `72` 页）：
    - **`33` 个品牌档案页（`/brands/*`）**：全部共享完全相同的 5 个 H2 标题（`一、核心实体参数表 | 二、结构化套餐参数与计费口径 | 三、客户端兼容性核查矩阵 | 四、实验室数据与缺失/待核实字段清单 | 五、相关页面导航`），且全部低于 `2,000` 有效汉字。
    - **`24` 个单款客户端页（`/clients/*`）**：全部共享完全相同的 3 个 H2 标题（`一、软件实体参数档案 | 二、使用要点与硬件/系统避坑注意事项 | 三、关联通道与延伸知识`），且位于 `2,000` 汉字以下区间。
    - **`15` 个待核实品牌评测页（`/reviews/*`）**：如 `/reviews/dalaoyun/`、`/reviews/edge-node/`、`/reviews/guangnianti/`、`/reviews/flycat/`、`/reviews/jilianyun/` 等共享同一套 5 段 H2 骨架（`一、品牌独立研究视角与差异化观察 | 二、套餐价格结构与消费账目 | 三、性能证据、AI/流媒体资料与局限性 | 四、适合与不适合的人群判断 | 五、相关内部链接与核实台账`），且正文中出现 `"待补充"` 字段提示。
  - 同时，全站包含 `33` 组平行的 `/brands/<slug>/` 与 `/reviews/<slug>/`，主关键词均围绕同一品牌实体。
- **影响的算法机制**：
  - **Google Scaled Content Abuse (SCA) 规模化低质内容风控**、**Helpful Content System (HCS)** 及 **站内关键词蚕食（Keyword Cannibalization）**：当大批量页脚/标题结构高度雷同、且同品牌同时存在档案页与评测页时，算法容易对低文本差异页群降权，或造成品牌词内部排名互相挤压。
- **可执行修复建议**：
  1. **意图隔离（`/brands/` vs `/reviews/`）**：将 `/brands/<slug>/` 明确聚焦于“**参数规格、官方节点/协议矩阵与历史价格档案**”（类似维基百科/规格卡定位），与 `/reviews/<slug>/` 的“**实测体验、优缺点决策与适用人群**”做标题和摘要词彻底区隔，并在 `/brands/` 页首显式引导“深度评测结论见 `/reviews/`”。
  2. **打破 H2 模板指纹**：在 `/brands/*`、`/clients/*` 及 `/reviews/*`（尤其是 15 篇待核实评测）中，将通用编号式 H2 替换为**嵌入品牌/软件实体词与差异化结论的动态 H2**（例如将“二、使用要点与硬件/系统避坑注意事项”改为“二、OpenClash 内存占用与 TUN 模式路由避坑要点”），结合场景化差异段落提升页面唯一性。

---

#### [P1-4] 非尾斜杠 URL 未做服务器级 `301` 永久重定向（本地预览返回双 `200 OK`）
- **具体 URL 示例与代码特征**：
  - 实测 `http://127.0.0.1:4173/clients/openwrt` 与 `http://127.0.0.1:4173/clients/openwrt/` 均直接返回 `HTTP/1.1 200 OK` 与相同的 `70,384` 字节 HTML（依靠 `<link rel="canonical">` 合并权重，但无 HTTP 301 状态跳转）。
- **影响的算法机制**：
  - **爬虫抓取预算分散与规范信号损耗**：尽管 Canonical 可兜底，但如果生产环境 CDN / Web Server 同样对带斜杠与不带斜杠路由双返回 `200 OK`，外部反链一旦混用两种格式，仍会消耗双倍抓取配额。
- **可执行修复建议**：
  - 在生产托管平台（如 Cloudflare Pages、Vercel 或 Nginx）配置统一的 URL 规范化规则：对无尾斜杠的非静态文件目录请求返回 `301 Moved Permanently` 跳转至带尾斜杠版本（`/<path>/`），与 Canonical 及 `sitemap.xml` 完全对齐。

---

### 🟡 P2 (优化机会 - 规划修复)

#### [P2-1] SERP 标题与摘要超长截断风险（`10` 页 Title 超 `60` 字符，`37` 页 Description 超 `160` 字符）
- **具体 URL 示例与代码特征**：
  - `titleTooLongCount = 10`，例如：
    - `/academy/protocols-guide/`（`72` 字符：`主流代理协议深度全解：VLESS、Trojan、Shadowsocks、VMess、Hysteria 2 与 AnyTLS 选型｜机场王网络学院`）
    - `/academy/system-proxy-vs-tun/`（`65` 字符）、`/clients/openwrt/`（`65` 字符）、`/clients/sing-box/`（`65` 字符）、`/clients/linux/`（`63` 字符）。
  - `descTooLongCount = 37`，部分 `<meta name="description">` 超过 `160` 字符。
- **影响的算法机制**：
  - **SERP 标题重写（Title Rewriting）与摘要截断**：中文页面在桌面端 SERP 标题安全区约为 `26–32` 个汉字（含品牌后缀），过长标题易被搜索引擎强制截断或自动重写，影响核心长尾词暴露与点击率。
- **可执行修复建议**：
  - 对这 `10` 个超长 `<title>` 页面精简修饰语或简化长品牌后缀（保留核心关键词在前缀 `28` 字符内）；对 `37` 处超长 `description` 压缩至 `75–135` 字符区间，将核心卖点置于前 `65` 字。

---

#### [P2-2] `79 / 441` 张 `<img>` 缺失显式 `width` 与 `height` 属性（CLS 布局偏移隐患）
- **具体 URL 示例与代码特征**：
  - 全站共 `441` 处 `<img>` 标签，其中 `79` 处未输出 `width` 与 `height` 属性，且 `362` 处未开启 `loading="lazy"`（非首屏图片）。
  - 实测 `/reviews/guangsuyun/` 中的实证截图：`<img src="/evidence/speedtests/guangsuyun-2026-08-11.png" ... loading="lazy" class="jw-ev-img">` 仅有 `loading="lazy"` 而无尺寸属性（页首 Logo `<img src="/brand/logo.svg" ... width="200" height="40">` 则已规范声明）。
- **影响的算法机制**：
  - **Core Web Vitals — Cumulative Layout Shift (CLS)**：未声明宽高的图片在懒加载完成前高度为 0，加载瞬间会撑开图文版面，引发 CLS 指标惩罚，影响移动端排名信号。
- **可执行修复建议**：
  - 在构建期通过脚本读取 `docs/public/evidence/` 下所有截图的真实像素宽高，并在 Evidence 图片组件中绑定 `width`、`height` 属性及 CSS `aspect-ratio` / `height: auto`。

---

#### [P2-3] 外链属性细节与前端 JS 资源体积优化
- **具体 URL 示例与代码特征**：
  - 全站 `183` 个 `t.me` 外链中，`182` 个带有 `rel="noopener noreferrer"`，存在 `1` 处仅带 `rel="noreferrer"` 缺失 `noopener`；`Placeholder` 词扫描命中 `/academy/subscription-management/` 中的教学示例代码 `URL_PRIMARY_PLACEHOLDER`（属正常教学用词，非模板泄漏），以及 `/brands/`、`/ranking/evidence-coverage/`、`/recommend/established/` 和待核实评测中的 `"待补充"`（共 `6` 处索引/评测页面出现，其中 `/reviews/flycat/` 等为客观披露未实测字段）。
  - 资源体积方面，主主题脚本 `theme.ClNYvghh.js` 未压缩体积为 `368.1 KB`（外加 `pagefind-component-ui.js` `179.7 KB`、`pagefind-ui.js` `123.7 KB`、`framework.BKSpn-0H.js` `108.9 KB`）。
- **影响的算法机制**：
  - **Core Web Vitals — INP / LCP / TBT 加载体验**与安全属性一致性。
- **可执行修复建议**：
  1. 排查并补全那 `1` 处仅含 `rel="noreferrer"` 的 `t.me` 外链，统一为 `rel="noopener noreferrer"`；对第三方软件官方仓库与开源协议外链，可根据权威背书策略维持默认跳转或按需添加 `noopener`。
  2. 上线后在 CDN 层面强制开启 Brotli（`br`）压缩与强缓存（`assets/*.js` 含内容哈希可设 `max-age=31536000, immutable`），并对首屏非必需的大型图表或搜索组件采取按需异步挂载，压低主包首屏解析开销。

---

## 三、终极改造行动 SOP (Top 5 - 按 ROI 排序)

1. **ROI #1（立即清零 P0 红线）— 修复全站 `27` 页 `FAQPage` 隐藏 Schema 违规**
   - 盘点目前挂载 `FAQPage` JSON-LD 的全部 `27` 个页面（含 `70` 条未在正文渲染的问答），决定“在正文底部渲染标准 `<FaqSection>` 组件”或“从 JSON-LD 生成器中剔除未在 DOM 展示的问答条目”。完成后重新构建并校验可见 DOM 文本命中率 100%。
2. **ROI #2（本周内落地 P1 核心权重工程）— 补全 `130` 篇 `Article/TechArticle` 的 `author`/`mainEntityOfPage`/`image` 并汉化 `160` 页 `BreadcrumbList`**
   - 在结构化数据构建钩子中统一注入编辑团队作者实体（绑定至 `/about/` 与 `/methodology/`）、`mainEntityOfPage` 规范 ID 与封面图；同时建立 `10` 个英文目录 slug 到中文栏目标题的映射字典，立刻提升 SERP 富结果展示品质与 E-E-A-T 机器可读性。
3. **ROI #3（上线前发布门禁）— 建立“解封索引 + 尾斜杠 301”上线检查 SOP**
   - 切勿在未完成 P0-1 前解除 `indexable: false`。待上述修复验收通过后，在发布上线阶段切换 `indexable: true`，验证构建产物 `robots.txt` 与全站 `<meta name="robots">` 移除 `noindex`，并在生产 CDN 层配置非尾斜杠到尾斜杠的 `301` 重定向。
4. **ROI #4（中期抗风控核心改造）— 破解 `72` 页模板指纹高度雷同与 `/brands/` vs `/reviews/` 意图分层**
   - 为 `/brands/*`（`33` 页）、`/clients/*`（`24` 页）及待核实 `/reviews/*`（`15` 页）升级动态化、含实体特征词的 H2 标题结构，取消机械统一的编号式 H2；在 `/brands/` 与 `/reviews/` 之间设立严格的搜索意图边界与互链锚文本分工，同时分批补充待核实品牌的一手测速证据图，消除 `"待补充"` 占位态。
5. **ROI #5（体验与点击率精修）— 压缩 `10` 个超长 Title / `37` 个 Description 并为 `79` 张证据图补充 `width`/`height`**
   - 将超长 TDK 裁剪至 SERP 黄金不截断区间（中文 Title `24–32` 字、Description `75–135` 字），并在 Evidence 图库组件中自动写入图片真实宽高以彻底消除移动端的 CLS 抖动。
