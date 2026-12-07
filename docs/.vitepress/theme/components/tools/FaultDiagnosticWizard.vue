<script setup lang="ts">
import { computed, ref } from 'vue'

const symptom = ref<'sub_fail' | 'all_timeout' | 'browser_only' | 'dns_slow' | 'client_crash'>('all_timeout')

const STEPS: Record<string, { title: string; checks: string[]; articleUrl: string }> = {
  sub_fail: {
    title: '订阅拉取失败 / 节点列表为空',
    checks: [
      '1. 检查是否混淆了订阅格式：部分机场仅给 Clash YAML 或仅给 Base64，请对照客户端文档核实（如 v2rayNG 不直接吃复杂 Clash YAML）。',
      '2. 尝试在浏览器中打开或切换代理环境测试机场官网公告，排查当前订阅域名是否遇到临时 DNS 污染。',
      '3. 若使用品牌专属客户端且官方未开放第三方订阅（如隐形人），请勿强行在 Clash 中拉取网页地址。'
    ],
    articleUrl: '/academy/troubleshooting-timeout/'
  },
  all_timeout: {
    title: '节点全部超时（Timeout）但本地网络正常',
    checks: [
      '1. 校准本机系统时间与时区（Windows/macOS/Android 误差超过 90 秒会导致 VMess 与部分 TLS 握手被服务器直接拒绝）。',
      '2. 登录机场用户面板核查套餐流量是否耗尽或已过有效期。',
      '3. 先在客户端执行“更新订阅”，再重新对单一地区节点（如香港/新加坡）测试真连接延迟。',
      '4. 检查是否同时运行了其他加速器、校园网认证客户端或杀毒软件防火墙拦截了内核端口。'
    ],
    articleUrl: '/academy/troubleshooting-timeout/'
  },
  browser_only: {
    title: '浏览器可访问但终端 / 桌面软件 / 游戏不走代理',
    checks: [
      '1. 常规“系统代理（System Proxy）”仅对遵循操作系统 HTTP/SOCKS 环境变量的浏览器有效。',
      '2. 命令行（curl/git/npm）、UWP 应用或部分桌面客户端需在 Clash Verge Rev / sing-box 中开启“TUN 模式（虚拟网卡）”或单独配置环境变量。',
      '3. Windows 开启 TUN 模式通常需要以管理员权限运行或安装服务模式（Service Mode）。'
    ],
    articleUrl: '/academy/system-proxy-vs-tun/'
  },
  dns_slow: {
    title: '网页打开缓慢、分流错乱或国内站点也走了代理',
    checks: [
      '1. 检查客户端规则模式是否为“Rule（规则分流）”而非“Global（全局代理）”。',
      '2. 确认 Fake-IP / Redir-Host DNS 模式与本地局域网路由设置未冲突。',
      '3. 若为浏览器自身安全 DNS（DoH）接管了解析，可能绕过客户端本地分流规则，建议按场景排查 DNS 配置。'
    ],
    articleUrl: '/academy/dns-configuration/'
  },
  client_crash: {
    title: '客户端无法启动或内核报错',
    checks: [
      '1. macOS 用户核查是否下载了与芯片架构（Apple Silicon arm64 vs Intel x64）匹配的安装包。',
      '2. OpenWrt 软路由用户核查固件版本与依赖（例如 Nikki 严格要求 OpenWrt 24.10 及以上版本）。',
      '3. Android 用户切勿安装第三方接管的同名 Google Play 异常包（如 NekoBox 风险警示），请核对官方 GitHub 发布渠道。'
    ],
    articleUrl: '/clients/'
  }
}

const activePlan = computed(() => STEPS[symptom.value])
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 09 · 网络代理故障诊断向导</h3>
      <p>围绕合法客户端配置、系统代理、TUN 驱动、时间校准与架构匹配提供结构化排查路径。</p>
    </div>

    <div class="jw-symptom-grid">
      <button
        v-for="(val, key) in STEPS"
        :key="key"
        type="button"
        class="jw-sym-btn"
        :class="{ active: symptom === key }"
        @click="symptom = key as any"
      >
        {{ val.title }}
      </button>
    </div>

    <div class="jw-diag-box">
      <h4 style="margin: 0 0 10px;">排查清单：{{ activePlan.title }}</h4>
      <ol style="margin: 0; padding-left: 20px;">
        <li v-for="c in activePlan.checks" :key="c" style="margin-bottom: 6px;">{{ c }}</li>
      </ol>
      <p style="margin: 12px 0 0; font-size: 13px;">
        延伸教程：<a :href="activePlan.articleUrl">阅读对应网络学院深度排查指南 →</a>
      </p>
    </div>
  </div>
</template>

<style scoped>
.jw-tool-card { background: var(--jw-surface); border: 1px solid var(--jw-border); border-radius: var(--jw-radius-lg); padding: 20px; margin: 18px 0; }
.jw-tool-head h3 { margin: 0 0 6px; }
.jw-tool-head p { margin: 0 0 14px; font-size: 13.5px; color: var(--jw-ink-muted); }
.jw-symptom-grid { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
.jw-sym-btn { padding: 7px 12px; border: 1px solid var(--jw-border); border-radius: var(--jw-radius-sm); background: var(--jw-canvas); font-size: 13px; cursor: pointer; color: var(--jw-ink); }
.jw-sym-btn.active { background: var(--jw-observatory); color: #fafaf8; border-color: var(--jw-champagne); }
.jw-diag-box { padding: 16px; background: var(--jw-canvas); border-left: 3px solid var(--jw-champagne); border-radius: var(--jw-radius-sm); }
</style>
