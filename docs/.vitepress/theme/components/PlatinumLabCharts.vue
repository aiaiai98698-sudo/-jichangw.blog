<script setup lang="ts">
import { computed, ref } from 'vue'
import {
  AVAILABILITY,
  BRANDS,
  EVIDENCE,
  PERFORMANCE,
  getBrandBySlug,
  getCompatibilityByBrand,
  getEvidenceByBrand
} from '../utils/catalog'
import { getEvidenceCoverageRanking } from '../utils/calculators'

const props = withDefaults(
  defineProps<{
    brandSlug?: string
    mode?: 'brand' | 'lab'
  }>(),
  { brandSlug: 'guangsuyun', mode: 'brand' }
)

const brand = computed(() => getBrandBySlug(props.brandSlug))
const perfText = computed(() =>
  PERFORMANCE.find((p) => p.brandSlug === props.brandSlug && p.recordType === 'historical_text_summary')
)
const avail = computed(() => AVAILABILITY.find((a) => a.brandSlug === props.brandSlug))
const compat = computed(() => getCompatibilityByBrand(props.brandSlug))
const brandEvidences = computed(() => getEvidenceByBrand(props.brandSlug))
const coverageAll = computed(() => getEvidenceCoverageRanking().slice(0, 12))

const lightboxSrc = ref<string | null>(null)
const lightboxTitle = ref('')

function openLightbox(src: string, title: string) {
  lightboxSrc.value = src
  lightboxTitle.value = title
}
</script>

