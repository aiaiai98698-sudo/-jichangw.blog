import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig } from 'vitepress'
import siteConfig from '../../data/site-config.json'

const DOCS_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const DOMAIN = siteConfig.domain
const IS_INDEXABLE = process.env.SITE_INDEXABLE === 'true' || siteConfig.indexable === true

const SECTION_LABELS: Record<string, string> = {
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

interface FaqItem {
  q: string
  a: string
}

function extractVisibleFaqItems(relativePath: string | undefined, frontmatterFaq: unknown): FaqItem[] {
  const filePath = relativePath ? path.join(DOCS_DIR, relativePath) : undefined
  if (filePath) {
    try {
      const md = fs.readFileSync(filePath, 'utf8')
      const match = md.match(/<FaqSection[\s\S]*?:items=(?:'([\s\S]*?)'|"([\s\S]*?)")[\s\S]*?\/>/)
      if (match) {
        const raw = (match[1] ?? match[2] ?? '').trim()
        let parsed: unknown = null
        try {
          parsed = JSON.parse(raw)
        } catch {
          const stripped = raw.replace(/'[^']*'|"[^"]*"/g, '')
          if (raw.startsWith('[') && raw.endsWith(']') && !/[()`$\\]/.test(stripped)) {
            try {
              parsed = new Function(`return (${raw})`)()
            } catch {
              parsed = null
            }
          }
        }
        if (Array.isArray(parsed)) {
          const items = parsed.filter(
            (x): x is FaqItem => Boolean(x && typeof x.q === 'string' && typeof x.a === 'string')
          )
          if (items.length > 0) return items
        }
      }

      // Only emit frontmatter faqSchema entries that genuinely appear in the visible markdown body
      if (Array.isArray(frontmatterFaq) && frontmatterFaq.length > 0) {
        const bodyOnly = md.replace(/^---[\s\S]*?---/, '')
        const normalizedBody = bodyOnly.replace(/\s+/g, '')
        return frontmatterFaq.filter((x): x is FaqItem => {
          if (!x || typeof x.q !== 'string' || typeof x.a !== 'string') return false
          const probe = x.q.trim().replace(/\s+/g, '').slice(0, 16)
          return probe.length >= 6 && normalizedBody.includes(probe)
        })
      }
    } catch {
      // Ignore read failure cleanly
    }
  }
  return []
}

const verificationHeadEntries: [string, Record<string, string>][] = []
const seoVerify = (siteConfig as any).seoVerification as Record<string, string> | undefined
if (seoVerify) {
  if (seoVerify.google) verificationHeadEntries.push(['meta', { name: 'google-site-verification', content: seoVerify.google }])
  if (seoVerify.bing) verificationHeadEntries.push(['meta', { name: 'msvalidate.01', content: seoVerify.bing }])
  if (seoVerify.baidu) verificationHeadEntries.push(['meta', { name: 'baidu-site-verification', content: seoVerify.baidu }])
  if (seoVerify.shenma) verificationHeadEntries.push(['meta', { name: 'shenma-site-verification', content: seoVerify.shenma }])
}

export default defineConfig({
  lang: 'zh-CN',
  title: '机场王 JichangW',
  titleTemplate: ':title',
  description: '专业机场推荐、深度品牌评测与网络服务消费指南。好机场，用数据说话。',
  cleanUrls: true,
  lastUpdated: false,
  appearance: false,
  sitemap: undefined,
  head: [
    ['meta', { charset: 'utf-8' }],
    ['meta', { name: 'viewport', content: 'width=device-width, initial-scale=1' }],
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/brand/favicon.svg' }],
    ['link', { rel: 'alternate', type: 'application/rss+xml', title: '机场王 JichangW RSS', href: `${DOMAIN}/rss.xml` }],
    ['meta', { property: 'og:site_name', content: '机场王 JichangW' }],
    ['meta', { property: 'og:locale', content: 'zh_CN' }],
    ['meta', { property: 'og:image', content: `${DOMAIN}/brand/og-cover.svg` }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['meta', { name: 'twitter:image', content: `${DOMAIN}/brand/og-cover.svg` }],
    ...verificationHeadEntries
  ],
  markdown: {
    lineNumbers: false
  },
  transformHead({ pageData }) {
    const relPath = pageData.relativePath
      .replace(/(^|\/)index\.md$/, '$1')
      .replace(/\.md$/, '/')
    const canonicalPath = relPath === '' ? '/' : relPath.startsWith('/') ? relPath : `/${relPath}`
    const canonicalUrl = `${DOMAIN}${canonicalPath}`
    const is404 = pageData.relativePath === '404.md'
    const allowIndex = IS_INDEXABLE && !is404 && pageData.frontmatter.noindex !== true
    const robotsValue = allowIndex ? 'index, follow' : 'noindex, nofollow'
    const pageTitle = pageData.title || '机场王｜机场推荐、机场排行榜与深度评测'
    const pageDesc =
      pageData.description ||
      pageData.frontmatter.description ||
      '专业机场推荐、深度品牌评测与网络服务消费指南。好机场，用数据说话。'

    const schemaType = (pageData.frontmatter.schemaType as string) || 'Article'
    const jsonLdList: Record<string, unknown>[] = []
    const orgRef = {
      '@type': 'Organization',
      '@id': `${DOMAIN}/#organization`,
      name: '机场王 JichangW',
      url: DOMAIN
    }

    if (canonicalPath === '/') {
      jsonLdList.push({
        '@context': 'https://schema.org',
        '@type': 'Organization',
        '@id': `${DOMAIN}/#organization`,
        name: '机场王 JichangW',
        url: DOMAIN,
        logo: `${DOMAIN}/brand/mark.svg`,
        sameAs: [siteConfig.contact.telegramUrl]
      })
      jsonLdList.push({
        '@context': 'https://schema.org',
        '@type': 'WebSite',
        '@id': `${DOMAIN}/#website`,
        name: '机场王 JichangW',
        url: DOMAIN,
        inLanguage: 'zh-CN',
        publisher: { '@id': `${DOMAIN}/#organization` }
      })
    } else if (!is404) {
      const segments = canonicalPath.split('/').filter(Boolean)
      const itemListElement = [
        { '@type': 'ListItem', position: 1, name: '首页', item: `${DOMAIN}/` },
        ...segments.map((seg, idx) => ({
          '@type': 'ListItem',
          position: idx + 2,
          name: idx === segments.length - 1 ? pageTitle.split('｜')[0] : SECTION_LABELS[seg] || seg,
          item: `${DOMAIN}/${segments.slice(0, idx + 1).join('/')}/`
        }))
      ]
      jsonLdList.push({
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        itemListElement
      })

      const pageSchema: Record<string, unknown> = {
        '@context': 'https://schema.org',
        '@type': schemaType,
        headline: pageTitle,
        description: pageDesc,
        url: canonicalUrl,
        mainEntityOfPage: {
          '@type': 'WebPage',
          '@id': canonicalUrl
        },
        image: `${DOMAIN}/brand/og-cover.svg`,
        inLanguage: 'zh-CN',
        datePublished: pageData.frontmatter.datePublished || '2026-12-07',
        dateModified: pageData.frontmatter.dateModified || '2026-12-07',
        publisher: orgRef
      }

      if (schemaType === 'Article' || schemaType === 'TechArticle') {
        pageSchema.author = {
          '@type': 'Organization',
          '@id': `${DOMAIN}/#organization`,
          name: '机场王评测实验室编辑组',
          url: `${DOMAIN}/about/`
        }
      }

      jsonLdList.push(pageSchema)
    }

    const visibleFaqItems = !is404
      ? extractVisibleFaqItems(pageData.relativePath, pageData.frontmatter.faqSchema)
      : []

    if (visibleFaqItems.length > 0) {
      jsonLdList.push({
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        mainEntity: visibleFaqItems.map((q) => ({
          '@type': 'Question',
          name: q.q,
          acceptedAnswer: {
            '@type': 'Answer',
            text: q.a
          }
        }))
      })
    }

    const headEntries: any[] = [
      ['meta', { name: 'robots', content: robotsValue }],
      ['meta', { property: 'og:type', content: canonicalPath === '/' ? 'website' : 'article' }],
      ['meta', { property: 'og:title', content: pageTitle }],
      ['meta', { property: 'og:description', content: pageDesc }],
      ['meta', { property: 'og:url', content: canonicalUrl }],
      ['meta', { name: 'twitter:title', content: pageTitle }],
      ['meta', { name: 'twitter:description', content: pageDesc }]
    ]

    if (!is404) {
      headEntries.push(['link', { rel: 'canonical', href: canonicalUrl }])
    }

    for (const ld of jsonLdList) {
      headEntries.push(['script', { type: 'application/ld+json' }, JSON.stringify(ld)])
    }

    return headEntries
  }
})
