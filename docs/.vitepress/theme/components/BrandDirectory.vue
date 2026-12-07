<script setup lang="ts">
import { computed, ref } from 'vue'
import { BRANDS, formatDataStatusLabel } from '../utils/catalog'
import EvidenceBadge from './EvidenceBadge.vue'

const keyword = ref('')
const scopeFilter = ref<'all' | 'commercial' | 'active_candidate' | 'historical' | 'with_png'>('all')
const routeFilter = ref<string>('all')
const sortMode = ref<'commercial' | 'plans_desc' | 'raw_asc'>('commercial')

const filtered = computed(() => {
  const q = keyword.value.trim().toLowerCase()
  return BRANDS.filter((b) => {
    if (q) {
      const hay = `${b.name} ${b.englishName} ${b.slug} ${b.protocols.join(' ')} ${b.routes.join(' ')} ${b.summary}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    if (scopeFilter.value === 'commercial' && !b.isFeaturedCommercial) return false
    if (scopeFilter.value === 'active_candidate' && b.operatingStatus === 'historical') return false
    if (scopeFilter.value === 'historical' && b.operatingStatus !== 'historical') return false
    if (scopeFilter.value === 'with_png' && !b.hasSpeedtestScreenshot) return false
    if (routeFilter.value !== 'all' && !b.routes.includes(routeFilter.value)) return false
    return true
  }).sort((a, b) => {
    if (sortMode.value === 'plans_desc') return b.planCount - a.planCount || a.rawNumber - b.rawNumber
    if (sortMode.value === 'raw_asc') return a.rawNumber - b.rawNumber
    const ra = a.commercialRank ?? 999
    const rb = b.commercialRank ?? 999
    return ra - rb || a.rawNumber - b.rawNumber
  })
})

function resetFilters() {
  keyword.value = ''
  scopeFilter.value = 'all'
  routeFilter.value = 'all'
  sortMode.value = 'commercial'
}
</script>

<template>
  <section class="jw-dir">
    <div class="jw-dir-controls" data-pagefind-ignore>
      <input
        v-model="keyword"
        type="search"
        class="jw-input"
        placeholder="检索品牌名、协议（VLESS / Trojan）或线路（IEPL / IPLC / BGP）..."
      />

      <select v-model="scopeFilter" class="jw-select" aria-label="按档案类别筛选">
        <option value="all">全部 33 家档案</option>
        <option value="commercial">14 家商业展示序列</option>
        <option value="active_candidate">排除历史档案 (29 家)</option>
        <option value="with_png">含 2026-08-11 原始测速图 (17 家)</option>
        <option value="historical">仅看历史档案 (4 家)</option>
      </select>

      <select v-model="routeFilter" class="jw-select" aria-label="按线路资料筛选">
        <option value="all">全部线路类型</option>
        <option value="IEPL">IEPL 专线</option>
        <option value="IPLC">IPLC 专线</option>
        <option value="BGP">BGP 中转</option>
        <option value="直连">直连线路</option>
      </select>

      <select v-model="sortMode" class="jw-select" aria-label="排序方式">
        <option value="commercial">按站点目录顺序（商业14强优先）</option>
        <option value="plans_desc">按已提取套餐条数降序</option>
        <option value="raw_asc">按原始档案编号 (01–33)</option>
      </select>
    </div>

    <div class="jw-dir-stats">
      <span>当前匹配：<strong>{{ filtered.length }}</strong> / {{ BRANDS.length }} 家品牌档案</span>
      <span style="color: var(--jw-ink-muted); font-size: 12.5px;">提示：商业展示顺序不代表客观速度或稳定性排名。</span>
    </div>

    <div v-if="filtered.length === 0" class="jw-dir-empty">
      <p>没有符合当前筛选条件的品牌档案。</p>
      <button type="button" class="jw-btn jw-btn-outline" @click="resetFilters">重置全部筛选条件</button>
    </div>

    <div v-else class="jw-dir-grid">
      <article v-for="b in filtered" :key="b.slug" class="jw-card jw-brand-card">
        <div class="jw-bc-top">
          <span class="jw-bc-num tabular-nums">#{{ String(b.rawNumber).padStart(2, '0') }}</span>
          <span v-if="b.commercialRank" class="jw-badge jw-badge-gold">
            商业展示第 {{ b.commercialRank }} 位
          </span>
          <EvidenceBadge :status="b.operatingStatus === 'historical' ? 'historical' : b.dataStatus" />
        </div>

        <h3 class="jw-bc-title">
          <a :href="`/brands/${b.slug}/`">{{ b.name }}</a>
          <span class="jw-bc-en">{{ b.englishName }}</span>
        </h3>

        <p class="jw-bc-summary">{{ b.summary || '该品牌完整介绍正在随实测资料补充中，详情页可核对原始参数与缺失项。' }}</p>

        <dl class="jw-bc-meta tabular-nums">
          <div>
            <dt>已提取套餐</dt>
            <dd>{{ b.planCount > 0 ? `${b.planCount} 档` : '待核实' }}</dd>
          </div>
          <div>
            <dt>线路/协议</dt>
            <dd>{{ [...b.routes.slice(0, 2), ...b.protocols.slice(0, 2)].join(' · ') || '待核实' }}</dd>
          </div>
          <div>
            <dt>实测截图</dt>
            <dd>{{ b.hasSpeedtestScreenshot ? '含 2026-08-11 图' : '未提供截图' }}</dd>
          </div>
          <div>
            <dt>档案状态</dt>
            <dd>{{ formatDataStatusLabel(b.operatingStatus) }}</dd>
          </div>
        </dl>

        <div class="jw-bc-actions">
          <a :href="`/reviews/${b.slug}/`" class="jw-btn jw-btn-primary" style="padding: 6px 12px; font-size: 13px;">深度评测</a>
          <a :href="`/brands/${b.slug}/`" class="jw-btn jw-btn-outline" style="padding: 6px 12px; font-size: 13px;">结构化档案</a>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.jw-dir-controls {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1.2fr;
  gap: 10px;
  margin: 18px 0 12px;
}
.jw-input,
.jw-select {
  padding: 9px 12px;
  border: 1px solid var(--jw-border);
  border-radius: var(--jw-radius-sm);
  background: var(--jw-surface);
  color: var(--jw-ink);
  font-size: 13.5px;
}
.jw-dir-stats {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
  font-size: 13.5px;
}
.jw-dir-empty {
  padding: 28px;
  text-align: center;
  border: 1px dashed var(--jw-border);
  border-radius: var(--jw-radius-md);
}
.jw-dir-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}
.jw-brand-card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.jw-bc-top {
  display: flex;
  gap: 6px;
  align-items: center;
  flex-wrap: wrap;
  margin-bottom: 8px;
}
.jw-bc-num {
  font-family: var(--jw-font-mono);
  font-weight: 700;
  color: var(--jw-champagne);
  font-size: 13px;
}
.jw-bc-title {
  margin: 0 0 8px;
  font-size: 18px;
}
.jw-bc-title a {
  text-decoration: none;
  color: var(--jw-ink);
}
.jw-bc-title a:hover {
  color: var(--jw-champagne);
}
.jw-bc-en {
  font-size: 13px;
  font-weight: 500;
  color: var(--jw-ink-muted);
  margin-left: 6px;
}
.jw-bc-summary {
  margin: 0 0 12px;
  font-size: 13.5px;
  line-height: 1.65;
  color: var(--jw-ink-muted);
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.jw-bc-meta {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px;
  margin: 0 0 14px;
  padding: 10px;
  background: var(--jw-canvas);
  border-radius: var(--jw-radius-sm);
  font-size: 12.5px;
}
.jw-bc-meta dt {
  color: var(--jw-ink-muted);
  font-size: 11.5px;
}
.jw-bc-meta dd {
  margin: 2px 0 0;
  font-weight: 600;
  color: var(--jw-ink);
}
.jw-bc-actions {
  display: flex;
  gap: 8px;
}
@media (max-width: 900px) {
  .jw-dir-controls {
    grid-template-columns: 1fr 1fr;
  }
  .jw-dir-grid {
    grid-template-columns: 1fr;
  }
}
@media (max-width: 540px) {
  .jw-dir-controls {
    grid-template-columns: 1fr;
  }
}
</style>
