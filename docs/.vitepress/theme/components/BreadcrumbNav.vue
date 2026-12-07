<script setup lang="ts">
import { computed } from 'vue'
import { useData, useRoute } from 'vitepress'

const route = useRoute()
const { page } = useData()

const LABELS: Record<string, string> = {
  recommend: '机场推荐',
  ranking: '机场排行榜',
  reviews: '深度评测',
  pricing: '价格研究',
  scenarios: '场景指南',
  clients: '客户端',
  academy: '网络学院',
  brands: '品牌档案',
  compare: '品牌对比',
  lab: '评测实验室',
  tools: '消费工具',
  intel: '风险情报',
  methodology: '评测方法',
  about: '关于机场王',
  'editorial-policy': '编辑原则',
  disclosure: '商业推广披露',
  privacy: '隐私政策',
  contact: '联系我们',
  changelog: '更新记录',
  sitemap: '网站地图'
}

const crumbs = computed(() => {
  const parts = route.path.split('/').filter(Boolean)
  const items = [{ name: '首页', path: '/' }]
  let acc = ''
  parts.forEach((seg, idx) => {
    acc += `/${seg}`
    const isLast = idx === parts.length - 1
    const pageShort = (page.value.title || seg).split('｜')[0]
    items.push({
      name: isLast ? pageShort : LABELS[seg] || seg,
      path: `${acc}/`
    })
  })
  return items
})
</script>

<template>
  <nav v-if="crumbs.length > 1" class="jw-breadcrumb" aria-label="面包屑导航" data-pagefind-ignore>
    <span v-for="(c, idx) in crumbs" :key="c.path" class="jw-crumb-item">
      <a v-if="idx < crumbs.length - 1" :href="c.path">{{ c.name }}</a>
      <span v-else aria-current="page">{{ c.name }}</span>
      <span v-if="idx < crumbs.length - 1" class="jw-crumb-sep">/</span>
    </span>
  </nav>
</template>

<style scoped>
.jw-breadcrumb {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  font-size: 12.5px;
  color: var(--jw-ink-muted);
  margin-bottom: 14px;
}
.jw-breadcrumb a {
  color: var(--jw-ink-muted);
  text-decoration: none;
}
.jw-breadcrumb a:hover {
  color: var(--jw-champagne);
  text-decoration: underline;
}
.jw-crumb-sep {
  margin-left: 6px;
  color: var(--jw-border);
}
</style>
