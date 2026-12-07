<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { BRANDS, CLIENTS } from '../utils/catalog'

const props = defineProps<{ open: boolean }>()
const emit = defineEmits<{ (e: 'close'): void }>()

const query = ref('')
const activeCategory = ref<'all' | 'reviews' | 'brands' | 'clients' | 'academy' | 'pricing'>('all')
const results = ref<Array<{ url: string; title: string; excerpt: string; category: string }>>([])
const loading = ref(false)
const pagefindFailed = ref(false)
let pfInstance: any = null

const inputRef = ref<HTMLInputElement | null>(null)

async function ensurePagefind() {
  if (pfInstance || pagefindFailed.value) return
  try {
    const pfUrl = '/pagefind/pagefind.js'
    pfInstance = await import(/* @vite-ignore */ pfUrl)
    await pfInstance.init()
  } catch {
    pagefindFailed.value = true
  }
}

function fallbackSearch(q: string) {
  const term = q.trim().toLowerCase()
  if (!term) return []
  const hits: Array<{ url: string; title: string; excerpt: string; category: string }> = []
  for (const b of BRANDS) {
    const text = `${b.name} ${b.englishName} ${b.summary} ${b.protocols.join(' ')} ${b.routes.join(' ')}`.toLowerCase()
    if (text.includes(term)) {
      hits.push({
        url: `/reviews/${b.slug}/`,
        title: `${b.name} 深度评测与消费分析`,
        excerpt: b.summary || `${b.name} 品牌研究档案与套餐口径说明`,
        category: 'reviews'
      })
      hits.push({
        url: `/brands/${b.slug}/`,
        title: `${b.name} 品牌档案`,
        excerpt: `商业序号：${b.commercialRank ?? '补充库'} · 协议：${b.protocols.join('/') || '待核实'}`,
        category: 'brands'
      })
    }
  }
  for (const c of CLIENTS) {
    const text = `${c.name} ${c.aliases.join(' ')} ${c.kernel} ${c.platforms.join(' ')} ${c.positioning}`.toLowerCase()
    if (text.includes(term)) {
      hits.push({
        url: `/clients/${c.slug}/`,
        title: `${c.name} 客户端百科`,
        excerpt: `${c.platforms.join(' / ')} · ${c.kernel}`,
        category: 'clients'
      })
    }
  }
  return hits.slice(0, 16)
}

function classifyUrl(url: string): string {
  if (url.includes('/reviews/')) return 'reviews'
  if (url.includes('/brands/')) return 'brands'
  if (url.includes('/clients/')) return 'clients'
  if (url.includes('/academy/')) return 'academy'
  if (url.includes('/pricing/')) return 'pricing'
  return 'other'
}

async function runSearch() {
  const q = query.value.trim()
  if (!q) {
    results.value = []
    return
  }
  loading.value = true
  await ensurePagefind()
  if (pfInstance) {
    try {
      const search = await pfInstance.search(q)
      const items = await Promise.all(search.results.slice(0, 20).map((r: any) => r.data()))
      results.value = items.map((d: any) => ({
        url: d.url,
        title: d.meta?.title || d.url,
        excerpt: d.excerpt || '',
        category: classifyUrl(d.url)
      }))
      loading.value = false
      return
    } catch {
      // fall back to local entity index
    }
  }
  results.value = fallbackSearch(q)
  loading.value = false
}

const filteredResults = computed(() => {
  if (activeCategory.value === 'all') return results.value
  return results.value.filter((r) => r.category === activeCategory.value)
})

watch(
  () => props.open,
  (val) => {
    if (val) {
      setTimeout(() => inputRef.value?.focus(), 40)
    }
  }
)

watch(query, () => {
  runSearch()
})

const quickQueries = ['光速云', '年付机场', 'Clash Verge Rev', 'IEPL', '节点超时', '流量倍率']
</script>

