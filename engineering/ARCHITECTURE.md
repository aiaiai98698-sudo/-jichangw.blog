# ARCHITECTURE.md — 机场王工程架构说明

## 1. 技术栈
- **文档与静态站引擎**：VitePress 1.6.x（Vue 3 + TypeScript + Markdown SSG）
- **全文检索**：Pagefind Extended（`--force-language zh-cn` 中文分词，构建后离线索引）
- **单元测试**：Vitest（校验数据底座与 9 大工具计算逻辑）
- **部署目标**：Apache HTTP Server 静态站点（`docs/.vitepress/dist/`）

## 2. 目录规划
- `data/`：单一事实数据源（brands, plans, affiliate-links, clients, compatibility, performance, availability, evidence, risk-events, ranking-rules, site-config）
- `research/`：SEO/GEO/AEO 关键词台账与实体图谱
- `engineering/`：内部总控台、审计与 QA 报告（不打包入 `dist`）
- `scripts/`：数据提取脚本、postbuild（Sitemap/Robots/RSS/Pagefind）与全站审计脚本
- `docs/`：公开站点源码与 Markdown 内容矩阵
  - `docs/.vitepress/theme/`：Platinum Editorial 主题、布局、图表与 9 大交互工具
  - `docs/public/`：原创 SVG 品牌资产与只读实测截图证据（`evidence/`）
- `deployment/apache/`：VirtualHost、`.htaccess` 与上线/回滚运维指南
- `tests/`：数据一致性与计算边界 Vitest 用例

## 3. 核心数据流
`原始资料 (只读)` → `scripts/extract-data.py` → `data/*.json` → `VitePress 页面 + Vue 计算组件 + JSON-LD Schema` → `dist/` → `scripts/postbuild.mjs (robots/sitemap/rss/pagefind)` → `scripts/audit-site.mjs`
