<script setup lang="ts">
import { computed, ref } from 'vue'
import { queryClientCompatibility } from '../../utils/calculators'

const platform = ref('Windows / macOS / Linux')
const clientKey = ref('clash-verge-rev')
const onlyVerified = ref(true)

const results = computed(() => queryClientCompatibility(platform.value, clientKey.value, onlyVerified.value))
</script>

<template>
  <div class="jw-tool-card">
    <div class="jw-tool-head">
      <h3>工具 07 · 客户端兼容性查询器</h3>
      <p>默认仅显示明确记录支持第三方订阅的品牌；未确认第三方政策（如飞猫云）或仅专属端品牌（如隐形人）不会混入已确认兼容名单。</p>
    </div>

    <div class="jw-tool-grid">
      <label>
        <span>目标设备平台：</span>
        <select v-model="platform" class="jw-input">
          <option>Windows / macOS / Linux</option>
          <option>iOS / iPadOS</option>
          <option>Android</option>
          <option>OpenWrt 软路由</option>
        </select>
      </label>

      <label>
        <span>目标客户端：</span>
        <select v-model="clientKey" class="jw-input">
          <option value="clash-verge-rev">Clash / Mihomo 系 (Clash Verge Rev / FlClash / OpenClash)</option>
          <option value="shadowrocket">Shadowrocket（小火箭 iOS）</option>
          <option value="v2rayn">v2rayN / v2rayNG（Xray 系）</option>
          <option value="sing-box">sing-box / Hiddify / Karing</option>
        </select>
      </label>

      <label style="justify-content: flex-end;">
        <span style="display: flex; align-items: center; gap: 6px; padding-top: 22px;">
          <input v-model="onlyVerified" type="checkbox" />
          仅显示“资料已记录支持”品牌
        </span>
      </label>
    </div>

    <p style="font-size: 13px; color: var(--jw-ink-muted);">
      共检索到 <strong>{{ results.length }}</strong> 家匹配品牌：
    </p>

    <table>
      <thead>
        <tr>
          <th>品牌</th>
          <th>自研客户端</th>
          <th>第三方订阅政策</th>
          <th>兼容性说明</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in results" :key="item.brand.slug">
          <td><a :href="`/brands/${item.brand.slug}/`">{{ item.brand.name }}</a></td>
          <td>{{ item.compat?.hasProprietaryClient ? '提供' : '未单独记录' }}</td>
          <td>
            <span v-if="item.compat?.thirdPartySubscriptionPolicy === 'vendor_reported'" class="jw-badge jw-badge-ok">资料支持导入</span>
            <span v-else-if="item.compat?.thirdPartySubscriptionPolicy === 'not_supported'" class="jw-badge jw-badge-risk">不支持第三方</span>
            <span v-else class="jw-badge jw-badge-warn">待核实</span>
          </td>
          <td>{{ item.compat?.note }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<style scoped>
.jw-tool-card { background: var(--jw-surface); border: 1px solid var(--jw-border); border-radius: var(--jw-radius-lg); padding: 20px; margin: 18px 0; }
.jw-tool-head h3 { margin: 0 0 6px; }
.jw-tool-head p { margin: 0 0 14px; font-size: 13.5px; color: var(--jw-ink-muted); }
.jw-tool-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin-bottom: 12px; }
.jw-tool-grid label { display: flex; flex-direction: column; gap: 6px; font-size: 13px; }
.jw-input { padding: 8px 10px; border: 1px solid var(--jw-border); border-radius: var(--jw-radius-sm); background: var(--jw-canvas); }
@media (max-width: 720px) { .jw-tool-grid { grid-template-columns: 1fr; } }
</style>
