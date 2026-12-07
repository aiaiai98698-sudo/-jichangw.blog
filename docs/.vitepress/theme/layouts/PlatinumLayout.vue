<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import { useData, useRoute } from 'vitepress'
import { PRIMARY_NAV } from '../../config/nav'
import { SITE_CONFIG } from '../utils/catalog'
import PagefindSearch from '../components/PagefindSearch.vue'
import BreadcrumbNav from '../components/BreadcrumbNav.vue'

const { frontmatter, page } = useData()
const route = useRoute()

const mobileOpen = ref(false)
const searchOpen = ref(false)
const scrollProgress = ref(0)
const showBackTop = ref(false)

const isHome = computed(() => route.path === '/' || frontmatter.value.layout === 'home')

const leftLinks = computed(() => {
  const p = route.path
  for (const item of PRIMARY_NAV) {
    if (p === item.link || p.startsWith(item.link)) {
      return { title: item.label, items: item.children }
    }
  }
  if (p.startsWith('/brands/')) {
    return {
      title: '品牌数据库导航',
      items: [
        { label: '全部 33 家品牌全库', link: '/brands/' },
        { label: '光速云品牌档案', link: '/brands/guangsuyun/' },
        { label: '暮光加速品牌档案', link: '/brands/twilight/' },
        { label: '飞猫云品牌档案', link: '/brands/flycat/' },
        { label: '微风网络品牌档案', link: '/brands/breezenet/' },
        { label: '评测方法与状态口径', link: '/methodology/' }
      ]
    }
  }
  return null
})

const headers = computed(() => page.value.headers ?? [])

function updateScroll() {
  const doc = document.documentElement
  const scrollTop = doc.scrollTop || document.body.scrollTop
  const max = doc.scrollHeight - doc.clientHeight
  scrollProgress.value = max > 0 ? Math.min(100, Math.round((scrollTop / max) * 100)) : 0
  showBackTop.value = scrollTop > 420
}

function handleKeydown(e: KeyboardEvent) {
  if ((e.key === '/' && !['INPUT', 'TEXTAREA', 'SELECT'].includes((e.target as HTMLElement)?.tagName)) || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k')) {
    e.preventDefault()
    searchOpen.value = true
  } else if (e.key === 'Escape') {
    mobileOpen.value = false
    searchOpen.value = false
  }
}

