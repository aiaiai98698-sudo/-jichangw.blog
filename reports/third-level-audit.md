# 机场王 JichangW 三级内容、品牌评测与横向对比基线审计报告

- 审计时间：`2026-12-07T07:25:56.842Z`
- 正文审计容器：`[data-article-body]`（未升级页面回退测量 `.jw-article-surface` 作 `baselineOrSurfaceHan` 对比，升级前 `effectiveHan = 0`）
- 适用万字门槛页面：**42 篇**（主推品牌评测 `/reviews/guangsuyun/` 最低 **20,000** 有效汉字；其余 17 篇完整套餐在售品牌评测、4 篇对比页、20 篇学院长尾文章最低 **10,000** 有效汉字）
- 资料/状态阻断（blocked-evidence）：**15 篇**（4 家 `historical` 历史停运档案 + 11 家缺完整套餐表待补资料品牌，严禁虚构价格或注水）
- 合理例外记录（Exceptions）：**33 篇**（33 篇 `/brands/<slug>/` 纯品牌实体档案，与 `/reviews/` 明确分工）

## 适用升级队列（42 篇：按优先级与基线统计）

| ID | URL | 类型 | 优先级 | 最低门槛 | 源估算汉字 | 升级前Surface基线 | 升级后有效汉字 | 状态 |
| :--- | :--- | :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| `rev-guangsuyun` | `/reviews/guangsuyun/` | brand-review | S | 20,000 | 5,792 | 6,430 | 0 | needs_expansion |
| `aca-airport-vs-vpn` | `/academy/airport-vs-vpn/` | academy-article | S | 10,000 | 269 | 107 | 0 | needs_expansion |
| `aca-client-kernels-explained` | `/academy/client-kernels-explained/` | academy-article | S | 10,000 | 143 | 116 | 0 | needs_expansion |
| `aca-iepl-vs-iplc` | `/academy/iepl-vs-iplc/` | academy-article | S | 10,000 | 267 | 233 | 0 | needs_expansion |
| `aca-monthly-reset-vs-onetime` | `/academy/monthly-reset-vs-onetime/` | academy-article | S | 10,000 | 184 | 150 | 0 | needs_expansion |
| `aca-native-ip-vs-shared-ip` | `/academy/native-ip-vs-shared-ip/` | academy-article | S | 10,000 | 208 | 171 | 0 | needs_expansion |
| `aca-protocols-guide` | `/academy/protocols-guide/` | academy-article | S | 10,000 | 426 | 198 | 0 | needs_expansion |
| `aca-system-proxy-vs-tun` | `/academy/system-proxy-vs-tun/` | academy-article | S | 10,000 | 193 | 162 | 0 | needs_expansion |
| `aca-troubleshooting-timeout` | `/academy/troubleshooting-timeout/` | academy-article | S | 10,000 | 218 | 184 | 0 | needs_expansion |
| `cmp-guangsuyun-vs-flycat` | `/compare/guangsuyun-vs-flycat/` | comparison | S | 10,000 | 234 | 104 | 0 | needs_expansion |
| `cmp-guangsuyun-vs-twilight` | `/compare/guangsuyun-vs-twilight/` | comparison | S | 10,000 | 396 | 203 | 0 | needs_expansion |
| `rev-breezenet` | `/reviews/breezenet/` | brand-review | S | 10,000 | 714 | 569 | 0 | needs_expansion |
| `rev-flycat` | `/reviews/flycat/` | brand-review | S | 10,000 | 633 | 514 | 0 | needs_expansion |
| `rev-twilight` | `/reviews/twilight/` | brand-review | S | 10,000 | 634 | 517 | 0 | needs_expansion |
| `rev-xingdaomeng` | `/reviews/xingdaomeng/` | brand-review | S | 10,000 | 624 | 510 | 0 | needs_expansion |
| `aca-airport-subscription-basics` | `/academy/airport-subscription-basics/` | academy-article | A | 10,000 | 285 | 243 | 0 | needs_expansion |
| `aca-bandwidth-vs-download-speed` | `/academy/bandwidth-vs-download-speed/` | academy-article | A | 10,000 | 171 | 135 | 0 | needs_expansion |
| `aca-bgp-transit-vs-direct` | `/academy/bgp-transit-vs-direct/` | academy-article | A | 10,000 | 234 | 188 | 0 | needs_expansion |
| `aca-client-compatibility-guide` | `/academy/client-compatibility-guide/` | academy-article | A | 10,000 | 171 | 136 | 0 | needs_expansion |
| `aca-consumer-risk-guide` | `/academy/consumer-risk-guide/` | academy-article | A | 10,000 | 173 | 141 | 0 | needs_expansion |
| `aca-dns-configuration` | `/academy/dns-configuration/` | academy-article | A | 10,000 | 204 | 176 | 0 | needs_expansion |
| `aca-latency-jitter-packet-loss` | `/academy/latency-jitter-packet-loss/` | academy-article | A | 10,000 | 193 | 155 | 0 | needs_expansion |
| `aca-network-congestion-peak` | `/academy/network-congestion-peak/` | academy-article | A | 10,000 | 183 | 149 | 0 | needs_expansion |
| `aca-software-security-privacy` | `/academy/software-security-privacy/` | academy-article | A | 10,000 | 213 | 177 | 0 | needs_expansion |
| `aca-traffic-multiplier` | `/academy/traffic-multiplier/` | academy-article | A | 10,000 | 200 | 167 | 0 | needs_expansion |
| `cmp-guangsuyun-vs-breezenet` | `/compare/guangsuyun-vs-breezenet/` | comparison | A | 10,000 | 187 | 103 | 0 | needs_expansion |
| `cmp-guangsuyun-vs-xingdaomeng` | `/compare/guangsuyun-vs-xingdaomeng/` | comparison | A | 10,000 | 155 | 99 | 0 | needs_expansion |
| `rev-ermaoyun` | `/reviews/ermaoyun/` | brand-review | A | 10,000 | 572 | 462 | 0 | needs_expansion |
| `rev-kuaili` | `/reviews/kuaili/` | brand-review | A | 10,000 | 688 | 562 | 0 | needs_expansion |
| `rev-u1s1` | `/reviews/u1s1/` | brand-review | A | 10,000 | 571 | 469 | 0 | needs_expansion |
| `rev-weituyun` | `/reviews/weituyun/` | brand-review | A | 10,000 | 595 | 488 | 0 | needs_expansion |
| `rev-xiaoming-cloud` | `/reviews/xiaoming-cloud/` | brand-review | A | 10,000 | 707 | 582 | 0 | needs_expansion |
| `rev-yinxingren` | `/reviews/yinxingren/` | brand-review | A | 10,000 | 606 | 486 | 0 | needs_expansion |
| `aca-node-regions-latency` | `/academy/node-regions-latency/` | academy-article | B | 10,000 | 217 | 176 | 0 | needs_expansion |
| `aca-subscription-management` | `/academy/subscription-management/` | academy-article | B | 10,000 | 182 | 146 | 0 | needs_expansion |
| `rev-firefly` | `/reviews/firefly/` | brand-review | B | 10,000 | 594 | 496 | 0 | needs_expansion |
| `rev-lingmao` | `/reviews/lingmao/` | brand-review | B | 10,000 | 617 | 501 | 0 | needs_expansion |
| `rev-quanqiuyun` | `/reviews/quanqiuyun/` | brand-review | B | 10,000 | 590 | 481 | 0 | needs_expansion |
| `rev-shanyue` | `/reviews/shanyue/` | brand-review | B | 10,000 | 596 | 489 | 0 | needs_expansion |
| `rev-sogoyun` | `/reviews/sogoyun/` | brand-review | B | 10,000 | 594 | 493 | 0 | needs_expansion |
| `rev-wuyou` | `/reviews/wuyou/` | brand-review | B | 10,000 | 619 | 504 | 0 | needs_expansion |
| `rev-yifanyun` | `/reviews/yifanyun/` | brand-review | B | 10,000 | 588 | 481 | 0 | needs_expansion |

