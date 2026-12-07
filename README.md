<div align="center">

<img src="docs/public/brand/logo.svg" alt="机场王 JichangW" width="240" />

# 机场王 JichangW · `jichangw.blog`

**好机场，用数据说话。**  
独立中文机场评测媒体、网络消费决策数据库与代理技术知识平台

[![VitePress](https://img.shields.io/badge/VitePress-1.6-151E2B?style=flat-square&logo=vite)](https://vitepress.dev/)
[![Vue 3](https://img.shields.io/badge/Vue-3.5-AC884B?style=flat-square&logo=vue.js)](https://vuejs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.7-3178C6?style=flat-square&logo=typescript)](https://www.typescriptlang.org/)
[![Pagefind](https://img.shields.io/badge/Pagefind-zh--cn_156K_Words-202124?style=flat-square)](https://pagefind.app/)
[![Routes](https://img.shields.io/badge/Static_Pages-181-2E7D32?style=flat-square)](#-全站内容与数据规模)

</div>

---

## ✨ 核心特性

- **单一事实数据底座（Single Source of Truth）**：所有价格、流量倍率、协议支持、客户端兼容性及实测截图均集中维护于 `data/*.json`，前端组件与 Markdown 专题页面统一读取，杜绝数据口径冲突。
- **Platinum Editorial 编辑设计系统**：采用 `#FAFAF8 / #FFFFFF / #202124 / #AC884B / #151E2B` 纸墨金配色的桌面三栏研究布局与移动端自适应交互。
- **9 大交互式消费决策工具（`/tools/`）**：内置套餐价格对比器、预算与流量反推筛选、年度总持有成本精算、每 GB 单位成本核算、客户端兼容性矩阵与超时故障诊断向导。
- **可核查实测证据图库（`/lab/`）**：完整归档 `2026-08-11` 与 `2026-08-19` 节点测速及 AI/流媒体解锁原始截图（含 SHA-256 摘要校验）；缺失一线截图的品牌严格诚实标注“待补充”，不虚构评分与参数。
- **三层万字级深度内容护城河**：
  - 一级 Pillar 频道页 **7 / 7 篇**（每篇 ≥ `10,000` 有效汉字）
  - 二级 Topic Hub 专题 **41 / 41 篇**（每篇 ≥ `10,000` 有效汉字）
  - 三级长尾与实证评测 **42 / 42 篇**（含旗舰长文 ≥ `20,000` 汉字）
- **全站 SEO / GEO / AEO 技术底座**：静态 SSR 直出、Pagefind 中文全文搜索、自动生成 `sitemap.xml` / `rss.xml` / `robots.txt` / 可抓取 HTML 网站地图（`/sitemap/`），并在构建期强制拦截“隐藏 `FAQPage` Schema”、缺失 `author` 实体与内链死链。

---

## 📊 全站内容与数据规模

| 资产维度 | 收录规模 | 说明 |
| :--- | :---: | :--- |
| **正式规范页面** | **181** 页 | 涵盖推荐、排行榜、深度评测、价格研究、场景指南、客户端百科与网络学院 |
| **机场品牌实体档案** | **33** 家 | 统一建档时间线、协议矩阵、推广链路披露与缺失字段审计 |
| **结构化套餐数据库** | **225** 档 | 覆盖月付、季付、半年、年付、年总池及一次性不限时流量包 |
| **第三方代理客户端百科** | **24** 款 | 覆盖 Windows / macOS / Android / iOS / Linux / OpenWrt 六大平台 |
| **实测原始证据文件** | **22** 份 | 含 2026-08-11 测速批次与 2026-08-19 三网解锁实图归档 |
| **Pagefind 中文词库** | **156,362** 词 | 支持 `/` 与 `Cmd/Ctrl + K` 零后端离线秒级全站检索 |

---

## 🚀 快速开始

### 环境要求
- Node.js `>= 20`
- npm `>= 10`

### 本地开发与预览

```bash
# 1. 安装依赖
npm install

# 2. 启动热更新开发服务器
npm run dev

# 3. 生产静态构建（默认预发布锁 indexable=false，不对外放开抓取）
npm run build

# 4. 启动本地构建产物预览（http://127.0.0.1:4173）
npm run preview
```

### 正式上线构建（解除 `noindex` 索引锁）

默认状态下 [data/site-config.json](data/site-config.json) 中 `"indexable": false`，以防止预览分支提前被搜索引擎收录。准备面向公众上线发布时，可通过环境变量构建生产包并执行发布门槛校验：

```bash
SITE_INDEXABLE=true npm run build
SITE_INDEXABLE=true node scripts/audit-prelaunch-seo.mjs --production
```

---

## 🛠️ 常用脚本与自动化验收命令

| 命令 | 作用说明 |
| :--- | :--- |
| `npm run typecheck` | 运行 `tsc --noEmit` 进行全项目 TypeScript 静态类型检查 |
| `npm run test` | 运行 Vitest 数据口径与计费/单价计算器单元测试（`15 passed`） |
| `npm run verify` | 串联 `typecheck` + `test` + `audit-site.mjs`（全站 HTML、死链、防泄露审计） |
| `npm run audit:pillar` | 校验七大一级 Pillar 正文有效汉字数与零重复块规则 |
| `npm run audit:secondary` | 校验 41 篇二级 Topic Hub 正文厚度与完整性 |
| `npm run audit:tertiary` | 校验 42 篇三级深度文章与品牌评测汉字门槛 |
| `npm run audit:prelaunch` | 基于 `node-html-parser` 执行四象限上线前 SEO/Schema/内链全量门槛校验 |

---

## 📁 项目目录结构

```text
.
├── data/                       # 单一事实数据底座（brands / plans / clients / evidence / site-config）
├── docs/
│   ├── .vitepress/
│   │   ├── config.ts           # VitePress 核心配置、SEO Head、JSON-LD 注入与可见 FAQ 抽取
│   │   └── theme/              # Platinum Editorial 主题布局、Vue 组件与 9 大决策工具
│   ├── public/                 # 品牌 SVG、实测截图资源与静态托管 _headers 规则
│   ├── recommend/              # 机场推荐 Pillar 与 12 篇专题
│   ├── ranking/                # 客观排行榜与价格/兼容性/证据度榜单
│   ├── reviews/                # 33 家品牌深度评测
│   ├── pricing/                # 225 档套餐价格研究与优惠码台账
│   ├── scenarios/              # AI（ChatGPT/Claude/Gemini）与流媒体场景指南
│   ├── clients/                # 六大平台选型与 24 款客户端百科
│   ├── academy/                # 网络学院 20 篇原理与排障长文
│   ├── brands/ & compare/      # 33 家品牌实体档案与多维度对比中心
│   └── lab/ & tools/           # Platinum 实验室证据库与交互计算器中心
├── scripts/
│   ├── postbuild.mjs           # 生成 robots.txt / sitemap.xml / rss.xml 及 Pagefind 索引
│   ├── audit-site.mjs          # 构建产物与外链/内链常规校验
│   ├── audit-prelaunch-seo.mjs # 上线前四象限 SEO / Schema / 链接图谱自动化检测
│   └── audit-*-content.mjs     # 三层万字正文厚度保护脚本
├── tests/                      # Vitest 单元测试套件
├── reports/                    # 内容深度统计、上线前 SEO 验证与平台接入清单
└── deployment/                 # 托管服务器与部署/回滚指引
```

---

## 📝 声明与联系

- **独立媒体声明**：本站仅提供客观评测、价格核算与网络知识科普，不直接运营、出售或代销任何代理订阅服务；商业推广链接均按统一标准标注 `rel="nofollow sponsored noopener"` 并公开披露。
- **编辑纠错与商务联系**：Telegram [`@XXFF555333`](https://t.me/XXFF555333)（非任何机场服务商官方售后客服）。
