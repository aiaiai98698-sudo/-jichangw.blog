import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import './styles/platinum.css'

import PlatinumLayout from './layouts/PlatinumLayout.vue'
import AffiliateCta from './components/AffiliateCta.vue'
import GuangsuyunShowcase from './components/GuangsuyunShowcase.vue'
import PlanTable from './components/PlanTable.vue'
import BrandDirectory from './components/BrandDirectory.vue'
import ClientDirectory from './components/ClientDirectory.vue'
import EvidenceBadge from './components/EvidenceBadge.vue'
import FaqSection from './components/FaqSection.vue'
import PlatinumLabCharts from './components/PlatinumLabCharts.vue'
import ObjectiveRankingBoard from './components/ObjectiveRankingBoard.vue'
import SpeedtestGallery from './components/SpeedtestGallery.vue'
import HtmlSitemap from './components/HtmlSitemap.vue'

import PlanPriceComparator from './components/tools/PlanPriceComparator.vue'
import BudgetBrandFinder from './components/tools/BudgetBrandFinder.vue'
import AnnualCostCalculator from './components/tools/AnnualCostCalculator.vue'
import UnitCostCalculator from './components/tools/UnitCostCalculator.vue'
import TrafficEstimator from './components/tools/TrafficEstimator.vue'
import BrandComparator from './components/tools/BrandComparator.vue'
import ClientCompatFinder from './components/tools/ClientCompatFinder.vue'
import EvidenceExplorer from './components/tools/EvidenceExplorer.vue'
import FaultDiagnosticWizard from './components/tools/FaultDiagnosticWizard.vue'

export default {
  extends: DefaultTheme,
  Layout: PlatinumLayout,
  enhanceApp({ app }) {
    app.component('AffiliateCta', AffiliateCta)
    app.component('GuangsuyunShowcase', GuangsuyunShowcase)
    app.component('PlanTable', PlanTable)
    app.component('BrandDirectory', BrandDirectory)
    app.component('ClientDirectory', ClientDirectory)
    app.component('EvidenceBadge', EvidenceBadge)
    app.component('FaqSection', FaqSection)
    app.component('PlatinumLabCharts', PlatinumLabCharts)
    app.component('ObjectiveRankingBoard', ObjectiveRankingBoard)
    app.component('SpeedtestGallery', SpeedtestGallery)
    app.component('HtmlSitemap', HtmlSitemap)

    app.component('PlanPriceComparator', PlanPriceComparator)
    app.component('BudgetBrandFinder', BudgetBrandFinder)
    app.component('AnnualCostCalculator', AnnualCostCalculator)
    app.component('UnitCostCalculator', UnitCostCalculator)
    app.component('TrafficEstimator', TrafficEstimator)
    app.component('BrandComparator', BrandComparator)
    app.component('ClientCompatFinder', ClientCompatFinder)
    app.component('EvidenceExplorer', EvidenceExplorer)
    app.component('FaultDiagnosticWizard', FaultDiagnosticWizard)
  }
} satisfies Theme
