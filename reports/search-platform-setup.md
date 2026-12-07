# 机场王 JichangW (`https://jichangw.blog`) 多搜索引擎接入与上线部署操作清单

> **状态声明**：本站当前保持 `data/site-config.json` 中 `"indexable": false`（预发布保护态），未执行外部部署、`git push` 或任何搜索引擎提交。所有站长验证码字段在 `data/site-config.json` 的 `seoVerification` 中留空，严禁填入示例占位符。

---

## 一、正式上线前的构建与部署切换（必做门禁）

在准备面向公众开放抓取前，按以下顺序执行正式构建（**切勿跳过**）：

```bash
cd "/Users/mac/Desktop/ jichangw.blog"
# 方式 1：将 data/site-config.json 中 "indexable" 改为 true 后构建：
npm run build

# 方式 2（推荐 CI 环境变量）：保持本地代码锁，仅对生产发布包开启索引：
SITE_INDEXABLE=true npm run build

# 强制校验生产发布门槛（要求 indexable=true，且无任何 S/A 级阻塞）：
SITE_INDEXABLE=true node scripts/audit-prelaunch-seo.mjs --production
```

确认构建输出日志出现：
`Generated robots.txt (indexable=true), sitemap.xml (181 URLs), rss.xml (30 items).`
且 `docs/.vitepress/dist/robots.txt` 内容为：
```text
User-agent: *
Allow: /

Sitemap: https://jichangw.blog/sitemap.xml
```

---

## 二、托管平台配置清单（以 Cloudflare Pages 为例，控制台人工操作）

1. **自定义域名与 HTTPS**
   - 在 Cloudflare Pages 项目 `Custom domains` 绑定主域名 `jichangw.blog`（或确认裸域与 `www.jichangw.blog` 的主从关系），SSL/TLS 模式设为 **Full (strict)**，开启 **Always Use HTTPS**。
2. **主从域名与尾斜杠 `301` 规范化（Single Redirect Rules）**
   - 规则 1：若选用裸域 `https://jichangw.blog` 作为唯一规范域，将 `https://www.jichangw.blog/*` 通过 **301 永久重定向** 保留路径与查询参数跳至 `https://jichangw.blog/$1`。
   - 规则 2（建议）：将非静态后缀、不带尾斜杠的路径统一 `301` 重定向至带尾斜杠路径，避免双返回 `200 OK`。
3. **预览环境隔离**
   - 对 `*.pages.dev` 预览域名开启 Cloudflare Access 访问控制，或仅在预览分支保持默认 `indexable=false`，避免测试域名被搜索引擎收录。
4. **WAF 与官方爬虫保护**
   - 勿开启无差别全站 JS Challenge（5 秒盾）阻断公开内容；仅允许平台已验证的官方爬虫（Verified Bots）正常读取 `/`、`/sitemap.xml`、`/robots.txt`、`/assets/*`。

---

## 三、多搜索引擎所有权验证与提交操作步骤

### 1. Google Search Console（GSC）
- **控制台入口**：`https://search.google.com/search-console`
- **当前状态**：`unconfigured`（未配置，待人工接入）
- **操作步骤**：
  1. 添加资源：推荐优先添加 **Domain 属性** `jichangw.blog`（在 Cloudflare DNS 添加 GSC 提供的 `TXT` 记录完成全协议验证）；若使用 **URL Prefix（`https://jichangw.blog/`）** 并采用 HTML 标签验证，将 GSC 提供的 `content` 值填入 `data/site-config.json` -> `seoVerification.google` 后重新构建上线。
  2. 提交 Sitemap：在左侧 **Sitemaps** 菜单输入 `https://jichangw.blog/sitemap.xml` 提交。
  3. 抽检 URL：使用 **URL Inspection** 抽查 `https://jichangw.blog/`、`https://jichangw.blog/reviews/guangsuyun/`、`https://jichangw.blog/clients/openclash/`，确认可抓取且渲染完整。

### 2. Bing Webmaster Tools（必应站长平台）
- **控制台入口**：`https://www.bing.com/webmasters/`
- **当前状态**：`unconfigured`（未配置，待人工接入）
- **操作步骤**：
  1. 支持通过已验证的 Google Search Console 账户一键导入站点，或选择 XML/Meta 验证方式：若使用 `msvalidate.01` Meta 标签，将必应提供的验证码填入 `data/site-config.json` -> `seoVerification.bing` 后重建上线。
  2. 在 **Sitemaps** 提交 `https://jichangw.blog/sitemap.xml`。
  3. **IndexNow（可选，上线稳定后再启用）**：如需快速推送后续新增/修订 URL，可在 `docs/public/<key>.txt` 部署官方随机 key 文件，并仅对变更的规范 URL 推送，切勿全站反复轰炸。

### 3. 百度搜索资源平台
- **控制台入口**：`https://ziyuan.baidu.com/`
- **当前状态**：`unconfigured`（未配置，待人工接入）
- **操作步骤**：
  1. 添加站点 `https://jichangw.blog`（协议头选择 `https://`）。
  2. 选择 **HTML 标签验证**（把 `baidu-site-verification` 的 `content` 值写入 `data/site-config.json` -> `seoVerification.baidu` 重建发布）或 **CNAME / 文件验证**。
  3. 若当前账号具备相应资源提交权限，可在资源提交入口按平台当时实际支持的配额提交 `https://jichangw.blog/sitemap.xml`；禁止虚构配额或收录承诺。

### 4. 神马搜索 / UC / 夸克（待线上核验）
- **说明**：不同搜索产品与站长工具入口随平台策略可能变化，本系统已在 `docs/.vitepress/config.ts` 预留 `shenma-site-verification` 条件注入能力（仅在 `data/site-config.json` 的 `seoVerification.shenma` 非空时输出）。
- **操作步骤**：上线前如需接入，请先以平台当时官网实际提供的验证方式为准填入真实 token；未获得当前官方可用入口与账号验证前，保持空值且标记为 `awaiting-manual-verification`。

---

## 四、上线后线上 HTTP 实时核查命令

待完成生产部署后，请在本地终端运行以下命令抽检真实线上响应（确认无 `noindex` 残留、无重定向环、真实返回 404）：

```bash
curl -sI https://jichangw.blog/
curl -s https://jichangw.blog/robots.txt
curl -sI https://jichangw.blog/sitemap.xml
curl -sI https://jichangw.blog/rss.xml
curl -s -o /dev/null -w "%{http_code}\n" https://jichangw.blog/non-existent-check-404/
```
