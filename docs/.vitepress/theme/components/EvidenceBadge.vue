<script setup lang="ts">
import { computed } from 'vue'
import { formatDataStatusLabel } from '../utils/catalog'

const props = defineProps<{
  status: string
  prefix?: string
}>()

const badgeClass = computed(() => {
  if (props.status === 'verified' || props.status === 'measured') return 'jw-badge-ok'
  if (props.status === 'historical' || props.status === 'not_supported') return 'jw-badge-risk'
  if (props.status === 'pending' || props.status === 'pending_verification' || props.status === 'review-required') return 'jw-badge-warn'
  return 'jw-badge-info'
})
</script>

<template>
  <span class="jw-badge" :class="badgeClass">
    <span v-if="prefix">{{ prefix }}：</span>
    {{ formatDataStatusLabel(status) }}
  </span>
</template>
