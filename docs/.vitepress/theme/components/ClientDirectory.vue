<script setup lang="ts">
import { computed, ref } from 'vue'
import { CLIENTS } from '../utils/catalog'

const platform = ref<string>('all')
const query = ref('')

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase()
  return CLIENTS.filter((c) => {
    if (platform.value !== 'all' && !c.platforms.some((p) => p.includes(platform.value))) return false
    if (q) {
      const text = `${c.name} ${c.aliases.join(' ')} ${c.kernel} ${c.protocols.join(' ')} ${c.positioning}`.toLowerCase()
      if (!text.includes(q)) return false
    }
    return true
  })
})
</script>

<template>
  <div>
    <div style="display: flex; gap: 10px; flex-wrap: wrap; margin: 14px 0;">
      <input v-model="query" type="search" placeholder="搜索客户端名、内核 (Mihomo / sing-box / Xray)..." class="jw-input" style="flex: 1; min-width: 220px;" />
      <select v-model="platform" class="jw-input">
        <option value="all">全平台 (24 款)</option>
        <option value="Windows">Windows</option>
        <option value="macOS">macOS</option>
        <option value="Android">Android</option>
        <option value="iOS">iOS / iPadOS</option>
        <option value="Linux">Linux</option>
        <option value="OpenWrt">OpenWrt 软路由</option>
      </select>
    </div>

    <div class="jw-client-grid">
      <article v-for="c in filtered" :key="c.slug" class="jw-card">
        <div style="display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap;">
          <strong style="font-size: 16.5px;"><a :href="`/clients/${c.slug}/`">{{ c.name }}</a></strong>
          <span
            class="jw-badge"
            :class="c.maintenanceStatus === 'active_from_source' ? 'jw-badge-ok' : 'jw-badge-warn'"
          >
            {{ c.maintenanceStatus === 'active_from_source' ? '来源活跃' : '维护/协议注意' }}
          </span>
        </div>
        <p style="font-size: 13px; color: var(--jw-ink-muted); margin: 6px 0;">
          支持平台：{{ c.platforms.join(' · ') }}
        </p>
        <p style="font-size: 13.5px; margin: 6px 0;">{{ c.positioning }}</p>
        <div style="font-size: 12px; color: var(--jw-ink-muted);">
          内核：<code>{{ c.kernel }}</code> · 来源：{{ c.officialSourceType }}
        </div>
      </article>
    </div>
  </div>
</template>

<style scoped>
.jw-input { padding: 8px 12px; border: 1px solid var(--jw-border); border-radius: var(--jw-radius-sm); background: var(--jw-surface); }
.jw-client-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin-top: 12px; }
@media (max-width: 720px) { .jw-client-grid { grid-template-columns: 1fr; } }
</style>
