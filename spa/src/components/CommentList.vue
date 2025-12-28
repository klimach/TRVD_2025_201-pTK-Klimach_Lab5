<template>
  <div>
    <CommentItem
      v-for="comment in topLevelComments"
      :key="comment.id"
      :comment="comment"
      @update="emit('update')"
      @delete="emit('update')"
    />

    <div v-if="topLevelComments.length === 0" class="u-muted" style="text-align: center; padding: 20px;">
      Поки що немає коментарів
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import CommentItem from './CommentItem.vue'

const props = defineProps({
  comments: {
    type: Array,
    required: true
  }
})

const emit = defineEmits(['update'])

const topLevelComments = computed(() => {
  return props.comments.filter(c => c.parent_id === null)
})
</script>
