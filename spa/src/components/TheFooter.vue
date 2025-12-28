<template>
  <footer class="footer">
    <div class="footer__inner">
      <div class="footer__cols">
        <nav class="footer__col">
          <RouterLink to="/" class="footer__link">Головна</RouterLink>
          <template v-if="isAuthenticated && user">
            <RouterLink :to="`/profile/${user.username}`" class="footer__link">
              Профіль
            </RouterLink>
          </template>
          <template v-else>
            <RouterLink to="/login" class="footer__link">Логін</RouterLink>
            <RouterLink to="/register" class="footer__link">Реєстрація</RouterLink>
          </template>
        </nav>
      </div>
      <div class="footer__note">Лабораторна робота 5 - Соціальна мережа (SPA)</div>
    </div>
  </footer>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { useAuth } from '@/composables/useAuth'

const { user, isAuthenticated } = useAuth()
</script>
