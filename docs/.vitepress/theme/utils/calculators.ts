import { BRANDS, COMPATIBILITY, PLANS, type BrandRecord, type PlanRecord } from './catalog'

export interface ObjectiveRankingItem {
  brand: BrandRecord
  plan: PlanRecord
  metricLabel: string
  metricValue: number
}

/**
 * 客观月付入门榜：排除 historical 品牌及历史套餐，按最低月付实际支付金额升序排列。
 */
export function getObjectiveMonthlyRanking(): ObjectiveRankingItem[] {
  const activeSlugs = new Set(
    BRANDS.filter((b) => b.operatingStatus !== 'historical').map((b) => b.slug)
  )
  const items: ObjectiveRankingItem[] = []
  for (const slug of activeSlugs) {
    const monthlyPlans = PLANS.filter(
      (p) =>
        p.brandSlug === slug &&
        p.billingCycle === 'monthly' &&
        p.saleStatus !== 'historical' &&
        typeof p.actualPriceCNY === 'number'
    ).sort((a, b) => (a.actualPriceCNY ?? 99999) - (b.actualPriceCNY ?? 99999))
    if (monthlyPlans.length > 0) {
      const brand = BRANDS.find((b) => b.slug === slug)!
      const plan = monthlyPlans[0]
      items.push({
        brand,
        plan,
        metricLabel: `¥${plan.actualPriceCNY}/月 (${plan.trafficRaw})`,
        metricValue: plan.actualPriceCNY!
      })
    }
  }
  return items.sort((a, b) => a.metricValue - b.metricValue)
}

/**
 * 客观年付门槛榜：仅纳入非 historical 且有明确年付实付总额的套餐。
 */
export function getObjectiveAnnualRanking(): ObjectiveRankingItem[] {
  const activeSlugs = new Set(
    BRANDS.filter((b) => b.operatingStatus !== 'historical').map((b) => b.slug)
  )
  const items: ObjectiveRankingItem[] = []
  for (const slug of activeSlugs) {
    const annualPlans = PLANS.filter(
      (p) =>
        p.brandSlug === slug &&
        p.billingCycle === 'annual' &&
        p.saleStatus !== 'historical' &&
        typeof p.actualPriceCNY === 'number'
    ).sort((a, b) => (a.actualPriceCNY ?? 99999) - (b.actualPriceCNY ?? 99999))
    if (annualPlans.length > 0) {
      const brand = BRANDS.find((b) => b.slug === slug)!
      const plan = annualPlans[0]
      items.push({
        brand,
        plan,
        metricLabel: `¥${plan.actualPriceCNY}/年（折合 ¥${plan.monthlyEquivalentCNY}/月）`,
        metricValue: plan.actualPriceCNY!
      })
    }
  }
  return items.sort((a, b) => a.metricValue - b.metricValue)
}

/**
 * 单位流量成本榜（严格分流 monthly_reset 与 one_time_total，绝不混合口径）。
 */
export function getUnitCostRanking(mode: 'monthly_reset' | 'one_time_total'): ObjectiveRankingItem[] {
  const activeSlugs = new Set(
    BRANDS.filter((b) => b.operatingStatus !== 'historical').map((b) => b.slug)
  )
  const items: ObjectiveRankingItem[] = []
  for (const plan of PLANS) {
    if (
      activeSlugs.has(plan.brandSlug) &&
      plan.saleStatus !== 'historical' &&
      plan.trafficResetMode === mode &&
      typeof plan.unitCostPerGB === 'number' &&
      plan.unitCostPerGB > 0
    ) {
      const brand = BRANDS.find((b) => b.slug === plan.brandSlug)!
      items.push({
        brand,
        plan,
        metricLabel: `¥${plan.unitCostPerGB.toFixed(3)} / GB`,
        metricValue: plan.unitCostPerGB
      })
    }
  }
  return items.sort((a, b) => a.metricValue - b.metricValue)
}

/**
 * 数据与证据完整度计算（客观统计字段覆盖率，不代表网速）。
 */