<template>
  <section class="jw-lab-panel">
    <div class="jw-lab-head">
      <div>
        <span class="jw-badge jw-badge-gold">PLATINUM NETWORK REVIEW LAB</span>
        <h3 style="margin: 8px 0 4px;">
          {{ mode === 'lab' ? '全站原始证据实验室与网络结构观察台' : `${brand?.name || brandSlug} · 性能、可用性与证据面板` }}
        </h3>
        <p style="margin: 0; font-size: 13px; color: #94a3b8;">
          严格区分「原始截图 (measured)」、「用户历史文字 (user_supplied)」与「品牌声明 (vendor_reported)」，缺失项如实标记待核实。
        </p>
      </div>
      <div v-if="brand" class="jw-lab-brand-pill" :style="{ borderColor: brand.accentColor }">
        <span>Brand Accent</span>
        <strong>{{ brand.name }}</strong>
      </div>
    </div>

    <!-- 1. Brand Snapshot & Architecture Schematic (SVG) -->
    <div class="jw-lab-grid">
      <div class="jw-lab-card">
        <div class="jw-lab-card-title">01 · Infrastructure Service Snapshot（实体快照）</div>
        <dl class="jw-snap-dl tabular-nums">
          <div><dt>资料建档年份</dt><dd>{{ brand?.foundedNote || '待核实' }}</dd></div>
          <div><dt>线路架构资料</dt><dd>{{ brand?.routes.join(' / ') || '待核实' }}</dd></div>
          <div><dt>记录传输协议</dt><dd>{{ brand?.protocols.join(' / ') || '待核实' }}</dd></div>
          <div><dt>第三方订阅政策</dt><dd>{{ compat?.thirdPartySubscriptionPolicy === 'vendor_reported' ? '资料支持导入' : compat?.thirdPartySubscriptionPolicy === 'not_supported' ? '仅专属端，不支持' : '待核实' }}</dd></div>
        </dl>
      </div>

      <div class="jw-lab-card">
        <div class="jw-lab-card-title">02 · Network Path Principle（线路原理示意图，非实机房拓扑）</div>
        <svg viewBox="0 0 540 130" width="100%" height="130" role="img" aria-label="代理传输路径原理示意图">
          <rect x="6" y="34" width="106" height="58" rx="6" fill="#151e2b" stroke="#475569" />
          <text x="59" y="58" text-anchor="middle" fill="#fafaf8" font-size="11.5" font-weight="700">用户终端</text>
          <text x="59" y="76" text-anchor="middle" fill="#94a3b8" font-size="9.5">Clash / sing-box</text>

          <line x1="112" y1="63" x2="164" y2="63" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4 3" />
          <rect x="164" y="34" width="118" height="58" rx="6" fill="#151e2b" stroke="#64748b" />
          <text x="223" y="58" text-anchor="middle" fill="#fafaf8" font-size="11.5" font-weight="700">国内入口节点</text>
          <text x="223" y="76" text-anchor="middle" fill="#94a3b8" font-size="9.5">BGP 多线 / 加密接入</text>

          <line x1="282" y1="63" x2="342" y2="63" stroke="#ac884b" stroke-width="3" />
          <text x="312" y="52" text-anchor="middle" fill="#e5c994" font-size="9">{{ brand?.routes[0] || '传输段' }}</text>

          <rect x="342" y="34" width="118" height="58" rx="6" fill="#151e2b" stroke="#ac884b" />
          <text x="401" y="58" text-anchor="middle" fill="#fafaf8" font-size="11.5" font-weight="700">海外落地节点</text>
          <text x="401" y="76" text-anchor="middle" fill="#94a3b8" font-size="9.5">HK / JP / SG / US</text>

          <line x1="460" y1="63" x2="494" y2="63" stroke="#475569" stroke-width="1.6" />
          <circle cx="512" cy="63" r="18" fill="#1e293b" stroke="#38bdf8" />
          <text x="512" y="67" text-anchor="middle" fill="#e2e8f0" font-size="9.5">目标服务</text>
        </svg>
        <p style="margin: 4px 0 0; font-size: 11px; color: #94a3b8;">
          说明：本图为通用网络传输结构原理示意，因未获取机房拓扑审计，不虚构具体机房编号。
        </p>
      </div>
    </div>

    <!-- 2. Performance Text Record (2026-10-19) -->
    <div v-if="perfText && perfText.regions" class="jw-lab-card" style="margin-top: 16px;">
      <div class="jw-lab-card-title">
        03 · Performance Record（历史文字测速摘要 · {{ perfText.date }} · {{ perfText.condition }} · 状态：user_supplied）
      </div>
      <div class="jw-perf-bars tabular-nums">
        <div v-for="r in perfText.regions" :key="r.region" class="jw-perf-row">
          <span class="jw-perf-region">{{ r.region }}</span>
          <span class="jw-perf-lat">{{ r.rawLatency }}</span>
          <div class="jw-perf-track">
            <div
              class="jw-perf-fill"
              :style="{ width: `${Math.min(100, Math.round(((r.downloadMbps || 0) / 560) * 100))}%` }"
            ></div>
          </div>
          <span class="jw-perf-spd">{{ r.rawDownload }}</span>
        </div>
      </div>
      <p style="margin: 10px 0 0; font-size: 12px; color: #cbd5e1;">
        局限提示：{{ perfText.limitation }}
      </p>
    </div>

    <!-- 3. Availability Matrix -->
    <div v-if="avail" class="jw-lab-card" style="margin-top: 16px;">
      <div class="jw-lab-card-title">
        04 · Service Availability Matrix（AI 与流媒体资料 · 状态：{{ avail.dataStatus }}）
      </div>
      <div class="jw-avail-grid">
        <div v-for="svc in ['ChatGPT', 'Claude', 'Gemini', 'Netflix', 'Disney+', 'YouTube', 'HBO Max', 'TikTok', 'Spotify']" :key="svc" class="jw-avail-cell">
          <span>{{ svc }}</span>
          <span v-if="avail.conditional.includes(svc)" class="jw-status-pill cond">视节点而定</span>
          <span v-else-if="avail.supportedOrClaimed.includes(svc)" class="jw-status-pill claimed">资料宣称支持</span>
          <span v-else class="jw-status-pill pending">未测 / 待核实</span>
        </div>
      </div>
      <p style="margin: 10px 0 0; font-size: 12px; color: #94a3b8;">
        来源说明：{{ avail.source }}。流媒体与 AI 风控动态变化，不构成任何永久解锁保证。
      </p>
    </div>

    <!-- 4. Evidence Coverage (in Lab mode) -->
    <div v-if="mode === 'lab'" class="jw-lab-card" style="margin-top: 16px;">
      <div class="jw-lab-card-title">05 · Evidence Coverage（样本前 12 品牌证据字段覆盖度）</div>
      <div class="jw-perf-bars tabular-nums">
        <div v-for="item in coverageAll" :key="item.brand.slug" class="jw-perf-row">
          <span class="jw-perf-region" style="width: 100px;">{{ item.brand.name }}</span>
          <div class="jw-perf-track">
            <div class="jw-perf-fill" :style="{ width: `${item.percent}%` }"></div>
          </div>
          <span class="jw-perf-spd">{{ item.score }}/{{ item.total }} ({{ item.percent }}%)</span>
        </div>
      </div>
    </div>

    <!-- 5. Read-only Original Screenshots Gallery -->
    <div v-if="brandEvidences.length > 0" class="jw-lab-card" style="margin-top: 16px;">
      <div class="jw-lab-card-title">
        06 · 原始实测截图证据归档（只读原图，共 {{ brandEvidences.length }} 张 · 点击放大查验）
      </div>
      <div class="jw-ev-gallery">
        <figure v-for="ev in brandEvidences" :key="ev.id" class="jw-ev-fig">
          <img
            :src="ev.publicUrl"
            :alt="ev.alt"
            loading="lazy"
            class="jw-ev-img"
            @click="openLightbox(ev.publicUrl, ev.title)"
          />
          <figcaption class="jw-ev-cap">
            <strong>{{ ev.title }}</strong>
            <span>{{ ev.caption }}</span>
            <code>SHA-256: {{ ev.sha256.slice(0, 16) }}... · 状态: {{ ev.dataStatus }} / {{ ev.reviewStatus }}</code>
          </figcaption>
        </figure>
      </div>
    </div>

    <div v-if="lightboxSrc" class="jw-lightbox" @click="lightboxSrc = null">
      <div class="jw-lightbox-inner" @click.stop>
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
          <strong style="color: #fafaf8;">{{ lightboxTitle }}</strong>
          <button type="button" class="jw-btn jw-btn-outline" style="padding: 4px 12px;" @click="lightboxSrc = null">关闭</button>
        </div>
        <img :src="lightboxSrc" :alt="lightboxTitle" style="max-width: 100%; max-height: 80vh; display: block; margin: 0 auto;" />
      </div>
    </div>
  </section>
