<script setup lang="ts">
import { computed } from 'vue'
import { getCommercialFeaturedBrands, getEvidenceByBrand } from '../utils/catalog'
import {
  getEvidenceCoverageRanking,
  getObjectiveAnnualRanking,
  getObjectiveMonthlyRanking,
  getUnitCostRanking
} from '../utils/calculators'

const props = defineProps<{
  board: 'editorial' | 'monthly-price' | 'annual-price' | 'unit-cost' | 'large-traffic' | 'one-time' | 'evidence-coverage'
}>()

const commercial = computed(() => getCommercialFeaturedBrands())
const monthly = computed(() => getObjectiveMonthlyRanking())
const annual = computed(() => getObjectiveAnnualRanking())
const unitMonthly = computed(() => getUnitCostRanking('monthly_reset').slice(0, 20))
const unitOnetime = computed(() => getUnitCostRanking('one_time_total'))
const coverage = computed(() => getEvidenceCoverageRanking())
</script>

<template>
  <div class="jw-ranking-board">
    <div v-if="board === 'editorial'">
      <div class="jw-rank-notice warn">
        <strong>商业推荐排序声明：</strong>本榜按本站商业展示配置顺序排列（第 1–14 名），含推广佣金关系；商业顺序不代表客观测速、稳定性或价格最低排名。
      </div>
      <table class="tabular-nums">
        <thead>
          <tr><th>商业位序</th><th>品牌</th><th>建档运营时间</th><th>线路/协议</th><th>实测证据图</th><th>评测入口</th></tr>
        </thead>
        <tbody>
          <tr v-for="b in commercial" :key="b.slug">
            <td><strong>#{{ String(b.commercialRank).padStart(2, '0') }}</strong></td>
            <td><a :href="`/reviews/${b.slug}/`">{{ b.name }}</a> <span v-if="b.isPrimaryPromote" class="jw-badge jw-badge-gold">第一主推</span></td>
            <td>{{ b.foundedNote }}</td>
            <td>{{ [...b.routes, ...b.protocols].join(' · ') || '待核实' }}</td>
            <td>{{ getEvidenceByBrand(b.slug).length }} 张</td>
            <td><a :href="`/reviews/${b.slug}/`">深度评测</a> · <a :href="`/brands/${b.slug}/`">档案</a></td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="board === 'monthly-price'">
      <div class="jw-rank-notice ok">
        <strong>客观参数计算：</strong>排除 4 家 historical 历史品牌，严格按在售记录的最低实际月付金额升序排列。
      </div>
      <table class="tabular-nums">
        <thead><tr><th>客观排名</th><th>品牌</th><th>入门月付套餐</th><th>实际月付</th><th>月流量</th></tr></thead>
        <tbody>
          <tr v-for="(item, idx) in monthly" :key="item.brand.slug">
            <td>#{{ idx + 1 }}</td>
            <td><a :href="`/reviews/${item.brand.slug}/`">{{ item.brand.name }}</a></td>
            <td>{{ item.plan.planName }}</td>
            <td><strong>¥{{ item.plan.actualPriceCNY }}</strong></td>
            <td>{{ item.plan.trafficRaw }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="board === 'annual-price'">
      <div class="jw-rank-notice ok">
        <strong>客观年付门槛：</strong>仅纳入明确提供年付总价的品牌（不含仅有“约X元/月”估算而缺总价者），同步展示年付实付总额与折合月价。
      </div>
      <table class="tabular-nums">
        <thead><tr><th>客观排名</th><th>品牌</th><th>年付套餐</th><th>年付实付</th><th>折合月价</th><th>流量口径</th></tr></thead>
        <tbody>
          <tr v-for="(item, idx) in annual" :key="item.brand.slug">
            <td>#{{ idx + 1 }}</td>
            <td><a :href="`/reviews/${item.brand.slug}/`">{{ item.brand.name }}</a></td>
            <td>{{ item.plan.planName }}</td>
            <td><strong>¥{{ item.plan.actualPriceCNY }}/年</strong></td>
            <td>¥{{ item.plan.monthlyEquivalentCNY }}/月</td>
            <td>{{ item.plan.trafficRaw }}（{{ item.plan.trafficPeriodRaw }}）</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="board === 'unit-cost'">
      <div class="jw-rank-notice ok">
        <strong>分口径单位成本：</strong>月重置周期套餐与一次性总流量包计费模型不同，以下分设两张独立榜单展示，不混合排序。
      </div>
      <h4>A. 月重置周期套餐每 GB 成本前 20 名</h4>
      <table class="tabular-nums">
        <thead><tr><th>排名</th><th>品牌</th><th>套餐</th><th>实付</th><th>流量</th><th>每 GB 成本</th></tr></thead>
        <tbody>
          <tr v-for="(item, idx) in unitMonthly" :key="item.plan.id">
            <td>#{{ idx + 1 }}</td>
            <td><a :href="`/brands/${item.brand.slug}/`">{{ item.brand.name }}</a></td>
            <td>{{ item.plan.planName }}</td>
            <td>{{ item.plan.priceRaw }}</td>
            <td>{{ item.plan.trafficRaw }}/月</td>
            <td><strong>¥{{ item.metricValue.toFixed(3) }}/GB</strong></td>
          </tr>
        </tbody>
      </table>
      <h4>B. 一次性/不限时流量包每 GB 成本榜</h4>
      <table class="tabular-nums">
        <thead><tr><th>排名</th><th>品牌</th><th>套餐</th><th>一次性实付</th><th>总流量</th><th>每 GB 成本</th></tr></thead>
        <tbody>
          <tr v-for="(item, idx) in unitOnetime" :key="item.plan.id">
            <td>#{{ idx + 1 }}</td>
            <td><a :href="`/brands/${item.brand.slug}/`">{{ item.brand.name }}</a></td>
            <td>{{ item.plan.planName }}</td>
            <td>{{ item.plan.priceRaw }}</td>
            <td>{{ item.plan.trafficRaw }}</td>
            <td><strong>¥{{ item.metricValue.toFixed(3) }}/GB</strong></td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="board === 'one-time'">
      <div class="jw-rank-notice ok">
        <strong>一次性流量包说明：</strong>“不限时/永久流量”仅指流量不按月清零，不代表永久运营保证。以下按一次性实付金额升序排列。
      </div>
      <table class="tabular-nums">
        <thead><tr><th>品牌</th><th>套餐名</th><th>一次性实付</th><th>总流量额度</th><th>每 GB 成本</th></tr></thead>
        <tbody>
          <tr v-for="item in [...unitOnetime].sort((a, b) => (a.plan.actualPriceCNY ?? 0) - (b.plan.actualPriceCNY ?? 0))" :key="item.plan.id">
            <td><a :href="`/reviews/${item.brand.slug}/`">{{ item.brand.name }}</a></td>
            <td>{{ item.plan.planName }}</td>
            <td><strong>{{ item.plan.priceRaw }}</strong></td>
            <td>{{ item.plan.trafficRaw }}</td>
            <td>¥{{ item.metricValue.toFixed(3) }}/GB</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="board === 'evidence-coverage'">
      <div class="jw-rank-notice ok">
        <strong>数据与证据完整度榜：</strong>统计品牌在 7 项档案与实测字段上的覆盖度，反映研究证据丰度，不代表网络速度排名。
      </div>
      <table class="tabular-nums">
        <thead><tr><th>排名</th><th>品牌</th><th>完整度</th><th>2026-08-11 PNG</th><th>完整套餐表</th><th>缺失项数量</th></tr></thead>
        <tbody>
          <tr v-for="(row, idx) in coverage" :key="row.brand.slug">
            <td>#{{ idx + 1 }}</td>
            <td><a :href="`/brands/${row.brand.slug}/`">{{ row.brand.name }}</a></td>
            <td><strong>{{ row.score }}/{{ row.total }} ({{ row.percent }}%)</strong></td>
            <td>{{ row.brand.hasSpeedtestScreenshot ? '有' : '无' }}</td>
            <td>{{ row.brand.planCount > 0 ? `${row.brand.planCount} 档` : '待核实' }}</td>
            <td>{{ row.brand.missingFields.length }} 项</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.jw-rank-notice { padding: 12px 16px; border-radius: var(--jw-radius-sm); font-size: 13.5px; margin: 12px 0 16px; }
.jw-rank-notice.warn { background: var(--jw-warn-bg); color: var(--jw-warn); border-left: 3px solid var(--jw-champagne); }
.jw-rank-notice.ok { background: var(--jw-info-bg); color: var(--jw-info); border-left: 3px solid #234e70; }
</style>
