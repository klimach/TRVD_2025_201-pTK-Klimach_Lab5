<template>
  <div class="layout">
    <TheSidebar />

    <main class="content">
      <div v-if="loading" style="text-align: center; padding: 20px;">
        Завантаження...
      </div>

      <template v-else-if="post">
        <PostCard
          :post="post"
          @update="loadPost"
          @delete="router.push('/')"
        />

        <div class="card">
          <h2 class="card__title">Коментарі</h2>

          <CommentForm
            v-if="isAuthenticated"
            :post-id="post.id"
            @posted="loadComments"
          />

          <CommentList
            :comments="comments"
            @update="loadComments"
          />
        </div>
      </template>

      <div v-else style="text-align: center; padding: 20px;">
        Пост не знайдено
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuth } from '@/composables/useAuth'
import { postsAPI, commentsAPI } from '@/services/api'
import PostCard from '@/components/PostCard.vue'
import CommentForm from '@/components/CommentForm.vue'
import CommentList from '@/components/CommentList.vue'
import TheSidebar from '@/components/TheSidebar.vue'

const route = useRoute()
const router = useRouter()
const { isAuthenticated } = useAuth()

const post = ref(null)
const comments = ref([])
const loading = ref(true)

async function loadPost() {
  try {
    post.value = await postsAPI.getById(route.params.id)
  } catch (error) {
    console.error('Failed to load post:', error)
  }
}

async function loadComments() {
  try {
    comments.value = await commentsAPI.getByPostId(route.params.id)
  } catch (error) {
    console.error('Failed to load comments:', error)
  }
}

async function loadData() {
  loading.value = true
  await Promise.all([loadPost(), loadComments()])
  loading.value = false
}

onMounted(() => {
  loadData()
})
</script>