</template>

<style scoped>
.jw-lab-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
  flex-wrap: wrap;
  margin-bottom: 18px;
}
.jw-lab-brand-pill {
  padding: 6px 12px;
  border-left: 3px solid var(--jw-champagne);
  background: var(--jw-observatory-card);
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  font-size: 12px;
}
.jw-lab-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
.jw-lab-card {
  background: var(--jw-observatory-card);
  border: 1px solid #2b394e;
  border-radius: var(--jw-radius-md);
  padding: 16px;
}
.jw-lab-card-title {
  font-size: 12.5px;
  font-weight: 700;
  color: #e5c994;
  margin-bottom: 12px;
  letter-spacing: 0.03em;
}
.jw-snap-dl {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
  margin: 0;
}
.jw-snap-dl dt {
  font-size: 11px;
  color: #94a3b8;
}
.jw-snap-dl dd {
  margin: 2px 0 0;
  font-size: 13.5px;
  font-weight: 600;
  color: #fafaf8;
}
.jw-perf-bars {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.jw-perf-row {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
}
.jw-perf-region {
  width: 56px;
  font-weight: 600;
  color: #e2e8f0;
  flex-shrink: 0;
}
.jw-perf-lat {
  width: 64px;
  font-family: var(--jw-font-mono);
  color: #e5c994;
  text-align: right;
  flex-shrink: 0;
}
.jw-perf-track {
  flex: 1;
  height: 8px;
  background: #0f172a;
  border-radius: 999px;
  overflow: hidden;
}
.jw-perf-fill {
  height: 100%;
  background: linear-gradient(90deg, #ac884b, #38bdf8);
}
.jw-perf-spd {
  width: 110px;
  font-family: var(--jw-font-mono);
  text-align: right;
  color: #cbd5e1;
  flex-shrink: 0;
}
.jw-avail-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8px;
}
.jw-avail-cell {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 10px;
  background: #151e2b;
  border: 1px solid #2b394e;
  border-radius: 4px;
  font-size: 13px;
}
.jw-status-pill {
  font-size: 11px;
  padding: 2px 7px;
  border-radius: 999px;
}
.jw-status-pill.claimed {
  background: rgba(56, 189, 248, 0.16);
  color: #7dd3fc;
}
.jw-status-pill.cond {
  background: rgba(172, 136, 75, 0.22);
  color: #e5c994;
}
.jw-status-pill.pending {
  background: rgba(148, 163, 184, 0.16);
  color: #94a3b8;
}
.jw-ev-gallery {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
.jw-ev-fig {
  margin: 0;
  background: #151e2b;
  border: 1px solid #2b394e;
  border-radius: var(--jw-radius-md);
  padding: 10px;
}
.jw-ev-img {
  width: 100%;
  height: 220px;
  object-fit: cover;
  object-position: top;
  border-radius: 4px;
  cursor: zoom-in;
}
.jw-ev-cap {
  margin-top: 8px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12px;
  color: #cbd5e1;
}
.jw-ev-cap code {
  color: #94a3b8;
  font-size: 11px;
}
.jw-lightbox {
  position: fixed;
  inset: 0;
  z-index: 120;
  background: rgba(15, 23, 42, 0.86);
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
}
.jw-lightbox-inner {
  max-width: 1100px;
  width: 100%;
  background: #151e2b;
  border: 1px solid var(--jw-champagne);
  border-radius: var(--jw-radius-md);
  padding: 16px;
}
@media (max-width: 820px) {
  .jw-lab-grid,
  .jw-avail-grid,
  .jw-ev-gallery {
    grid-template-columns: 1fr;
  }
}
</style>
