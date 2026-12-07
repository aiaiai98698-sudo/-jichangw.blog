<script setup lang="ts">
import { computed, ref } from 'vue'
import { EVIDENCE, BRANDS } from '../../utils/catalog'
import { getEvidenceCoverageRanking } from '../../utils/calculators'

const filterType = ref<'all' | 'has_png' | 'missing_plans'>('all')
const coverage = computed(() => getEvidenceCoverageRanking())

const filtered = computed(() => {
  return coverage.value.filter((c) => {
    if (filterType.value === 'has_png') return c.brand.hasSpeedtestScreenshot
    if (filterType.value === 'missing_plans') return c.brand.planCount === 0
    return true
  })
})
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 08 · 评测证据与数据缺失查询器</h3>
      <p>逐品牌核查套餐数据、2026-08-11 原始测速 PNG（{{ EVIDENCE.length }} 张含光速云 5 张三网图）、文字记录及缺失项。</p>
    </div>

    <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px;">
      <button type="button" class="jw-pill" :class="{ active: filterType === 'all' }" @click="filterType = 'all'">
        全部品牌 ({{ BRANDS.length }})
      </button>
      <button type="button" class="jw-pill" :class="{ active: filterType === 'has_png' }" @click="filterType = 'has_png'">
        含原始测速截图 ({{ BRANDS.filter(b => b.hasSpeedtestScreenshot).length }})
      </button>
      <button type="button" class="jw-pill" :class="{ active: filterType === 'missing_plans' }" @click="filterType = 'missing_plans'">
        缺完整套餐表 ({{ BRANDS.filter(b => b.planCount === 0).length }})
      </button>
    </div>

    <table class="tabular-nums">
      <thead>
        <tr>
          <th>品牌</th>
          <th>证据字段覆盖</th>
          <th>原始测速截图</th>
          <th>历史文字测速</th>
          <th>关键待核实/缺失项</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="row in filtered" :key="row.brand.slug">
          <td><a :href="`/brands/${row.brand.slug}/`">{{ row.brand.name }}</a></td>
          <td>{{ row.score }}/{{ row.total }} ({{ row.percent }}%)</td>
          <td>{{ row.brand.hasSpeedtestScreenshot ? '有 (2026-08-11)' : '无' }}</td>
          <td>{{ row.brand.hasSpeedtestText ? '有 (user_supplied)' : '无' }}</td>
          <td style="font-size: 12.5px;">{{ row.brand.missingFields.join('；') }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<style scoped>
.jw-tool-card { background: var(--jw-surface); border: 1px solid var(--jw-border); border-radius: var(--jw-radius-lg); padding: 20px; margin: 18px 0; }
.jw-tool-head h3 { margin: 0 0 6px; }
.jw-tool-head p { margin: 0 0 14px; font-size: 13.5px; color: var(--jw-ink-muted); }
.jw-pill { padding: 5px 12px; border-radius: 999px; border: 1px solid var(--jw-border); background: var(--jw-surface); font-size: 12.5px; cursor: pointer; }
.jw-pill.active { background: var(--jw-observatory); color: #fafaf8; border-color: var(--jw-observatory); }
</style>