function scrollToTop() {
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

watch(
  () => route.path,
  () => {
    mobileOpen.value = false
  }
)

onMounted(() => {
  window.addEventListener('scroll', updateScroll, { passive: true })
  window.addEventListener('keydown', handleKeydown)
  updateScroll()
})

onUnmounted(() => {
  window.removeEventListener('scroll', updateScroll)
  window.removeEventListener('keydown', handleKeydown)
})
</script>

<template>
  <div class="jw-shell">
    <div class="jw-progress-track" aria-hidden="true">
      <div class="jw-progress-fill" :style="{ width: `${scrollProgress}%` }"></div>
    </div>

    <!-- Top Media Identity Ribbon -->
    <div class="jw-topbar" data-pagefind-ignore>
      <div class="jw-topbar-inner">
        <span class="jw-topbar-tag">
          <span class="jw-topbar-dot"></span>
          <span>机场王 JichangW · 独立网络评测媒体与消费决策研究平台</span>
        </span>
        <div class="jw-topbar-meta">
          <span>Slogan：好机场，用数据说话。</span>
          <a href="/methodology/">数据口径与分级规范</a>
          <a href="/disclosure/">商业推广披露</a>
          <a href="/lab/">Platinum Lab 证据中心</a>
        </div>
      </div>
    </div>

    <!-- Primary Header -->
    <header class="jw-header" data-pagefind-ignore>
      <div class="jw-header-inner">
        <a href="/" class="jw-brand-link" aria-label="机场王 JichangW 首页">
          <img src="/brand/logo.svg" alt="机场王 JichangW" class="jw-brand-logo" width="200" height="40" />
        </a>

        <nav class="jw-nav" aria-label="主导航">
          <div v-for="item in PRIMARY_NAV" :key="item.link" class="jw-nav-item">
            <a
              :href="item.link"
              class="jw-nav-trigger"
              :class="{ 'is-active': route.path.startsWith(item.link) }"
            >
              {{ item.label }}
            </a>
            <div class="jw-megamenu" role="region" :aria-label="`${item.label}子栏目`">
              <div class="jw-megamenu-title">{{ item.label }} · 专题矩阵</div>
              <div class="jw-megamenu-grid">
                <a v-for="sub in item.children" :key="sub.link" :href="sub.link">
                  {{ sub.label }}
                </a>
              </div>
            </div>
          </div>
        </nav>

        <div class="jw-header-actions">
          <button
            type="button"
            class="jw-search-btn"
            aria-label="打开全站中文搜索"
            @click="searchOpen = true"
          >
            <span>搜索</span>
            <span class="jw-search-label">光速云 / Clash / 年付</span>
            <kbd class="jw-kbd">/</kbd>
          </button>

          <button
            type="button"
            class="jw-mobile-toggle"
            :aria-expanded="mobileOpen"
            aria-label="打开导航菜单"
            @click="mobileOpen = true"
          >
            菜单
          </button>
        </div>
      </div>
    </header>

    <!-- Main Body -->
    <main class="jw-main-shell" data-pagefind-body>
      <div v-if="isHome" class="jw-home-surface vp-doc">
        <Content />
      </div>

      <div
        v-else
        class="jw-doc-grid"
        :class="{
          'no-left': !leftLinks,
          'full-width': frontmatter.fullWidth === true
        }"
      >
        <aside v-if="leftLinks && frontmatter.fullWidth !== true" class="jw-side-rail jw-left-rail" data-pagefind-ignore>
          <p class="jw-side-rail-title">{{ leftLinks.title }}</p>
          <ul class="jw-side-list">
            <li v-for="l in leftLinks.items" :key="l.link">
              <a :href="l.link" :class="{ active: route.path === l.link }">{{ l.label }}</a>
            </li>
          </ul>
        </aside>

        <article class="jw-article-surface vp-doc">
          <BreadcrumbNav />
          <Content />
        </article>

        <aside v-if="frontmatter.fullWidth !== true" class="jw-side-rail jw-right-rail" data-pagefind-ignore>
          <p class="jw-side-rail-title">页面目录与关联</p>
          <ul v-if="headers.length > 0" class="jw-side-list">
            <li v-for="h in headers" :key="h.slug">
              <a :href="`#${h.slug}`">{{ h.title }}</a>
            </li>
          </ul>
          <p v-else style="font-size: 12.5px; color: var(--jw-ink-muted); margin: 0 0 12px;">
            当前页面包含结构化数据与交互模块。
          </p>
          <hr style="border: 0; border-top: 1px solid var(--jw-border); margin: 14px 0;" />
          <p class="jw-side-rail-title">快速研究工具</p>
          <ul class="jw-side-list">
            <li><a href="/tools/">9 大消费决策工具</a></li>
            <li><a href="/compare/">品牌横向对比中心</a></li>
            <li><a href="/brands/">33 家品牌数据库</a></li>
            <li><a href="/lab/">原始证据与测速截图</a></li>
          </ul>
        </aside>
      </div>
    </main>

    <!-- Three-Column Platinum Brand Footer -->
    <footer class="jw-footer" data-pagefind-ignore>
      <div class="jw-footer-inner">
        <div class="jw-footer-cols">
          <div>
            <img src="/brand/logo-dark.svg" alt="机场王 JichangW" width="210" height="42" style="margin-bottom: 12px;" />
            <p style="font-size: 13.5px; line-height: 1.75; margin: 0 0 10px; color: #cbd5e1;">
              <strong>好机场，用数据说话。</strong> 机场王（jichangw.blog）是独立的中文机场评测媒体与网络消费决策平台，提供品牌档案核查、多维度价格对比、客户端百科与网络技术知识库。
            </p>
            <p style="font-size: 12.5px; line-height: 1.6; margin: 0; color: #94a3b8;">
              声明：本站不直接运营或销售任何代理订阅服务；品牌名称中的“王”仅为媒体识别与评测定位，不代表行业第一或绝对安全承诺。部分商业链接含推广佣金，均按统一标准披露。
            </p>
          </div>

          <div>
            <h4>内容导航</h4>
            <ul class="jw-footer-links">
              <li><a href="/recommend/">机场推荐</a></li>
              <li><a href="/ranking/">机场排行榜</a></li>
              <li><a href="/reviews/">品牌深度评测</a></li>
              <li><a href="/pricing/">套餐价格研究</a></li>
              <li><a href="/clients/">第三方客户端</a></li>
              <li><a href="/academy/">网络学院</a></li>
              <li><a href="/lab/">评测实验室</a></li>
              <li><a href="/tools/">消费决策工具</a></li>
              <li><a href="/brands/">品牌全库</a></li>
              <li><a href="/compare/">品牌横向对比</a></li>
            </ul>
          </div>

          <div>
            <h4>关于与联系</h4>
            <ul class="jw-footer-links">
              <li><a href="/about/">关于机场王</a></li>
              <li><a href="/editorial-policy/">编辑原则</a></li>
              <li><a href="/methodology/">评测方法</a></li>
              <li><a href="/disclosure/">商业推广披露</a></li>
              <li><a href="/privacy/">隐私政策</a></li>
              <li><a href="/intel/">风险与运营情报</a></li>
              <li><a href="/changelog/">数据更新记录</a></li>
              <li><a href="/contact/">内容纠错与联系</a></li>
              <li><a href="/sitemap/">HTML 网站地图</a></li>
              <li><a href="/rss.xml">RSS 订阅</a></li>
            </ul>
            <div style="margin-top: 14px; font-size: 13px; color: #e2e8f0;">
              网站编辑部 Telegram：
              <a :href="SITE_CONFIG.contact.telegramUrl" target="_blank" rel="noopener noreferrer" style="color: #e5c994; font-weight: 600;">
                {{ SITE_CONFIG.contact.telegramHandle }}
              </a>
              <div style="font-size: 11.5px; color: #94a3b8; margin-top: 4px;">
                仅限本站编辑纠错与商务联络，并非光速云或任何服务商官方客服。
              </div>
            </div>
          </div>
        </div>

        <div class="jw-footer-bottom">
          <span>Copyright © 2026 机场王 JichangW · jichangw.blog</span>
          <span>数据来源：公开来源档案 / 2026-08-11 & 2026-08-19 实测截图归档 / 索引开关：{{ SITE_CONFIG.indexable ? '已开放索引' : '本地预览保护 (noindex)' }}</span>
        </div>
      </div>
    </footer>

    <!-- Mobile Drawer -->
    <div v-if="mobileOpen" class="jw-mobile-drawer" data-pagefind-ignore @click.self="mobileOpen = false">
      <div class="jw-mobile-panel" role="dialog" aria-label="移动端导航菜单">
        <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--jw-border); padding-bottom: 12px;">
          <strong>机场王 JichangW 导航</strong>
          <button type="button" class="jw-btn jw-btn-outline" style="padding: 4px 10px;" @click="mobileOpen = false">关闭</button>
        </div>
        <div v-for="item in PRIMARY_NAV" :key="item.link">
          <a :href="item.link" style="font-weight: 700; font-size: 15px; color: var(--jw-ink); text-decoration: none; display: block; margin-bottom: 6px;">
            {{ item.label }}
          </a>
          <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 4px 8px; padding-left: 8px; border-left: 2px solid var(--jw-champagne);">
            <a v-for="sub in item.children" :key="sub.link" :href="sub.link" style="font-size: 13px; color: var(--jw-ink-muted); text-decoration: none; padding: 3px 0;">
              {{ sub.label }}
            </a>
          </div>
        </div>
      </div>
    </div>

    <!-- Search Modal -->
    <PagefindSearch :open="searchOpen" @close="searchOpen = false" />

    <!-- Back to Top -->
    <button v-if="showBackTop" type="button" class="jw-backtop" data-pagefind-ignore @click="scrollToTop">
      ↑ 返回顶部
    </button>
  </div>
</template>
