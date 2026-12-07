# SITE-DNA.md — 机场王 JichangW 视觉与品牌识别规范

- **风格定位**：**Platinum Editorial — 铂金科技编辑杂志风**
- **调性关键词**：高端、理性、独立、高信息密度、数据可追溯、杂志级排版
- **品牌色板（Design Tokens）**：
  - `--bg-canvas`: `#FAFAF8`（暖铂金纸张底色）
  - `--bg-surface`: `#FFFFFF`（卡片与正文区纯白表面）
  - `--ink-primary`: `#202124`（曜石黑主文本与标题）
  - `--accent-champagne`: `#AC884B`（香槟金：仅用于品牌徽章、编号索引、细分割线与关键编辑标记，禁止大面积铺底）
  - `--bg-titanium`: `#EAE9E5`（钛灰次级底纹与表格隔行）
  - `--bg-observatory`: `#151E2B`（深空蓝：专用于 Platinum Network Review Lab 数据实验室与深色图表卡片）
  - `--ink-secondary`: `#676A70`（次级说明与数据脚注）
  - `--border-hairline`: `#DEDFE1`（1px 精密网格边框）
- **品牌视觉资产（原创 SVG）**：
  - `docs/public/brand/mark.svg`：方形识别标志，由字母 `W`、抽象极简三尖皇冠轮廓及三道同心网络脉冲信号线组成。
  - `docs/public/brand/logo.svg` / `logo-dark.svg`：横向中英文组合标志（Mark + `机场王 JichangW`）。
  - `docs/public/brand/favicon.svg`：高对比度简化 Mark，适应 16px/32px 浏览器标签页。
- **排印与动效边界**：
  - 数值表格与延迟/价格指标启用 `font-variant-numeric: tabular-nums`。
  - 所有卡片悬停、读取进度条、阶梯渐显严格遵循 `prefers-reduced-motion: reduce`，且首屏正文 100% 静态可读，不依赖 JS 挂载后才显示。
