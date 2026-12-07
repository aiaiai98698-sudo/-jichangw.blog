<script setup lang="ts">
import { computed, ref } from 'vue'
import { estimateMonthlyTraffic } from '../../utils/calculators'

const dailyWebHours = ref(3)
const dailyVideoHours = ref(1)
const videoQuality = ref<'1080p' | '4k'>('1080p')
const dailyAiRequests = ref(40)
const syncGBPerMonth = ref(10)
const multiplier = ref(1)

const est = computed(() =>
  estimateMonthlyTraffic({
    dailyWebHours: dailyWebHours.value,
    dailyVideoHours: dailyVideoHours.value,
    videoQuality: videoQuality.value,
    dailyAiRequests: dailyAiRequests.value,
    syncGBPerMonth: syncGBPerMonth.value,
    multiplier: multiplier.value
  })
)
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 05 · 月度流量需求估算器</h3>
      <p>结合日常网页、流媒体画质、AI 请求频率与节点倍率估算每月所需套餐档位（含透明假设说明）。</p>
    </div>

    <div class="jw-tool-grid">
      <label>
        <span>日均网页/办公时长（小时）：</span>
        <input v-model.number="dailyWebHours" type="number" min="0" max="24" step="0.5" class="jw-input" />
      </label>
      <label>
        <span>日均海外视频时长（小时）：</span>
        <input v-model.number="dailyVideoHours" type="number" min="0" max="24" step="0.5" class="jw-input" />
      </label>
      <label>
        <span>视频主流画质：</span>
        <select v-model="videoQuality" class="jw-input">
          <option value="1080p">1080p 高清 (~2.2GB/h)</option>
          <option value="4k">4K 超清 (~6.5GB/h)</option>
        </select>
      </label>
      <label>
        <span>日均 AI 工具对话次数：</span>
        <input v-model.number="dailyAiRequests" type="number" min="0" step="10" class="jw-input" />
      </label>
      <label>
        <span>每月云端/代码同步下载（GB）：</span>
        <input v-model.number="syncGBPerMonth" type="number" min="0" step="5" class="jw-input" />
      </label>
      <label>
        <span>常用节点计费倍率：</span>
        <input v-model.number="multiplier" type="number" min="0.1" step="0.5" class="jw-input" />
      </label>
    </div>

    <div class="jw-result-box tabular-nums">
      <div><strong>估算原始消耗：</strong>{{ est.rawBaseGB }} GB / 月</div>
      <div><strong>按 {{ multiplier > 0 ? multiplier : 1 }}x 倍率折算：</strong>{{ est.billedGB }} GB / 月</div>
      <div><strong>建议挑选月流量区间：</strong>{{ est.recommendedMinGB }} GB – {{ est.recommendedMaxGB }} GB / 月</div>
      <ul style="margin: 8px 0 0; padding-left: 18px; font-size: 12.5px; color: var(--jw-ink-muted);">
        <li v-for="a in est.assumptions" :key="a">{{ a }}</li>
      </ul>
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
.jw-result-box { padding: 14px; background: var(--jw-canvas); border-left: 3px solid var(--jw-champagne); border-radius: var(--jw-radius-sm); }
@media (max-width: 720px) { .jw-tool-grid { grid-template-columns: 1fr; } }
</style>
