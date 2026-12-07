export interface NavChild {
  label: string
  link: string
  desc?: string
}

export interface NavItem {
  label: string
  link: string
  children: NavChild[]
}

export const PRIMARY_NAV: NavItem[] = [
  {
    label: '机场推荐',
    link: '/recommend/',
    children: [
      { label: '2026 综合机场推荐', link: '/recommend/' },
      { label: '高性价比机场', link: '/recommend/value/' },
      { label: '稳定与老牌机场', link: '/recommend/stable/' },
      { label: 'IEPL/IPLC 专线机场', link: '/recommend/iepl/' },
      { label: 'Clash 兼容机场', link: '/recommend/clash/' },
      { label: '新手机场入门指南', link: '/recommend/beginner/' },
      { label: '大流量与多设备机场', link: '/recommend/large-traffic/' },
      { label: 'VPN 与机场区别', link: '/recommend/vpn-vs-airport/' }
    ]
  },
  {
    label: '机场排行榜',
    link: '/ranking/',
    children: [
      { label: '排行榜总控与方法', link: '/ranking/' },
      { label: '商业编辑推荐榜（含推广）', link: '/ranking/editorial/' },
      { label: '月付入门门槛客观榜', link: '/ranking/monthly-price/' },
      { label: '年付实付门槛客观榜', link: '/ranking/annual-price/' },
      { label: '单位流量成本榜（分流）', link: '/ranking/unit-cost/' },
      { label: '大流量与一次性包榜', link: '/ranking/large-traffic/' },
      { label: '客户端兼容性核实榜', link: '/ranking/client-compat/' },
      { label: '数据与证据完整度榜', link: '/ranking/evidence-coverage/' }
    ]
  },
  {
    label: '深度评测',
    link: '/reviews/',
    children: [
      { label: '全部 33 家评测索引', link: '/reviews/' },
      { label: '光速云万字旗舰评测', link: '/reviews/guangsuyun/' },
      { label: '暮光加速深度评测', link: '/reviews/twilight/' },
      { label: '飞猫云深度评测', link: '/reviews/flycat/' },
      { label: '微风网络深度评测', link: '/reviews/breezenet/' },
      { label: '星岛梦深度评测', link: '/reviews/xingdaomeng/' },
      { label: '全部 33 家品牌档案库', link: '/brands/' },
      { label: '品牌横向对比中心', link: '/compare/' }
    ]
  },
  {
    label: '价格研究',
    link: '/pricing/',
    children: [
      { label: '套餐价格研究总览', link: '/pricing/' },
      { label: '光速云 7 档完整价格', link: '/pricing/guangsuyun/' },
      { label: '月付套餐专栏', link: '/pricing/monthly/' },
      { label: '年付套餐专栏', link: '/pricing/annual/' },
      { label: '不限时一次性流量包', link: '/pricing/one-time/' },
      { label: '20-30元低预算专题', link: '/pricing/low-budget/' },
      { label: '500GB+ 大流量套餐', link: '/pricing/large-traffic/' },
      { label: '优惠码与折扣条件核查', link: '/pricing/coupons/' }
    ]
  },
  {
    label: '场景指南',
    link: '/scenarios/',
    children: [
      { label: '场景选型总指南', link: '/scenarios/' },
      { label: 'AI 办公网络专题', link: '/scenarios/ai-office/' },
      { label: 'ChatGPT 网络使用参考', link: '/scenarios/chatgpt/' },
      { label: 'Claude 与编码网络', link: '/scenarios/claude/' },
      { label: 'Gemini 节点表现研究', link: '/scenarios/gemini/' },
      { label: 'Netflix / Disney+ 流媒体', link: '/scenarios/netflix/' },
      { label: 'YouTube / TikTok 场景', link: '/scenarios/tiktok/' },
      { label: '多设备家庭与软路由', link: '/scenarios/multi-device/' }
    ]
  },
  {
    label: '客户端',
    link: '/clients/',
    children: [
      { label: '24 款客户端总库', link: '/clients/' },
      { label: 'Windows 客户端', link: '/clients/windows/' },
      { label: 'macOS 苹果电脑客户端', link: '/clients/macos/' },
      { label: 'Android 安卓客户端', link: '/clients/android/' },
      { label: 'iPhone / iPad 客户端', link: '/clients/ios/' },
      { label: 'Linux 桌面与主机', link: '/clients/linux/' },
      { label: 'OpenWrt 与软路由', link: '/clients/openwrt/' },
      { label: 'Clash Verge Rev 百科', link: '/clients/clash-verge-rev/' }
    ]
  },
  {
    label: '网络学院',
    link: '/academy/',
    children: [
      { label: '网络技术知识库总览', link: '/academy/' },
      { label: '机场订阅基础入门', link: '/academy/airport-subscription-basics/' },
      { label: 'IEPL 与 IPLC 专线区别', link: '/academy/iepl-vs-iplc/' },
      { label: '流量倍率与重置机制', link: '/academy/traffic-multiplier/' },
      { label: '节点超时与订阅故障排查', link: '/academy/troubleshooting-timeout/' },
      { label: 'Platinum 评测实验室', link: '/lab/' },
      { label: '9 大消费决策工具', link: '/tools/' },
      { label: '风险及运营情报', link: '/intel/' }
    ]
  }
]
