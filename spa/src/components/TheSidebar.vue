<template>
  <aside class="sidebar">
    <nav>
      <ul class="menu">
        <li>
          <RouterLink to="/" class="menu__link" active-class="menu__link--active" exact>
            Головна
          </RouterLink>
        </li>
        <li v-if="isAuthenticated && user">
          <RouterLink :to="`/profile/${user.username}`" class="menu__link" active-class="menu__link--active">
            Профіль
          </RouterLink>
        </li>
        <template v-else>
          <li>
            <RouterLink to="/login" class="menu__link" active-class="menu__link--active">
              Логін
            </RouterLink>
          </li>
          <li>
            <RouterLink to="/register" class="menu__link" active-class="menu__link--active">
              Реєстрація
            </RouterLink>
          </li>
        </template>
      </ul>
    </nav>
  </aside>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { useAuth } from '@/composables/useAuth'

const { user, isAuthenticated } = useAuth()
</script>
