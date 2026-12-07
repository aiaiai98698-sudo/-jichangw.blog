<script setup lang="ts">
import { computed, ref } from 'vue'
import { filterPlansByBudget } from '../../utils/calculators'

const budget = ref<number>(30)
const minTraffic = ref<number>(100)
const cycleFilter = ref<string>('monthly')

const invalidBudget = computed(() => !Number.isFinite(budget.value) || budget.value <= 0)
const invalidTraffic = computed(() => !Number.isFinite(minTraffic.value) || minTraffic.value < 0)

const matches = computed(() => {
  if (invalidBudget.value || invalidTraffic.value) return []
  return filterPlansByBudget(budget.value, minTraffic.value, cycleFilter.value, false)
})
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 02 · 同预算品牌对比筛选器</h3>
      <p>例如查询“每月 20–30 元、至少 100GB 流量”的客观匹配方案，自动排除 historical 历史档案。</p>
    </div>

    <div class="jw-tool-grid">
      <label>
        <span>预算上限（CNY / 月或单次）：</span>
        <input v-model.number="budget" type="number" min="1" step="1" class="jw-input" />
      </label>
      <label>
        <span>最低流量要求（GB）：</span>
        <input v-model.number="minTraffic" type="number" min="0" step="10" class="jw-input" />
      </label>
      <label>
        <span>付费周期：</span>
        <select v-model="cycleFilter" class="jw-input">
          <option value="monthly">月付套餐</option>
          <option value="annual">年付折合月价</option>
          <option value="one_time">一次性包总价</option>
          <option value="all">全部周期</option>
        </select>
      </label>
    </div>

    <p v-if="invalidBudget || invalidTraffic" class="jw-err">
      请输入大于 0 的有效预算金额，以及不小于 0 的流量要求。
    </p>
    <p v-else-if="matches.length === 0" class="jw-warn-msg">
      未找到满足“预算 ≤ ¥{{ budget }} 且流量 ≥ {{ minTraffic }}GB”的在售记录套餐。可尝试放宽预算或调低流量要求。
    </p>
    <div v-else>
      <p style="font-size: 13.5px;">共客观匹配 <strong>{{ matches.length }}</strong> 个套餐（按折合月价/实付金额升序）：</p>
      <table class="tabular-nums">
        <thead>
          <tr>
            <th>品牌</th>
            <th>套餐名称</th>
            <th>实付金额</th>
            <th>折合月价</th>
            <th>流量口径</th>
            <th>客观匹配理由</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="m in matches" :key="m.id">
            <td><a :href="`/reviews/${m.brandSlug}/`">{{ m.brandName }}</a></td>
            <td>{{ m.planName }}</td>
            <td>{{ m.priceRaw }}</td>
            <td>{{ m.monthlyEquivalentCNY !== null ? `¥${m.monthlyEquivalentCNY}/月` : '一次性总付' }}</td>
            <td>{{ m.trafficRaw }}（{{ m.trafficPeriodRaw }}）</td>
            <td>满足 ≤ ¥{{ budget }} 与 ≥ {{ minTraffic }}GB 条件</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.jw-tool-card { background: var(--jw-surface); border: 1px solid var(--jw-border); border-radius: var(--jw-radius-lg); padding: 20px; margin: 18px 0; }
.jw-tool-head h3 { margin: 0 0 6px; }
.jw-tool-head p { margin: 0 0 14px; font-size: 13.5px; color: var(--jw-ink-muted); }
.jw-tool-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin-bottom: 12px; }
.jw-tool-grid label { display: flex; flex-direction: column; gap: 6px; font-size: 13px; }
.jw-input { padding: 8px 10px; border: 1px solid var(--jw-border); border-radius: var(--jw-radius-sm); background: var(--jw-canvas); }
.jw-err { color: var(--jw-risk); font-size: 13.5px; font-weight: 600; }
.jw-warn-msg { padding: 12px; background: var(--jw-warn-bg); color: var(--jw-warn); border-radius: var(--jw-radius-sm); font-size: 13.5px; }
@media (max-width: 720px) { .jw-tool-grid { grid-template-columns: 1fr; } }
</style>