export function getEvidenceCoverageRanking() {
  return BRANDS.map((b) => {
    const checks = [
      { key: '完整套餐表', ok: b.planCount > 0 },
      { key: '2026-08-11 实测图', ok: b.hasSpeedtestScreenshot },
      { key: '文字测速记录', ok: b.hasSpeedtestText },
      { key: '明确协议', ok: b.protocols.length > 0 },
      { key: '明确线路', ok: b.routes.length > 0 },
      { key: '客户端记录', ok: b.clientsRecorded.length > 0 },
      { key: '光速云专属解锁图', ok: b.hasGuangsuyunUnlockImages }
    ]
    const score = checks.filter((c) => c.ok).length
    const percent = Math.round((score / checks.length) * 100)
    return { brand: b, checks, score, total: checks.length, percent }
  }).sort((a, b) => b.score - a.score || a.brand.rawNumber - b.brand.rawNumber)
}

export interface AnnualCostResult {
  valid: boolean
  error?: string
  annualTotal: number | null
  effectiveMonthly: number | null
  renewalConfirmed: boolean
  note: string
}

export function calculateAnnualCost(
  price: number,
  cycle: 'monthly' | 'quarterly' | 'semiannual' | 'annual' | 'one_time',
  renewalConfirmed = false
): AnnualCostResult {
  if (!Number.isFinite(price) || price <= 0) {
    return {
      valid: false,
      error: '请输入大于 0 的有效金额（CNY）。',
      annualTotal: null,
      effectiveMonthly: null,
      renewalConfirmed,
      note: '无效输入'
    }
  }
  if (cycle === 'one_time') {
    return {
      valid: true,
      annualTotal: Number(price.toFixed(2)),
      effectiveMonthly: null,
      renewalConfirmed: false,
      note: '一次性流量包按总流量消耗，不按年周期续费，故不折算固定月均开销。'
    }
  }
  const mult: Record<string, number> = {
    monthly: 12,
    quarterly: 4,
    semiannual: 2,
    annual: 1
  }
  const annualTotal = Number((price * mult[cycle]).toFixed(2))
  const effectiveMonthly = Number((annualTotal / 12).toFixed(2))
  return {
    valid: true,
    annualTotal,
    effectiveMonthly,
    renewalConfirmed,
    note: renewalConfirmed
      ? '按当前已确认同价续费条件测算。'
      : '提示：续费同价政策待官方确认，实际次年续费金额可能随活动变化。'
  }
}

export interface UnitCostCalcResult {
  valid: boolean
  error?: string
  costPerGB: number | null
  formulaText: string
}

export function calculateUnitCostPerGB(
  actualPriceCNY: number,
  trafficGB: number,
  months: number,
  mode: 'monthly_reset' | 'one_time_total'
): UnitCostCalcResult {
  if (!Number.isFinite(actualPriceCNY) || actualPriceCNY <= 0) {
    return { valid: false, error: '套餐实付金额必须大于 0。', costPerGB: null, formulaText: '' }
  }
  if (!Number.isFinite(trafficGB) || trafficGB <= 0) {
    return { valid: false, error: '可用流量（GB）必须大于 0。', costPerGB: null, formulaText: '' }
  }
  if (mode === 'monthly_reset') {
    if (!Number.isFinite(months) || months <= 0) {
      return { valid: false, error: '月重置套餐周期月数必须大于 0。', costPerGB: null, formulaText: '' }
    }
    const totalGB = trafficGB * months
    const cost = Number((actualPriceCNY / totalGB).toFixed(4))
    return {
      valid: true,
      costPerGB: cost,
      formulaText: `¥${actualPriceCNY} ÷ (${trafficGB} GB/月 × ${months} 个月) = ¥${cost.toFixed(4)} / GB`
    }
  }
  const cost = Number((actualPriceCNY / trafficGB).toFixed(4))
  return {
    valid: true,
    costPerGB: cost,
    formulaText: `¥${actualPriceCNY} ÷ ${trafficGB} GB（一次性总流量）= ¥${cost.toFixed(4)} / GB`
  }
}

export interface TrafficEstimateInput {
  dailyWebHours: number
  dailyVideoHours: number
  videoQuality: '1080p' | '4k'
  dailyAiRequests: number
  syncGBPerMonth: number
  multiplier: number
}

