import { describe, expect, it } from 'vitest'
import {
  AFFILIATE_LINKS,
  BRANDS,
  CLIENTS,
  EVIDENCE,
  PLANS,
  SITE_CONFIG,
  getCommercialFeaturedBrands
} from '../docs/.vitepress/theme/utils/catalog'
import {
  calculateAnnualCost,
  calculateUnitCostPerGB,
  estimateMonthlyTraffic,
  filterPlansByBudget,
  getEvidenceCoverageRanking,
  getObjectiveAnnualRanking,
  getObjectiveMonthlyRanking,
  getUnitCostRanking,
  queryClientCompatibility
} from '../docs/.vitepress/theme/utils/calculators'

describe('Data Integrity & Brand Audits', () => {
  it('has 33 unique brand slugs and 225 raw extracted plans', () => {
    expect(BRANDS.length).toBe(33)
    const slugs = new Set(BRANDS.map((b) => b.slug))
    expect(slugs.size).toBe(33)
    expect(PLANS.length).toBe(225)
  })

  it('keeps the exact 14-brand commercial order starting with Guangsuyun', () => {
    const commercial = getCommercialFeaturedBrands()
    expect(commercial.length).toBe(14)
    expect(commercial[0].slug).toBe('guangsuyun')
    expect(commercial[0].name).toBe('光速云')
    expect(commercial[1].name).toBe('暮光加速')
    expect(commercial[10].name).toBe('光年梯')
    expect(commercial[13].name).toBe('小明 Cloud')
  })

  it('preserves Guangsuyun exact affiliate link and AMM coupon', () => {
    const gsyAff = AFFILIATE_LINKS.find((a) => a.brandSlug === 'guangsuyun')
    expect(gsyAff?.primaryUrl).toBe('https://sahude.gsyvipaff.com/#/?code=keqgvT5Y')
    const gsy = BRANDS.find((b) => b.slug === 'guangsuyun')
    expect(gsy?.coupons).toContain('AMM')
  })

  it('marks 4 historical brands and excludes them from objective active rankings', () => {
    const hist = BRANDS.filter((b) => b.operatingStatus === 'historical')
    expect(hist.length).toBe(4)
    const histSlugs = new Set(hist.map((h) => h.slug))
    const monthly = getObjectiveMonthlyRanking()
    const annual = getObjectiveAnnualRanking()
    expect(monthly.every((m) => !histSlugs.has(m.brand.slug))).toBe(true)
    expect(annual.every((a) => !histSlugs.has(a.brand.slug))).toBe(true)
  })

  it('keeps 24 clients and 22 evidence screenshots', () => {
    expect(CLIENTS.length).toBe(24)
    expect(EVIDENCE.length).toBe(22)
    expect(SITE_CONFIG.indexable).toBe(false)
  })
})

describe('Consumer Calculators & Edge Cases', () => {
  it('separates monthly_reset and one_time_total unit costs', () => {
    const monthlyUnit = getUnitCostRanking('monthly_reset')
    const onetimeUnit = getUnitCostRanking('one_time_total')
    expect(monthlyUnit.every((x) => x.plan.trafficResetMode === 'monthly_reset')).toBe(true)
    expect(onetimeUnit.every((x) => x.plan.trafficResetMode === 'one_time_total')).toBe(true)
  })

  it('validates annual cost calculator for valid, zero, negative, and one_time inputs', () => {
    expect(calculateAnnualCost(25, 'monthly', false).annualTotal).toBe(300)
    expect(calculateAnnualCost(99, 'annual', true).effectiveMonthly).toBe(8.25)
    expect(calculateAnnualCost(147, 'one_time', false).effectiveMonthly).toBeNull()
    expect(calculateAnnualCost(0, 'monthly').valid).toBe(false)
    expect(calculateAnnualCost(-10, 'monthly').valid).toBe(false)
    expect(calculateAnnualCost(Number.NaN, 'monthly').valid).toBe(false)
  })

  it('validates unit cost per GB calculation and rejects zero/invalid values', () => {
    const gsyLight = calculateUnitCostPerGB(99, 69, 12, 'monthly_reset')
    expect(gsyLight.valid).toBe(true)
    expect(gsyLight.costPerGB).toBeCloseTo(0.1196, 3)

    const gsy147 = calculateUnitCostPerGB(147, 247, 1, 'one_time_total')
    expect(gsy147.valid).toBe(true)
    expect(gsy147.costPerGB).toBeCloseTo(0.5951, 3)

    expect(calculateUnitCostPerGB(0, 100, 1, 'monthly_reset').valid).toBe(false)
    expect(calculateUnitCostPerGB(25, 0, 1, 'monthly_reset').valid).toBe(false)
  })

  it('handles budget filtering edge cases and no-result bounds', () => {
    expect(filterPlansByBudget(0, 100, 'monthly')).toEqual([])
    expect(filterPlansByBudget(-5, 100, 'monthly')).toEqual([])
    expect(filterPlansByBudget(1, 50000, 'monthly')).toEqual([])
    const hits = filterPlansByBudget(30, 100, 'monthly')
    expect(hits.length).toBeGreaterThan(0)
    expect(hits.every((p) => (p.monthlyEquivalentCNY ?? p.actualPriceCNY!) <= 30)).toBe(true)
  })

  it('does not include unverified Flycat or unsupported Yinxingren in verified Clash results', () => {
    const verifiedClash = queryClientCompatibility('Windows', 'clash-verge-rev', true)
    const slugs = new Set(verifiedClash.map((x) => x.brand.slug))
    expect(slugs.has('guangsuyun')).toBe(true)
    expect(slugs.has('flycat')).toBe(false)
    expect(slugs.has('yinxingren')).toBe(false)
  })

  it('handles traffic estimator zero and normal inputs', () => {
    const zero = estimateMonthlyTraffic({
      dailyWebHours: 0,
      dailyVideoHours: 0,
      videoQuality: '1080p',
      dailyAiRequests: 0,
      syncGBPerMonth: 0,
      multiplier: 1
    })
    expect(zero.rawBaseGB).toBe(0)
    const coverage = getEvidenceCoverageRanking()
    expect(coverage[0].brand.slug).toBe('guangsuyun')
  })
})