<template>
  <div v-if="open" class="jw-search-backdrop" role="dialog" aria-modal="true" aria-label="全站搜索" @click.self="emit('close')">
    <div class="jw-search-modal">
      <div class="jw-search-head">
        <input
          ref="inputRef"
          v-model="query"
          type="search"
          class="jw-search-input"
          placeholder="输入关键词搜索：光速云、机场推荐、年付机场、Clash Verge Rev、IEPL..."
        />
        <button type="button" class="jw-btn jw-btn-outline" style="padding: 6px 12px;" @click="emit('close')">ESC</button>
      </div>

      <div class="jw-search-tabs">
        <button
          v-for="tab in [
            { id: 'all', label: '全部结果' },
            { id: 'reviews', label: '品牌评测' },
            { id: 'brands', label: '品牌档案' },
            { id: 'pricing', label: '套餐价格' },
            { id: 'clients', label: '客户端' },
            { id: 'academy', label: '网络学院' }
          ]"
          :key="tab.id"
          type="button"
          class="jw-tab-btn"
          :class="{ active: activeCategory === tab.id }"
          @click="activeCategory = tab.id as any"
        >
          {{ tab.label }}
        </button>
      </div>

      <div class="jw-search-body">
        <div v-if="!query.trim()" class="jw-search-empty">
          <p style="margin: 0 0 10px; font-weight: 600;">推荐测试检索词：</p>
          <div style="display: flex; flex-wrap: wrap; gap: 8px;">
            <button
              v-for="q in quickQueries"
              :key="q"
              type="button"
              class="jw-badge jw-badge-gold"
              style="cursor: pointer;"
              @click="query = q"
            >
              {{ q }}
            </button>
          </div>
          <p style="margin-top: 12px; font-size: 12.5px; color: var(--jw-ink-muted);">
            注：生产构建（<code>npm run build</code>）及预览模式加载 Pagefind 中文分词全站索引；开发模式自动切换轻量实体回退检索。
          </p>
        </div>

        <div v-else-if="loading" class="jw-search-empty">正在检索 Pagefind 索引...</div>

        <div v-else-if="filteredResults.length === 0" class="jw-search-empty">
          未找到与“<strong>{{ query }}</strong>”匹配的结果。建议尝试缩短关键词，或前往<a href="/brands/">品牌全库</a> / <a href="/sitemap/">站点地图</a>查找。
        </div>

        <ul v-else class="jw-search-list">
          <li v-for="item in filteredResults" :key="item.url" class="jw-search-hit">
            <a :href="item.url" @click="emit('close')">
              <div class="jw-search-hit-title">{{ item.title }}</div>
              <div class="jw-search-hit-excerpt" v-html="item.excerpt"></div>
              <div class="jw-search-hit-url">{{ item.url }}</div>
            </a>
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<style scoped>
.jw-search-backdrop {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgba(21, 30, 43, 0.62);
  display: flex;
  justify-content: center;
  align-items: flex-start;
  padding: 64px 16px 24px;
}
.jw-search-modal {
  width: min(760px, 100%);
  background: var(--jw-surface);
  border: 1px solid var(--jw-border);
  border-top: 3px solid var(--jw-champagne);
  border-radius: var(--jw-radius-lg);
  box-shadow: 0 24px 60px rgba(15, 23, 42, 0.28);
  overflow: hidden;
  max-height: 82vh;
  display: flex;
  flex-direction: column;
}
.jw-search-head {
  display: flex;
  gap: 10px;
  padding: 14px 16px;
  border-bottom: 1px solid var(--jw-border);
}
.jw-search-input {
  flex: 1;
  font-size: 15px;
  padding: 9px 12px;
  border: 1px solid var(--jw-border);
  border-radius: var(--jw-radius-sm);
  outline: none;
  color: var(--jw-ink);
  background: var(--jw-canvas);
}
.jw-search-input:focus {
  border-color: var(--jw-champagne);
}
.jw-search-tabs {
  display: flex;
  gap: 6px;
  padding: 8px 16px;
  background: var(--jw-canvas);
  border-bottom: 1px solid var(--jw-border);
  overflow-x: auto;
}
.jw-tab-btn {
  padding: 4px 10px;
  border-radius: 999px;
  border: 1px solid var(--jw-border);
  background: var(--jw-surface);
  font-size: 12.5px;
  color: var(--jw-ink-muted);
  cursor: pointer;
  white-space: nowrap;
}
.jw-tab-btn.active {
  background: var(--jw-observatory);
  color: #fafaf8;
  border-color: var(--jw-observatory);
}
.jw-search-body {
  padding: 16px;
  overflow-y: auto;
}
.jw-search-empty {
  padding: 12px 4px;
  font-size: 14px;
  color: var(--jw-ink);
}
.jw-search-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.jw-search-hit a {
  display: block;
  padding: 12px 14px;
  border: 1px solid var(--jw-border);
  border-radius: var(--jw-radius-md);
  text-decoration: none;
  color: var(--jw-ink);
}
.jw-search-hit a:hover {
  border-color: var(--jw-champagne);
  background: var(--jw-canvas);
}
.jw-search-hit-title {
  font-weight: 700;
  font-size: 14.5px;
  margin-bottom: 4px;
}
.jw-search-hit-excerpt {
  font-size: 13px;
  color: var(--jw-ink-muted);
  line-height: 1.5;
}
.jw-search-hit-excerpt :deep(mark) {
  background: var(--jw-champagne-soft);
  color: #7c5e2b;
  padding: 0 2px;
  border-radius: 2px;
}
.jw-search-hit-url {
  margin-top: 4px;
  font-size: 11.5px;
  font-family: var(--jw-font-mono);
  color: var(--jw-champagne);
}
</style>
