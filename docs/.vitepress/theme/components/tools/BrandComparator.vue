<script setup lang="ts">
import { computed, ref } from 'vue'
import {
  BRANDS,
  getBrandBySlug,
  getCompatibilityByBrand,
  getPlansByBrand,
  formatDataStatusLabel
} from '../../utils/catalog'

const selectedSlugs = ref<string[]>(['guangsuyun', 'twilight', 'flycat'])

const activeBrands = computed(() =>
  selectedSlugs.value.map((s) => getBrandBySlug(s)).filter((b): b is NonNullable<typeof b> => Boolean(b))
)

function toggleBrand(slug: string) {
  if (selectedSlugs.value.includes(slug)) {
    if (selectedSlugs.value.length > 1) {
      selectedSlugs.value = selectedSlugs.value.filter((s) => s !== slug)
    }
  } else if (selectedSlugs.value.length < 4) {
    selectedSlugs.value = [...selectedSlugs.value, slug]
  }
}

function getMinMonthly(slug: string) {
  const list = getPlansByBrand(slug, true)
    .filter((p) => p.billingCycle === 'monthly' && p.actualPriceCNY !== null)
    .sort((a, b) => (a.actualPriceCNY ?? 9999) - (b.actualPriceCNY ?? 9999))
  return list[0] ? `${list[0].priceRaw} / ${list[0].trafficRaw}` : '待核实'
}

function getMinAnnual(slug: string) {
  const list = getPlansByBrand(slug, true)
    .filter((p) => p.billingCycle === 'annual' && p.actualPriceCNY !== null)
    .sort((a, b) => (a.actualPriceCNY ?? 9999) - (b.actualPriceCNY ?? 9999))
  return list[0] ? `${list[0].priceRaw} (折合 ¥${list[0].monthlyEquivalentCNY}/月, ${list[0].trafficRaw})` : '待核实'
}
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 06 · 多品牌横向对比矩阵（最多同时对比 4 家）</h3>
      <p>点击品牌标签勾选或取消对比对象，实时并排查看月付门槛、年付口径、线路协议、第三方兼容与风险缺失项。</p>
    </div>

    <div class="jw-chip-pool" data-pagefind-ignore>
      <button
        v-for="b in BRANDS"
        :key="b.slug"
        type="button"
        class="jw-chip"
        :class="{ active: selectedSlugs.includes(b.slug) }"
        @click="toggleBrand(b.slug)"
      >
        {{ b.name }}
      </button>
    </div>

    <table class="tabular-nums">
      <thead>
        <tr>
          <th>对比维度</th>
          <th v-for="b in activeBrands" :key="b.slug">
            <a :href="`/reviews/${b.slug}/`">{{ b.name }}</a>
          </th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>档案状态</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ formatDataStatusLabel(b.operatingStatus) }}</td>
        </tr>
        <tr>
          <td><strong>建档运营年份</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ b.foundedNote }}</td>
        </tr>
        <tr>
          <td><strong>最低月付档</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ getMinMonthly(b.slug) }}</td>
        </tr>
        <tr>
          <td><strong>最低年付档</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ getMinAnnual(b.slug) }}</td>
        </tr>
        <tr>
          <td><strong>线路架构资料</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ b.routes.join(' / ') || '待核实' }}</td>
        </tr>
        <tr>
          <td><strong>传输协议</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ b.protocols.join(' / ') || '待核实' }}</td>
        </tr>
        <tr>
          <td><strong>第三方订阅政策</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ getCompatibilityByBrand(b.slug)?.note }}</td>
        </tr>
        <tr>
          <td><strong>原始测速图</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ b.hasSpeedtestScreenshot ? '含 2026-08-11 截图' : '未提供' }}</td>
        </tr>
        <tr>
          <td><strong>缺失/待核实字段</strong></td>
          <td v-for="b in activeBrands" :key="b.slug">{{ b.missingFields.slice(0, 3).join('；') }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<style scoped>
.jw-tool-card { background: var(--jw-surface); border: 1px solid var(--jw-border); border-radius: var(--jw-radius-lg); padding: 20px; margin: 18px 0; }
.jw-tool-head h3 { margin: 0 0 6px; }
.jw-tool-head p { margin: 0 0 14px; font-size: 13.5px; color: var(--jw-ink-muted); }
.jw-chip-pool { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 14px; max-height: 140px; overflow-y: auto; padding: 6px; background: var(--jw-canvas); border-radius: var(--jw-radius-sm); }
.jw-chip { padding: 4px 10px; border-radius: 999px; border: 1px solid var(--jw-border); background: var(--jw-surface); font-size: 12px; cursor: pointer; color: var(--jw-ink); }
.jw-chip.active { background: var(--jw-observatory); color: #fafaf8; border-color: var(--jw-champagne); }
</style>
