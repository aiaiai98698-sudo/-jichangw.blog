<script setup lang="ts">
defineProps<{
  title?: string
  items: Array<{ q: string; a: string; url?: string }>
}>()
</script>

<template>
  <section class="jw-faq-box">
    <h3>{{ title || '常见问题（FAQ）' }}</h3>
    <div class="jw-faq-list">
      <details v-for="(item, idx) in items" :key="idx" open class="jw-faq-item">
        <summary>{{ item.q }}</summary>
        <p>{{ item.a }}</p>
        <p v-if="item.url" style="margin-top: 6px; font-size: 13px;">
          关联延伸：<a :href="item.url">{{ item.url }}</a>
        </p>
      </details>
    </div>
  </section>
</template>

<style scoped>
.jw-faq-box {
  margin-top: 24px;
  border-top: 1px solid var(--jw-border);
  padding-top: 18px;
}
.jw-faq-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.jw-faq-item {
  border: 1px solid var(--jw-border);
  border-radius: var(--jw-radius-md);
  padding: 12px 16px;
  background: var(--jw-canvas);
}
.jw-faq-item summary {
  font-weight: 700;
  cursor: pointer;
  color: var(--jw-ink);
}
.jw-faq-item p {
  margin: 8px 0 0;
  font-size: 14.5px;
  line-height: 1.7;
}
</style>
