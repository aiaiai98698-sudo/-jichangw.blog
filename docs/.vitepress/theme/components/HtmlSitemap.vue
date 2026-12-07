<script setup lang="ts">
import { BRANDS, CLIENTS } from '../utils/catalog'

const SECTIONS = [
  {
    title: '一、七大核心一级频道与决策中心',
    items: [
      { url: '/', label: '网站首页｜机场王 JichangW' },
      { url: '/recommend/', label: '2026 机场推荐总览' },
      { url: '/ranking/', label: '2026 机场排行榜总库' },
      { url: '/reviews/', label: '33 家机场品牌深度评测总库' },
      { url: '/pricing/', label: '2026 机场套餐价格研究' },
      { url: '/scenarios/', label: 'AI 办公与流媒体场景指南' },
      { url: '/clients/', label: '24 款第三方客户端百科总库' },
      { url: '/academy/', label: '网络学院技术知识库' },
      { url: '/brands/', label: '33 家品牌结构化档案全库' },
      { url: '/compare/', label: '品牌横向对比中心' },
      { url: '/lab/', label: 'Platinum 评测实验室' },
      { url: '/tools/', label: '9 大交互式消费决策工具' },
      { url: '/intel/', label: '风险与运营情报中心' }
    ]
  },
  {
    title: '二、机场推荐专题（12 篇二级专题）',
    items: [
      { url: '/recommend/value/', label: '高性价比机场推荐' },
      { url: '/recommend/beginner/', label: '新手机场入门推荐' },
      { url: '/recommend/iepl/', label: 'IEPL 与 IPLC 专线机场推荐' },
      { url: '/recommend/clash/', label: 'Clash 兼容机场推荐' },
      { url: '/recommend/stable/', label: '稳定机场选型研究' },
      { url: '/recommend/high-speed/', label: '高速与大带宽节点研究' },
      { url: '/recommend/large-traffic/', label: '500GB–3TB 大流量机场研究' },
      { url: '/recommend/multi-device/', label: '多设备与家庭软路由指南' },
      { url: '/recommend/backup/', label: '备用机场与防断网方案' },
      { url: '/recommend/established/', label: '2020–2023 老牌机场档案研究' },
      { url: '/recommend/free-research/', label: '免费机场与一元机场深度研究' },
      { url: '/recommend/vpn-vs-airport/', label: '传统 VPN 与机场代理对比' }
    ]
  },
  {
    title: '三、客观排行榜、价格研究与横向对比（21 篇）',
    items: [
      { url: '/ranking/editorial/', label: '商业编辑推荐榜（14 家披露）' },
      { url: '/ranking/monthly-price/', label: '月付入门门槛客观榜' },
      { url: '/ranking/annual-price/', label: '年付实付门槛客观榜' },
      { url: '/ranking/unit-cost/', label: '每 GB 单位成本客观榜' },
      { url: '/ranking/large-traffic/', label: '大流量套餐客观榜' },
      { url: '/ranking/one-time/', label: '不限时一次性流量包客观榜' },
      { url: '/ranking/client-compat/', label: '客户端兼容性核实榜' },
      { url: '/ranking/evidence-coverage/', label: '数据与证据完整度客观榜' },
      { url: '/pricing/all/', label: '225 档套餐实时价格总表' },
      { url: '/pricing/guangsuyun/', label: '光速云七档套餐价格精算' },
      { url: '/pricing/monthly/', label: '月付机场套餐专题' },
      { url: '/pricing/annual/', label: '年付机场套餐专题' },
      { url: '/pricing/one-time/', label: '不限时一次性流量包专题' },
      { url: '/pricing/large-traffic/', label: '500GB+ 大流量成本研究' },
      { url: '/pricing/low-budget/', label: '20–30 元低预算月付对比' },
      { url: '/pricing/coupons/', label: '30 家品牌优惠码与折扣排除实查' },
      { url: '/compare/guangsuyun-vs-twilight/', label: '光速云 vs 暮光加速横向对比' },
      { url: '/compare/guangsuyun-vs-flycat/', label: '光速云 vs 飞猫云横向对比' },
      { url: '/compare/guangsuyun-vs-breezenet/', label: '光速云 vs 微风网络横向对比' },
      { url: '/compare/guangsuyun-vs-xingdaomeng/', label: '光速云 vs 星岛梦横向对比' },
      { url: '/lab/guangsuyun/', label: '光速云 2026-08-19 实验室原图' },
      { url: '/lab/speedtest-2026-08-11/', label: '2026-08-11 17 家测速原始截图归档' }
    ]
  },
  {
    title: '四、AI 与流媒体场景指南（10 篇）',
    items: [
      { url: '/scenarios/ai-office/', label: 'AI 办公网络机场选型指南' },
      { url: '/scenarios/chatgpt/', label: 'ChatGPT / OpenAI 网络适配专题' },
      { url: '/scenarios/claude/', label: 'Claude 与 AI 编程工具网络配置' },
      { url: '/scenarios/gemini/', label: 'Google Gemini 网络适配专题' },
      { url: '/scenarios/netflix/', label: 'Netflix 与流媒体机场指南' },
      { url: '/scenarios/disney-plus/', label: 'Disney+ 区域内容与 IP 风险分析' },
      { url: '/scenarios/youtube/', label: 'YouTube 4K/8K 观影与送中修正' },
      { url: '/scenarios/tiktok/', label: 'TikTok 运营与网络环境约束' },
      { url: '/scenarios/multi-device/', label: '跨设备与家庭多设备配置方案' },
      { url: '/scenarios/vpn-accelerator/', label: 'VPN、加速器与机场边界区分' }
    ]
  },
  {
    title: '五、网络学院技术知识库（20 篇）',
    items: [
      { url: '/academy/airport-subscription-basics/', label: '机场订阅基础与导入指南' },
      { url: '/academy/airport-vs-vpn/', label: '机场与传统 VPN 原理对比' },
      { url: '/academy/protocols-guide/', label: '主流代理协议深度全解' },
      { url: '/academy/iepl-vs-iplc/', label: 'IEPL 与 IPLC 专线区别' },
      { url: '/academy/bgp-transit-vs-direct/', label: 'BGP 多线中转与直连线路区别' },
      { url: '/academy/native-ip-vs-shared-ip/', label: '原生 IP、广播 IP 与机房 IP 解析' },
      { url: '/academy/traffic-multiplier/', label: '机场流量倍率计算逻辑' },
      { url: '/academy/monthly-reset-vs-onetime/', label: '月重置 vs 不限时数学模型' },
      { url: '/academy/client-kernels-explained/', label: 'Mihomo、sing-box 与 Xray-core 内核解析' },
      { url: '/academy/client-compatibility-guide/', label: '客户端与订阅兼容性避坑清单' },
      { url: '/academy/system-proxy-vs-tun/', label: '系统代理与 TUN 虚拟网卡全解' },
      { url: '/academy/dns-configuration/', label: '代理客户端 DNS 与防泄露基础' },
      { url: '/academy/subscription-management/', label: '多订阅管理与规则覆写技巧' },
      { url: '/academy/troubleshooting-timeout/', label: '节点超时与订阅拉取失败排查' },
      { url: '/academy/latency-jitter-packet-loss/', label: '网络延迟、抖动与丢包率解读' },
      { url: '/academy/bandwidth-vs-download-speed/', label: '带宽 Mbps 与下载速度换算' },
      { url: '/academy/network-congestion-peak/', label: '网络拥塞与晚高峰真相' },
      { url: '/academy/node-regions-latency/', label: '港台日新美节点物理延迟参考' },
      { url: '/academy/consumer-risk-guide/', label: '网络服务消费风险与避坑手册' },
      { url: '/academy/software-security-privacy/', label: '第三方代理软件安全与来源核实' }
    ]
  },
  {
    title: '六、六大平台客户端选型指南',
    items: [
      { url: '/clients/windows/', label: 'Windows 代理客户端指南' },
      { url: '/clients/macos/', label: 'macOS 代理客户端指南' },
      { url: '/clients/android/', label: 'Android 安卓代理客户端指南' },
      { url: '/clients/ios/', label: 'iOS / iPadOS 代理客户端指南' },
      { url: '/clients/linux/', label: 'Linux 桌面与服务端指南' },
      { url: '/clients/openwrt/', label: 'OpenWrt 与软路由客户端指南' }
    ]
  },
  {
    title: '七、编辑治理、方法论与机器索引',
    items: [
      { url: '/methodology/', label: '评测方法与数据口径说明' },
      { url: '/about/', label: '关于机场王 JichangW' },
      { url: '/editorial-policy/', label: '编辑原则（Editorial Policy）' },
      { url: '/disclosure/', label: '商业推广披露（Disclosure）' },
      { url: '/privacy/', label: '隐私政策（Privacy Policy）' },
      { url: '/changelog/', label: '内容与数据更新记录' },
      { url: '/contact/', label: '联系我们与内容纠错' }
    ]
  }
]
</script>

