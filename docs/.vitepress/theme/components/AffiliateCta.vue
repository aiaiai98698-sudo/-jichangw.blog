<script setup lang="ts">
import { computed, ref } from 'vue'
import { getAffiliateByBrand, getBrandBySlug } from '../utils/catalog'

const props = defineProps<{
  brandSlug: string
  showCompareLink?: boolean
  compact?: boolean
}>()

const brand = computed(() => getBrandBySlug(props.brandSlug))
const aff = computed(() => getAffiliateByBrand(props.brandSlug))
const copied = ref('')

async function copyCode(code: string) {
  try {
    await navigator.clipboard.writeText(code)
    copied.value = code
    setTimeout(() => {
      copied.value = ''
    }, 1800)
  } catch {
    copied.value = ''
  }
}
</script>

<template>
  <div v-if="brand" class="jw-cta-box" :class="{ compact }" data-pagefind-ignore>
    <div class="jw-cta-main">
      <div>
        <div class="jw-cta-badges">
          <span v-if="brand.commercialRank" class="jw-badge jw-badge-gold">
            商业展示第 {{ brand.commercialRank }} 位{{ brand.isPrimaryPromote ? ' · 第一主推' : '' }}
          </span>
          <span v-if="brand.operatingStatus === 'historical'" class="jw-badge jw-badge-risk">
            历史档案（2026-08-09，状态未核实）
          </span>
          <span v-else class="jw-badge jw-badge-info">运营状态：待核实</span>
        </div>
        <h4 class="jw-cta-title">{{ brand.name }}（{{ brand.englishName }}）资料与入口</h4>
        <p class="jw-cta-desc">
          <span v-if="brand.coupons.length > 0">
            记录优惠码：
            <button
              v-for="c in brand.coupons"
              :key="c"
              type="button"
              class="jw-coupon-btn"
              title="点击复制优惠码"
              @click="copyCode(c)"
            >
              <code>{{ c }}</code>
              <span>{{ copied === c ? '已复制' : '复制' }}</span>
            </button>
          </span>
          <span v-else>当前资料未提供有效优惠码。</span>
        </p>
      </div>

      <div class="jw-cta-actions">
        <a
          v-if="aff?.primaryUrl && brand.operatingStatus !== 'historical'"
          :href="aff.primaryUrl"
          target="_blank"
          rel="nofollow sponsored noopener"
          class="jw-btn jw-btn-gold"
        >
          访问品牌注册入口 ↗
        </a>
        <span v-else-if="brand.operatingStatus === 'historical'" class="jw-badge jw-badge-risk">
          历史链接已停用跳转（防止误导当前在售）
        </span>
        <a :href="`/brands/${brand.slug}/`" class="jw-btn jw-btn-outline">查看品牌档案</a>
        <a v-if="showCompareLink" href="/compare/" class="jw-btn jw-btn-outline">比较同类套餐</a>
      </div>
    </div>

    <p class="jw-cta-disclosure">
      披露：{{ aff?.disclosureText || '含推广链接，通过链接注册可能为本站带来佣金。' }}
      商业展示顺序与客观价格/性能排序相互独立；本站非该品牌官方客服，请自行核验当前结算页价格与条款。
    </p>
  </div>
</template>

<style scoped>
.jw-cta-box {
  margin: 22px 0;
  padding: 18px 20px;
  background: var(--jw-canvas);
  border: 1px solid var(--jw-border);
  border-left: 4px solid var(--jw-champagne);
  border-radius: var(--jw-radius-md);
}
.jw-cta-box.compact {
  padding: 14px 16px;
}
.jw-cta-main {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
}
.jw-cta-badges {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin-bottom: 8px;
}
.jw-cta-title {
  margin: 0 0 6px;
  font-size: 16px;
  color: var(--jw-ink);
}
.jw-cta-desc {
  margin: 0;
  font-size: 13.5px;
  color: var(--jw-ink-muted);
}
.jw-coupon-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  margin: 2px 6px 2px 0;
  padding: 2px 8px;
  background: var(--jw-surface);
  border: 1px dashed var(--jw-champagne);
  border-radius: 4px;
  cursor: pointer;
  font-size: 12.5px;
  color: var(--jw-ink);
}
.jw-cta-actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  align-items: center;
}
.jw-cta-disclosure {
  margin: 12px 0 0;
  padding-top: 10px;
  border-top: 1px solid var(--jw-border);
  font-size: 12px;
  line-height: 1.5;
  color: var(--jw-ink-muted);
}
</style>