## 资料受阻品牌评测（15 篇 blocked-evidence，不做无依据万字扩写）

| URL | 品牌 | 阻断类型 | 原因说明 |
| :--- | :--- | :--- | :--- |
| `/reviews/dalaoyun/` | 大佬云 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/sujie/` | 速界 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/yuzhouyun/` | 宇宙云 深度评测 | `historical_brand` | 原始资料标为 historical 历史档案，未核实当前在售状态，严禁编造现行评测或强行凑万字。 |
| `/reviews/jilianyun/` | 极连云 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/guangnianti/` | 光年梯 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/kexinyun/` | 可信云 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/shandianshu/` | 闪电鼠 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/yunjiexian/` | 云界线 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/liulianyun/` | 榴莲云 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/shenxing/` | 神行加速 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/huanqiuti/` | 环球梯 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/tiziyun/` | 梯子云 深度评测 | `missing_plan_table` | 原始资料缺少完整套餐价格与流量表（待补资料），按 §11.1 与 §16 标为 blocked-evidence，不以虚构价格填充万字。 |
| `/reviews/lingdongyun/` | 灵动云 深度评测 | `historical_brand` | 原始资料标为 historical 历史档案，未核实当前在售状态，严禁编造现行评测或强行凑万字。 |
| `/reviews/langwang/` | 浪网 深度评测 | `historical_brand` | 原始资料标为 historical 历史档案，未核实当前在售状态，严禁编造现行评测或强行凑万字。 |
| `/reviews/edge-node/` | 边缘节点 深度评测 | `historical_brand` | 原始资料标为 historical 历史档案，未核实当前在售状态，严禁编造现行评测或强行凑万字。 |

## 合理例外清单（33 篇 /brands/ 实体档案）

- 全部 33 个 `/brands/<slug>/` 页面定位为纯品牌事实、参数表与历史状态档案（Entity Dossier），与 `/reviews/<slug>/` 明确分工、避免关键词内耗与重复正文。
