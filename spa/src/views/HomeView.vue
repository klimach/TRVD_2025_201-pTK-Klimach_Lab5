<template>
  <div class="layout">
    <TheSidebar />

    <main class="content">
      <PostComposer v-if="isAuthenticated" @posted="loadPosts" />

      <section class="feed" v-if="!loading">
        <PostCard
          v-for="post in posts"
          :key="post.id"
          :post="post"
          @update="loadPosts"
          @delete="handlePostDelete"
        />
        <p v-if="posts.length === 0" class="u-muted" style="text-align: center;">
          Поки що немає постів
        </p>
      </section>

      <div v-else style="text-align: center; padding: 20px;">
        Завантаження...
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAuth } from '@/composables/useAuth'
import { postsAPI } from '@/services/api'
import PostCard from '@/components/PostCard.vue'
import PostComposer from '@/components/PostComposer.vue'
import TheSidebar from '@/components/TheSidebar.vue'

const { isAuthenticated } = useAuth()

const posts = ref([])
const loading = ref(true)

async function loadPosts() {
  loading.value = true
  try {
    posts.value = await postsAPI.getAll()
  } catch (error) {
    console.error('Failed to load posts:', error)
  } finally {
    loading.value = false
  }
}

function handlePostDelete(postId) {
  posts.value = posts.value.filter(p => p.id !== postId)
}

onMounted(() => {
  loadPosts()
})
</script>
