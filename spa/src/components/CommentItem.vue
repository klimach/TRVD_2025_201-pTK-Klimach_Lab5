<template>
  <div class="comment">
    <header class="comment__header">
      <div class="avatar avatar--sm">{{ getInitials(comment.author.first_name) }}</div>

      <div class="comment__meta">
        <RouterLink :to="`/profile/${comment.author.username}`" class="comment__author">
          {{ comment.author.first_name }} {{ comment.author.last_name }}
        </RouterLink>
        <time class="comment__time" :datetime="comment.created_at">
          {{ formatDate(comment.created_at) }}
        </time>
      </div>

      <button
        v-if="user && user.id === comment.author.id"
        type="button"
        class="btn btn--ghost comment__actions"
        @click="handleDelete"
      >
        <span class="material-symbols-outlined">delete</span>
      </button>
    </header>

    <div class="comment__body">{{ comment.content }}</div>

    <footer class="comment__footer">
      <button type="button" class="chip chip--icon chip--small" @click="handleLike">
        <span
          class="material-symbols-outlined"
          :style="comment.is_liked ? 'font-variation-settings:\'FILL\' 1; color:#e53935' : ''"
        >
          favorite
        </span>
        <span class="counter">{{ comment.likes_count }}</span>
      </button>

      <button type="button" v-if="user" class="chip chip--small" @click="showReplyForm = !showReplyForm">
        Відповісти
      </button>
    </footer>

    <CommentForm
      v-if="showReplyForm"
      :post-id="comment.post_id"
      :parent-id="comment.id"
      @posted="handleReplyPosted"
      @cancel="showReplyForm = false"
    />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuth } from '@/composables/useAuth'
import { commentsAPI } from '@/services/api'
import { formatDate, getInitials } from '@/utils/dateFormat'
import CommentForm from './CommentForm.vue'

const { user } = useAuth()

const props = defineProps({
  comment: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['update', 'delete'])

const showReplyForm = ref(false)

async function handleLike() {
  try {
    // Optimistically update UI
    props.comment.is_liked = !props.comment.is_liked
    props.comment.likes_count += props.comment.is_liked ? 1 : -1

    await commentsAPI.toggleLike(props.comment.id)
  } catch (error) {
    // Revert on error
    props.comment.is_liked = !props.comment.is_liked
    props.comment.likes_count += props.comment.is_liked ? 1 : -1
    console.error('Failed to toggle like:', error)
  }
}

async function handleDelete() {
  if (confirm('Видалити коментар?')) {
    try {
      await commentsAPI.delete(props.comment.id)
      emit('delete', props.comment.id)
    } catch (error) {
      console.error('Failed to delete comment:', error)
    }
  }
}

function handleReplyPosted() {
  showReplyForm.value = false
  emit('update')
}
</script>
