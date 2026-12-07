<script setup lang="ts">
import { computed, ref } from 'vue'
import { calculateUnitCostPerGB } from '../../utils/calculators'

const actualPrice = ref<number>(99)
const trafficGB = ref<number>(69)
const months = ref<number>(12)
const mode = ref<'monthly_reset' | 'one_time_total'>('monthly_reset')

const result = computed(() => calculateUnitCostPerGB(actualPrice.value, trafficGB.value, months.value, mode.value))
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 04 · 每 GB 单位成本计算器</h3>
      <p>默认示例为光速云轻量版（¥99/年、每月 69GB）。严格隔离“月重置流量”与“一次性总量”，避免算错单价。</p>
    </div>

    <div class="jw-tool-grid">
      <label>
        <span>计费模式：</span>
        <select v-model="mode" class="jw-input">
          <option value="monthly_reset">周期月重置流量（如月付/年付）</option>
          <option value="one_time_total">一次性总流量包（如147元/247GB）</option>
        </select>
      </label>
      <label>
        <span>实付总金额（CNY）：</span>
        <input v-model.number="actualPrice" type="number" min="0" step="1" class="jw-input" />
      </label>
      <label>
        <span>{{ mode === 'monthly_reset' ? '每月流量（GB）：' : '总流量额度（GB）：' }}</span>
        <input v-model.number="trafficGB" type="number" min="0" step="1" class="jw-input" />
      </label>
      <label v-if="mode === 'monthly_reset'">
        <span>周期月数（月付填1，年付填12）：</span>
        <input v-model.number="months" type="number" min="1" step="1" class="jw-input" />
      </label>
    </div>

    <div v-if="!result.valid" class="jw-err">{{ result.error }}</div>
    <div v-else class="jw-result-box tabular-nums">
      <div><strong>每 GB 单位成本：</strong>¥{{ result.costPerGB?.toFixed(4) }} / GB</div>
      <div style="font-size: 13px; color: var(--jw-ink-muted); margin-top: 4px;">公式：{{ result.formulaText }}</div>
    </div>
  </div>
</template>

<style scoped>
.jw-tool-card { background: var(--jw-surface); border: 1px solid var(--jw-border); border-radius: var(--jw-radius-lg); padding: 20px; margin: 18px 0; }
.jw-tool-head h3 { margin: 0 0 6px; }
.jw-tool-head p { margin: 0 0 14px; font-size: 13.5px; color: var(--jw-ink-muted); }
.jw-tool-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-bottom: 12px; }
.jw-tool-grid label { display: flex; flex-direction: column; gap: 6px; font-size: 13px; }
.jw-input { padding: 8px 10px; border: 1px solid var(--jw-border); border-radius: var(--jw-radius-sm); background: var(--jw-canvas); }
.jw-err { color: var(--jw-risk); font-size: 13.5px; font-weight: 600; }
.jw-result-box { padding: 14px; background: var(--jw-canvas); border-left: 3px solid var(--jw-champagne); border-radius: var(--jw-radius-sm); }
@media (max-width: 720px) { .jw-tool-grid { grid-template-columns: 1fr; } }
</style>
