<script setup lang="ts">
import { computed, ref } from 'vue'
import { PLANS, BRANDS, formatDataStatusLabel } from '../../utils/catalog'

const cycle = ref<'all' | 'monthly' | 'annual' | 'one_time'>('all')
const includeHist = ref(false)
const sortBy = ref<'price_asc' | 'unit_asc' | 'traffic_desc'>('price_asc')

const activeSlugs = computed(() => {
  return new Set(BRANDS.filter((b) => includeHist.value || b.operatingStatus !== 'historical').map((b) => b.slug))
})

const rows = computed(() => {
  return PLANS.filter((p) => {
    if (!activeSlugs.value.has(p.brandSlug)) return false
    if (!includeHist.value && p.saleStatus === 'historical') return false
    if (cycle.value !== 'all' && p.billingCycle !== cycle.value) return false
    return true
  }).sort((a, b) => {
    if (sortBy.value === 'unit_asc') {
      return (a.unitCostPerGB ?? 999) - (b.unitCostPerGB ?? 999)
    }
    if (sortBy.value === 'traffic_desc') {
      return (b.trafficGB ?? -1) - (a.trafficGB ?? -1)
    }
    return (a.actualPriceCNY ?? 99999) - (b.actualPriceCNY ?? 99999)
  })
})
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 01 · 全库套餐价格比较器</h3>
      <p>按计费周期筛选，严格同步展示实付金额、折合月价、流量重置口径与资料状态。</p>
    </div>

    <div class="jw-tool-controls">
      <label>
        <span>计费周期：</span>
        <select v-model="cycle" class="jw-input">
          <option value="all">全部周期</option>
          <option value="monthly">仅月付</option>
          <option value="annual">仅年付</option>
          <option value="one_time">仅一次性/不限时</option>
        </select>
      </label>

      <label>
        <span>排序依据：</span>
        <select v-model="sortBy" class="jw-input">
          <option value="price_asc">实付金额从低到高</option>
          <option value="unit_asc">每 GB 成本从低到高</option>
          <option value="traffic_desc">流量额度从高到低</option>
        </select>
      </label>

      <label class="jw-check">
        <input v-model="includeHist" type="checkbox" />
        <span>包含历史档案 (historical)</span>
      </label>
    </div>

    <p style="font-size: 13px; color: var(--jw-ink-muted); margin: 8px 0;">
      共匹配 <strong>{{ rows.length }}</strong> 条套餐记录（客观计算，不受商业排序影响）。
    </p>

    <table class="tabular-nums">
      <thead>
        <tr>
          <th>品牌</th>
          <th>套餐名称</th>
          <th>周期</th>
          <th>实付金额</th>
          <th>折合月价</th>
          <th>流量</th>
          <th>状态</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="r in rows.slice(0, 60)" :key="r.id">
          <td><a :href="`/brands/${r.brandSlug}/`">{{ r.brandName }}</a></td>
          <td>{{ r.planName }}</td>
          <td>{{ r.billingLabel }}</td>
          <td><strong>{{ r.priceRaw }}</strong></td>
          <td>{{ r.monthlyEquivalentCNY !== null ? `¥${r.monthlyEquivalentCNY}/月` : '一次性总包' }}</td>
          <td>{{ r.trafficGB !== null ? `${r.trafficRaw} (${r.trafficPeriodRaw})` : '待核实' }}</td>
          <td>{{ formatDataStatusLabel(r.dataStatus) }}</td>
        </tr>
      </tbody>
    </table>
    <p v-if="rows.length > 60" style="font-size: 12.5px; color: var(--jw-ink-muted);">
      当前表格展示前 60 条结果，请切换周期筛选缩小范围。
    </p>
  </div>
</template>

<style scoped>
.jw-tool-card {
  background: var(--jw-surface);
  border: 1px solid var(--jw-border);
  border-radius: var(--jw-radius-lg);
  padding: 20px;
  margin: 18px 0;
}
.jw-tool-head h3 {
  margin: 0 0 6px;
}
.jw-tool-head p {
  margin: 0 0 14px;
  font-size: 13.5px;
  color: var(--jw-ink-muted);
}
.jw-tool-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
}
.jw-tool-controls label {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 13.5px;
}
.jw-input {
  padding: 6px 10px;
  border: 1px solid var(--jw-border);
  border-radius: var(--jw-radius-sm);
  background: var(--jw-canvas);
  color: var(--jw-ink);
}
</style>
