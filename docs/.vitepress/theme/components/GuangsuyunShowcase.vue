<script setup lang="ts">
import { ref } from 'vue'
import { SITE_CONFIG, getAffiliateByBrand } from '../utils/catalog'

const plans = SITE_CONFIG.guangsuyunFeaturedPlans
const aff = getAffiliateByBrand('guangsuyun')
const copied = ref(false)

async function copyCoupon() {
  try {
    await navigator.clipboard.writeText('AMM')
    copied.value = true
    setTimeout(() => {
      copied.value = false
    }, 1800)
  } catch {
    copied.value = false
  }
}
</script>

<template>
  <section class="jw-gsy-showcase">
    <div class="jw-gsy-header">
      <div>
        <span class="jw-badge jw-badge-gold">第一商业主推品牌 · 固定静态展示</span>
        <h3 style="margin: 10px 0 6px; font-size: 22px;">光速云（Guangsuyun）核心四档代表套餐</h3>
        <p style="margin: 0; font-size: 14px; color: var(--jw-ink-muted);">
          资料记载 2020 年运营 · IEPL/企业级内网专线 · VLESS 协议 · 自研客户端与 Clash / Shadowrocket 订阅双支持 · 支付支持支付宝 / 微信 / USDT。
        </p>
      </div>
      <div class="jw-gsy-coupon-wrap">
        <span style="font-size: 12.5px; color: var(--jw-ink-muted);">资料记载新人优惠码：</span>
        <button type="button" class="jw-btn jw-btn-outline" style="padding: 6px 12px;" @click="copyCoupon">
          <code>AMM</code>
          <span>{{ copied ? '已复制' : '复制优惠码' }}</span>
        </button>
      </div>
    </div>

    <!-- Strictly fixed static order: 月付 -> 年付 -> 一次性，no dynamic sorting or smart tags -->
    <div class="jw-gsy-grid">
      <div v-for="plan in plans" :key="plan.id" class="jw-card jw-gsy-card">
        <div class="jw-gsy-cat">{{ plan.category }}</div>
        <h4 class="jw-gsy-name">{{ plan.name }}</h4>
        <div class="jw-gsy-price tabular-nums">{{ plan.priceText }}</div>
        <div class="jw-gsy-traffic tabular-nums">流量口径：{{ plan.trafficText }}</div>
        <p class="jw-gsy-note">{{ plan.note }}</p>
      </div>
    </div>

    <div class="jw-gsy-footer">
      <div style="display: flex; gap: 10px; flex-wrap: wrap;">
        <a
          v-if="aff?.primaryUrl"
          :href="aff.primaryUrl"
          target="_blank"
          rel="nofollow sponsored noopener"
          class="jw-btn jw-btn-gold"
        >
          访问光速云注册入口 ↗
        </a>
        <a href="/reviews/guangsuyun/" class="jw-btn jw-btn-primary">阅读万字旗舰深度评测</a>
        <a href="/pricing/guangsuyun/" class="jw-btn jw-btn-outline">查看全部 7 档完整套餐</a>
        <a href="/lab/guangsuyun/" class="jw-btn jw-btn-outline">查看 2026-08-19 实测解锁证据</a>
      </div>
      <p style="margin: 12px 0 0; font-size: 12px; color: var(--jw-ink-muted);">
        含推广链接，通过链接注册可能为本站带来佣金。本区采用固定静态套餐顺序（月付 → 年付 → 一次性），不使用动态排序或智能匹配；实际活动及折扣边界请以官方结算页为准。
      </p>
    </div>
  </section>
</template>

<style scoped>
.jw-gsy-showcase {
  background: var(--jw-surface);
  border: 1px solid var(--jw-border);
  border-top: 3px solid var(--jw-champagne);
  border-radius: var(--jw-radius-lg);
  padding: 24px;
  margin: 24px 0;
  box-shadow: var(--jw-shadow-card);
}
.jw-gsy-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 16px;
  flex-wrap: wrap;
  margin-bottom: 18px;
}
.jw-gsy-coupon-wrap {
  display: flex;
  align-items: center;
  gap: 8px;
}
.jw-gsy-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
}
.jw-gsy-card {
  display: flex;
  flex-direction: column;
  background: var(--jw-canvas);
}
.jw-gsy-cat {
  font-size: 11.5px;
  font-weight: 700;
  color: var(--jw-champagne);
  letter-spacing: 0.04em;
  margin-bottom: 4px;
}
.jw-gsy-name {
  margin: 0 0 8px;
  font-size: 17px;
  font-weight: 800;
  color: var(--jw-ink);
}
.jw-gsy-price {
  font-size: 18px;
  font-weight: 800;
  color: var(--jw-observatory);
  margin-bottom: 4px;
}
.jw-gsy-traffic {
  font-size: 13.5px;
  font-weight: 600;
  color: var(--jw-ink);
  margin-bottom: 8px;
}
.jw-gsy-note {
  margin: 0;
  font-size: 12.5px;
  line-height: 1.6;
  color: var(--jw-ink-muted);
}
.jw-gsy-footer {
  margin-top: 18px;
  padding-top: 16px;
  border-top: 1px solid var(--jw-border);
}
@media (max-width: 1024px) {
  .jw-gsy-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 600px) {
  .jw-gsy-grid {
    grid-template-columns: 1fr;
  }
}
</style>
