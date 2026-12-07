import siteConfig from '../../../../data/site-config.json'
import brandsData from '../../../../data/brands.json'
import plansData from '../../../../data/plans.json'
import affiliateLinksData from '../../../../data/affiliate-links.json'
import clientsData from '../../../../data/clients.json'
import compatibilityData from '../../../../data/compatibility.json'
import protocolsData from '../../../../data/protocols.json'
import routesData from '../../../../data/routes.json'
import regionsData from '../../../../data/regions.json'
import performanceData from '../../../../data/performance.json'
import availabilityData from '../../../../data/availability.json'
import evidenceData from '../../../../data/evidence.json'
import riskEventsData from '../../../../data/risk-events.json'
import rankingRulesData from '../../../../data/ranking-rules.json'
import editorialUpdatesData from '../../../../data/editorial-updates.json'
import priceHistoryData from '../../../../data/price-history.json'

export type BrandRecord = (typeof brandsData)[number]
export type PlanRecord = (typeof plansData)[number]
export type AffiliateLinkRecord = (typeof affiliateLinksData)[number]
export type ClientRecord = (typeof clientsData)[number]
export type CompatibilityRecord = (typeof compatibilityData)[number]
export type EvidenceRecord = (typeof evidenceData)[number]

export const SITE_CONFIG = siteConfig
export const BRANDS: BrandRecord[] = brandsData
export const PLANS: PlanRecord[] = plansData
export const AFFILIATE_LINKS: AffiliateLinkRecord[] = affiliateLinksData
export const CLIENTS: ClientRecord[] = clientsData
export const COMPATIBILITY: CompatibilityRecord[] = compatibilityData
export const PROTOCOLS = protocolsData
export const ROUTES = routesData
export const REGIONS = regionsData
export const PERFORMANCE = performanceData
export const AVAILABILITY = availabilityData
export const EVIDENCE: EvidenceRecord[] = evidenceData
export const RISK_EVENTS = riskEventsData
export const RANKING_RULES = rankingRulesData
export const EDITORIAL_UPDATES = editorialUpdatesData
export const PRICE_HISTORY = priceHistoryData

export function getBrandBySlug(slug: string): BrandRecord | undefined {
  return BRANDS.find((b) => b.slug === slug)
}

export function getPlansByBrand(slug: string, includeHistorical = false): PlanRecord[] {
  return PLANS.filter(
    (p) => p.brandSlug === slug && (includeHistorical || p.saleStatus !== 'historical')
  )
}

export function getAffiliateByBrand(slug: string): AffiliateLinkRecord | undefined {
  return AFFILIATE_LINKS.find((a) => a.brandSlug === slug)
}

export function getClientBySlug(slug: string): ClientRecord | undefined {
  return CLIENTS.find((c) => c.slug === slug)
}

export function getCompatibilityByBrand(slug: string): CompatibilityRecord | undefined {
  return COMPATIBILITY.find((c) => c.brandSlug === slug)
}

export function getEvidenceByBrand(slug: string): EvidenceRecord[] {
  return EVIDENCE.filter((e) => e.brandSlug === slug)
}

export function getCommercialFeaturedBrands(): BrandRecord[] {
  return BRANDS.filter((b) => b.isFeaturedCommercial).sort(
    (a, b) => (a.commercialRank ?? 999) - (b.commercialRank ?? 999)
  )
}

export function formatDataStatusLabel(status: string): string {
  const map: Record<string, string> = {
    verified: '已核验',
    measured: '原始实测截图',
    user_supplied: '用户提供资料',
    vendor_reported: '厂商公开/来源资料',
    third_party: '第三方记录',
    historical: '历史档案（已停更或未核实）',
    pending: '待核实',
    pending_verification: '运营状态待核实',
    unknown: '未知',
    'review-required': '待编辑复核',
    not_supported: '不支持'
  }
  return map[status] ?? status
}
