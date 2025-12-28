<template>
  <article class="post card">
    <header class="post__header">
      <div class="avatar">{{ getInitials(post.author.first_name) }}</div>

      <div class="post__meta">
        <RouterLink :to="`/profile/${post.author.username}`" class="post__author">
          {{ post.author.first_name }} {{ post.author.last_name }}
        </RouterLink>
        <time class="post__time" :datetime="post.created_at">
          {{ formatDate(post.created_at) }}
        </time>
      </div>

      <button
        v-if="user && user.id === post.author.id"
        type="button"
        class="btn btn--ghost post__actions"
        @click="handleDelete"
      >
        <span class="material-symbols-outlined">delete</span>
      </button>
    </header>

    <div class="post__body">{{ post.content }}</div>

    <figure v-if="post.image_path" class="post__media">
      <img class="post__image" :src="post.image_path" alt="Зображення до поста" />
    </figure>

    <footer class="post__footer">
      <button type="button" class="chip chip--icon" @click="handleLike">
        <span
          class="material-symbols-outlined"
          :style="post.is_liked ? 'font-variation-settings:\'FILL\' 1; color:#e53935' : ''"
        >
          favorite
        </span>
        <span class="counter">{{ post.likes_count }}</span>
      </button>

      <RouterLink :to="`/post/${post.id}`" class="chip chip--icon">
        <span class="material-symbols-outlined">chat_bubble</span>
        <span class="counter">{{ post.comments_count }}</span>
      </RouterLink>
    </footer>
  </article>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { useAuth } from '@/composables/useAuth'
import { postsAPI } from '@/services/api'
import { formatDate, getInitials } from '@/utils/dateFormat'

const { user } = useAuth()

const props = defineProps({
  post: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['update', 'delete'])

async function handleLike() {
  try {
    // Optimistically update UI
    props.post.is_liked = !props.post.is_liked
    props.post.likes_count += props.post.is_liked ? 1 : -1

    await postsAPI.toggleLike(props.post.id)
  } catch (error) {
    // Revert on error
    props.post.is_liked = !props.post.is_liked
    props.post.likes_count += props.post.is_liked ? 1 : -1
    console.error('Failed to toggle like:', error)
  }
}

async function handleDelete() {
  if (confirm('Видалити пост?')) {
    try {
      await postsAPI.delete(props.post.id)
      emit('delete', props.post.id)
    } catch (error) {
      console.error('Failed to delete post:', error)
    }
  }
}
</script>