export function estimateMonthlyTraffic(input: TrafficEstimateInput) {
  const clamp = (v: number) => (Number.isFinite(v) && v >= 0 ? v : 0)
  const webHours = clamp(input.dailyWebHours)
  const videoHours = clamp(input.dailyVideoHours)
  const aiReqs = clamp(input.dailyAiRequests)
  const syncGB = clamp(input.syncGBPerMonth)
  const mult = Number.isFinite(input.multiplier) && input.multiplier > 0 ? input.multiplier : 1

  // Conservative industry heuristics (clearly shown as assumptions)
  const webMonthly = webHours * 30 * 0.12 // ~120MB/hr browsing/chat
  const videoRatePerHr = input.videoQuality === '4k' ? 6.5 : 2.2
  const videoMonthly = videoHours * 30 * videoRatePerHr
  const aiMonthly = aiReqs * 30 * 0.004 // ~4MB per rich AI session
  const rawBaseGB = Number((webMonthly + videoMonthly + aiMonthly + syncGB).toFixed(1))
  const billedGB = Number((rawBaseGB * mult).toFixed(1))

  return {
    rawBaseGB,
    billedGB,
    recommendedMinGB: Math.ceil(billedGB * 1.15),
    recommendedMaxGB: Math.ceil(billedGB * 1.35),
    assumptions: [
      '日常网页与办公按 0.12 GB/小时估算',
      `视频流媒体按 ${input.videoQuality === '4k' ? '6.5 GB/小时 (4K)' : '2.2 GB/小时 (1080p)'} 估算`,
      'AI 对话与工具请求按 4 MB/次估算',
      `计费倍率按 ${mult}x 乘算并预留 15%–35% 波动缓冲`
    ]
  }
}

export function filterPlansByBudget(
  maxMonthlyCNY: number,
  minTrafficGB: number,
  cycleFilter: string,
  includeHistorical = false
) {
  if (!Number.isFinite(maxMonthlyCNY) || maxMonthlyCNY <= 0) return []
  const minT = Number.isFinite(minTrafficGB) && minTrafficGB >= 0 ? minTrafficGB : 0
  const activeSlugs = new Set(
    BRANDS.filter((b) => includeHistorical || b.operatingStatus !== 'historical').map((b) => b.slug)
  )
  return PLANS.filter((p) => {
    if (!activeSlugs.has(p.brandSlug)) return false
    if (!includeHistorical && p.saleStatus === 'historical') return false
    if (cycleFilter !== 'all' && p.billingCycle !== cycleFilter) return false
    const priceToCheck = p.billingCycle === 'one_time' ? p.actualPriceCNY : p.monthlyEquivalentCNY ?? p.actualPriceCNY
    if (priceToCheck === null || priceToCheck > maxMonthlyCNY) return false
    if (p.trafficGB === null || p.trafficGB < minT) return false
    return true
  }).sort((a, b) => (a.monthlyEquivalentCNY ?? a.actualPriceCNY ?? 9999) - (b.monthlyEquivalentCNY ?? b.actualPriceCNY ?? 9999))
}

export function queryClientCompatibility(platform: string, clientKey: string, onlyVerified: boolean) {
  return BRANDS.map((b) => {
    const compat = COMPATIBILITY.find((c) => c.brandSlug === b.slug)
    return { brand: b, compat }
  }).filter(({ brand, compat }) => {
    if (!compat) return false
    if (onlyVerified && compat.thirdPartySubscriptionPolicy !== 'vendor_reported') return false
    if (clientKey === 'clash-verge-rev' && compat.clashVergeRev === 'not_supported') return false
    if (clientKey === 'shadowrocket' && compat.shadowrocket === 'not_supported') return false
    if (clientKey === 'v2rayn' && compat.v2rayN === 'not_supported') return false
    if (clientKey === 'sing-box' && compat.singBoxClients === 'not_supported') return false
    if (onlyVerified) {
      if (clientKey === 'clash-verge-rev') return compat.clashVergeRev === 'verified_compatible'
      if (clientKey === 'shadowrocket') return compat.shadowrocket === 'verified_compatible'
      if (clientKey === 'v2rayn') return compat.v2rayN === 'verified_compatible'
      if (clientKey === 'sing-box') return compat.singBoxClients === 'verified_compatible'
    }
    return brand.operatingStatus !== 'historical'
  })
}
