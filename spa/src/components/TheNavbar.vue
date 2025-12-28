<template>
  <nav class="topbar">
    <RouterLink to="/" class="brand">Friendline</RouterLink>

    <div class="topbar__right">
      <template v-if="isAuthenticated && user">
        <span class="username">@{{ user.username }}</span>
        <button type="button" class="btn" @click="handleLogout">Вихід</button>
      </template>
      <template v-else>
        <RouterLink to="/login" class="btn">Вхід</RouterLink>
        <RouterLink to="/register" class="btn btn--primary">Реєстрація</RouterLink>
      </template>
    </div>
  </nav>
</template>

<script setup>
import { RouterLink, useRouter } from 'vue-router'
import { useAuth } from '@/composables/useAuth'

const router = useRouter()
const { user, isAuthenticated, logout } = useAuth()

function handleLogout() {
  logout()
  router.push('/login')
}
</script>