<template>
  <div class="jw-sitemap-wrap">
    <section v-for="sec in SECTIONS" :key="sec.title" class="jw-sm-section">
      <h2>{{ sec.title }}</h2>
      <ul class="jw-sm-grid">
        <li v-for="item in sec.items" :key="item.url">
          <a :href="item.url">{{ item.label }}</a>
        </li>
      </ul>
    </section>

    <section class="jw-sm-section">
      <h2>八、33 家机场品牌深度评测（/reviews/）</h2>
      <ul class="jw-sm-grid">
        <li v-for="b in BRANDS" :key="b.slug">
          <a :href="`/reviews/${b.slug}/`">{{ b.name }} 深度评测</a>
        </li>
      </ul>
    </section>

    <section class="jw-sm-section">
      <h2>九、33 家品牌结构化参数档案（/brands/）</h2>
      <ul class="jw-sm-grid">
        <li v-for="b in BRANDS" :key="b.slug">
          <a :href="`/brands/${b.slug}/`">{{ b.name }} 实体参数档案</a>
        </li>
      </ul>
    </section>

    <section class="jw-sm-section">
      <h2>十、24 款第三方客户端详细百科（/clients/）</h2>
      <ul class="jw-sm-grid">
        <li v-for="c in CLIENTS" :key="c.slug">
          <a :href="`/clients/${c.slug}/`">{{ c.name }} 下载与配置百科</a>
        </li>
      </ul>
    </section>
  </div>
</template>

<style scoped>
.jw-sitemap-wrap {
  margin-top: 20px;
}
.jw-sm-section {
  margin-bottom: 24px;
}
.jw-sm-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8px 16px;
  list-style: none;
  padding: 0;
  margin: 12px 0 0;
}
.jw-sm-grid li {
  margin: 0;
  font-size: 14px;
}
@media (max-width: 900px) {
  .jw-sm-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 560px) {
  .jw-sm-grid {
    grid-template-columns: 1fr;
  }
}
</style>
