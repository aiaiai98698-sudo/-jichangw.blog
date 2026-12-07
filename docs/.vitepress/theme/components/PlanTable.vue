<script setup lang="ts">
import { computed, ref } from 'vue'
import { getPlansByBrand, formatDataStatusLabel } from '../utils/catalog'

const props = defineProps<{
  brandSlug: string
  includeHistorical?: boolean
}>()

const cycleFilter = ref('all')
const plans = computed(() => getPlansByBrand(props.brandSlug, props.includeHistorical ?? true))

const filteredPlans = computed(() => {
  if (cycleFilter.value === 'all') return plans.value
  return plans.value.filter((p) => p.billingCycle === cycleFilter.value)
})

const cycles = computed(() => {
  const set = new Set(plans.value.map((p) => p.billingCycle))
  return Array.from(set)
})
</script>

<template>
  <div class="jw-plan-table-wrap">
    <div v-if="plans.length === 0" class="jw-empty-box">
      <strong>完整套餐表待核实：</strong> 原始参考资料仅记录该品牌入门参考价，未提供完整多档套餐明细表，本站不据此自行推算或补齐价格。
    </div>

    <template v-else>
      <div class="jw-filter-bar" data-pagefind-ignore>
        <button
          type="button"
          class="jw-pill"
          :class="{ active: cycleFilter === 'all' }"
          @click="cycleFilter = 'all'"
        >
          全部周期 ({{ plans.length }})
        </button>
        <button
          v-for="c in cycles"
          :key="c"
          type="button"
          class="jw-pill"
          :class="{ active: cycleFilter === c }"
          @click="cycleFilter = c"
        >
          {{ c === 'monthly' ? '月付' : c === 'annual' ? '年付' : c === 'one_time' ? '一次性' : c }}
        </button>
      </div>

      <table class="tabular-nums">
        <thead>
          <tr>
            <th>套餐名称</th>
            <th>计费方式</th>
            <th>实付金额 (CNY)</th>
            <th>折合月价</th>
            <th>流量口径</th>
            <th>单位流量成本</th>
            <th>资料状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in filteredPlans" :key="p.id">
            <td><strong>{{ p.planName }}</strong></td>
            <td>{{ p.billingLabel }}</td>
            <td><strong>{{ p.priceRaw }}</strong></td>
            <td>{{ p.monthlyEquivalentCNY !== null ? `¥${p.monthlyEquivalentCNY}/月` : '一次性非月均' }}</td>
            <td>
              <span v-if="p.trafficGB !== null">{{ p.trafficRaw }}（{{ p.trafficPeriodRaw }}）</span>
              <span v-else style="color: var(--jw-warn);">待核实（原文缺失）</span>
            </td>
            <td>{{ p.unitCostPerGB !== null ? `¥${p.unitCostPerGB.toFixed(3)}/GB` : '待核实' }}</td>
            <td>{{ formatDataStatusLabel(p.dataStatus) }}</td>
          </tr>
        </tbody>
      </table>
    </template>
  </div>
</template>

<style scoped>
.jw-empty-box {
  padding: 16px;
  border: 1px dashed var(--jw-champagne);
  border-radius: var(--jw-radius-md);
  background: var(--jw-warn-bg);
  color: var(--jw-warn);
  font-size: 14px;
}
.jw-filter-bar {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin: 10px 0 8px;
}
.jw-pill {
  padding: 4px 12px;
  border-radius: 999px;
  border: 1px solid var(--jw-border);
  background: var(--jw-surface);
  font-size: 12.5px;
  cursor: pointer;
  color: var(--jw-ink);
}
.jw-pill.active {
  background: var(--jw-observatory);
  color: #fafaf8;
  border-color: var(--jw-observatory);
}
</style>
