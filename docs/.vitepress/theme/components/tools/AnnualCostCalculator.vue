<script setup lang="ts">
import { computed, ref } from 'vue'
import { calculateAnnualCost } from '../../utils/calculators'

const price = ref<number>(25)
const cycle = ref<'monthly' | 'quarterly' | 'semiannual' | 'annual' | 'one_time'>('monthly')
const renewalConfirmed = ref(false)

const result = computed(() => calculateAnnualCost(price.value, cycle.value, renewalConfirmed.value))
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 03 · 年度使用成本计算器</h3>
      <p>换算不同支付周期的 12 个月预计总支出，并显式提醒续费同价是否已获官方确认。</p>
    </div>

    <div class="jw-tool-grid">
      <label>
        <span>单次实付金额（CNY）：</span>
        <input v-model.number="price" type="number" min="0" step="1" class="jw-input" />
      </label>
      <label>
        <span>购买周期：</span>
        <select v-model="cycle" class="jw-input">
          <option value="monthly">月付 (×12)</option>
          <option value="quarterly">季付 (×4)</option>
          <option value="semiannual">半年付 (×2)</option>
          <option value="annual">年付 (×1)</option>
          <option value="one_time">一次性流量包</option>
        </select>
      </label>
      <label style="justify-content: flex-end;">
        <span style="display: flex; align-items: center; gap: 6px; padding-top: 22px;">
          <input v-model="renewalConfirmed" type="checkbox" />
          已向服务商核实续费同价
        </span>
      </label>
    </div>

    <div v-if="!result.valid" class="jw-err">{{ result.error }}</div>
    <div v-else class="jw-result-box tabular-nums">
      <div><strong>预计年度总支出：</strong>¥{{ result.annualTotal }}</div>
      <div><strong>折合每月成本：</strong>{{ result.effectiveMonthly !== null ? `¥${result.effectiveMonthly} / 月` : '一次性按量，无固定月均' }}</div>
      <div style="font-size: 13px; color: var(--jw-ink-muted); margin-top: 6px;">{{ result.note }}</div>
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
.jw-result-box { padding: 14px; background: var(--jw-canvas); border-left: 3px solid var(--jw-champagne); border-radius: var(--jw-radius-sm); }
@media (max-width: 720px) { .jw-tool-grid { grid-template-columns: 1fr; } }
</style>
