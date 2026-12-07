<script setup lang="ts">
import { computed, ref } from 'vue'
import { EVIDENCE } from '../utils/catalog'

const props = withDefaults(
  defineProps<{
    type?: 'speedtest_screenshot' | 'gsy_unlock_and_speed' | 'all'
  }>(),
  { type: 'speedtest_screenshot' }
)

const items = computed(() => {
  if (props.type === 'all') return EVIDENCE
  return EVIDENCE.filter((e) => e.type === props.type)
})

const lightbox = ref<{ src: string; title: string; cap: string } | null>(null)
</script>

<template>
  <div>
    <div class="jw-sg-grid">
      <figure v-for="item in items" :key="item.id" class="jw-sg-card">
        <img
          :src="item.publicUrl"
          :alt="item.alt"
          width="480"
          height="220"
          loading="lazy"
          class="jw-sg-img"
          @click="lightbox = { src: item.publicUrl, title: item.title, cap: item.caption }"
        />
        <figcaption class="jw-sg-cap">
          <div style="display: flex; justify-content: space-between; gap: 6px; align-items: center;">
            <strong>{{ item.brandName }}</strong>
            <span class="jw-badge jw-badge-warn" style="font-size: 11px;">{{ item.reviewStatus }}</span>
          </div>
          <div style="font-size: 12px; color: var(--jw-ink-muted); margin-top: 4px;">
            测试时间：{{ item.testedAt }} · 协议：{{ (item as any).protocolDisplayed || (item as any).condition }}
          </div>
          <p style="font-size: 12px; line-height: 1.5; margin: 6px 0 4px;">{{ item.caption }}</p>
          <div style="font-size: 11px; color: var(--jw-ink-muted); font-family: var(--jw-font-mono);">
            SHA-256: {{ item.sha256.slice(0, 14) }}...
          </div>
        </figcaption>
      </figure>
    </div>

    <div v-if="lightbox" class="jw-lb" @click="lightbox = null">
      <div class="jw-lb-box" @click.stop>
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
          <strong style="color: #fafaf8;">{{ lightbox.title }}</strong>
          <button type="button" class="jw-btn jw-btn-outline" style="padding: 4px 10px;" @click="lightbox = null">关闭</button>
        </div>
        <img :src="lightbox.src" :alt="lightbox.title" style="max-width: 100%; max-height: 76vh; display: block; margin: 0 auto;" />
        <p style="color: #cbd5e1; font-size: 12.5px; margin: 8px 0 0;">{{ lightbox.cap }}</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.jw-sg-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
  margin: 16px 0;
}
.jw-sg-card {
  margin: 0;
  background: var(--jw-surface);
  border: 1px solid var(--jw-border);
  border-radius: var(--jw-radius-md);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}
.jw-sg-img {
  width: 100%;
  height: 220px;
  object-fit: cover;
  object-position: top;
  cursor: zoom-in;
  border-bottom: 1px solid var(--jw-border);
}
.jw-sg-cap {
  padding: 12px;
}
.jw-lb {
  position: fixed;
  inset: 0;
  z-index: 120;
  background: rgba(15, 23, 42, 0.88);
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
}
.jw-lb-box {
  max-width: 1080px;
  width: 100%;
  background: #151e2b;
  border: 1px solid var(--jw-champagne);
  border-radius: var(--jw-radius-md);
  padding: 16px;
}
@media (max-width: 960px) {
  .jw-sg-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 600px) {
  .jw-sg-grid { grid-template-columns: 1fr; }
}
</style>
