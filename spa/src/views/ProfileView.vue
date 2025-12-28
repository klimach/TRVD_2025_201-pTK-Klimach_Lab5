<template>
  <div class="layout">
    <TheSidebar />

    <main class="content">
      <div v-if="loading" style="text-align: center; padding: 20px;">
        Завантаження...
      </div>

      <template v-else-if="profileUser">
        <div class="card profile__header">
          <div class="profile__cover"></div>

          <div class="profile__row">
            <div class="avatar avatar--xl">{{ getInitials(profileUser.first_name) }}</div>

            <div>
              <h1 class="profile__name">{{ profileUser.first_name }} {{ profileUser.last_name }}</h1>
              <p class="profile__handle">@{{ profileUser.username }}</p>
            </div>

            <div class="profile__actions">
              <button
                v-if="user && user.id === profileUser.id"
                type="button"
                class="btn"
                @click="router.push('/')"
              >
                Редагувати
              </button>
              <button
                v-else-if="user"
                type="button"
                class="btn btn--primary"
                @click="handleFollow"
              >
                {{ isFollowing ? 'Відписатись' : 'Підписатись' }}
              </button>
            </div>
          </div>

          <ul class="stats">
            <li>
              <span class="stats__num">{{ profileUser.followers_count }}</span>
              <span class="stats__label">Підписників</span>
            </li>
            <li>
              <span class="stats__num">{{ profileUser.following_count }}</span>
              <span class="stats__label">Підписок</span>
            </li>
          </ul>
        </div>

        <section class="feed">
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
      </template>

      <div v-else style="text-align: center; padding: 20px;">
        Користувача не знайдено
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuth } from '@/composables/useAuth'
import { usersAPI } from '@/services/api'
import { getInitials } from '@/utils/dateFormat'
import PostCard from '@/components/PostCard.vue'
import TheSidebar from '@/components/TheSidebar.vue'

const route = useRoute()
const router = useRouter()
const { user } = useAuth()

const profileUser = ref(null)
const posts = ref([])
const loading = ref(true)
const isFollowing = ref(false)

async function loadProfile() {
  try {
    profileUser.value = await usersAPI.getByUsername(route.params.username)

    if (user.value && user.value.id !== profileUser.value.id) {
      const result = await usersAPI.isFollowing(profileUser.value.id)
      isFollowing.value = result.is_following
    }
  } catch (error) {
    console.error('Failed to load profile:', error)
  }
}

async function loadPosts() {
  if (!profileUser.value) return

  try {
    posts.value = await usersAPI.getUserPosts(profileUser.value.id)
  } catch (error) {
    console.error('Failed to load posts:', error)
  }
}

async function loadData() {
  loading.value = true
  await loadProfile()
  await loadPosts()
  loading.value = false
}

async function handleFollow() {
  try {
    if (isFollowing.value) {
      await usersAPI.unfollow(profileUser.value.id)
    } else {
      await usersAPI.follow(profileUser.value.id)
    }
    isFollowing.value = !isFollowing.value
    await loadProfile() // Reload to update follower count
  } catch (error) {
    console.error('Failed to toggle follow:', error)
  }
}

function handlePostDelete(postId) {
  posts.value = posts.value.filter(p => p.id !== postId)
}

onMounted(() => {
  loadData()
})

watch(() => route.params.username, () => {
  if (route.params.username) {
    loadData()
  }
})
</script>
