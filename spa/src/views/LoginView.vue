<template>
  <div class="auth-shell">
    <section class="card auth" aria-labelledby="login-title">
      <h1 id="login-title" class="card__title">Вхід до Friendline</h1>

      <form class="auth__form" @submit.prevent="handleSubmit" autocomplete="on">
        <label class="field">
          <span class="field__label">Ім'я користувача</span>
          <input
            v-model="form.username"
            class="field__input"
            type="text"
            name="username"
            placeholder="ex. bruce_willis"
            autocomplete="username"
            required
          />
        </label>

        <label class="field">
          <span class="field__label">Пароль</span>
          <input
            v-model="form.password"
            class="field__input"
            type="password"
            name="password"
            placeholder="••••••••"
            autocomplete="current-password"
            required
          />
        </label>

        <p v-if="error" class="u-error">{{ error }}</p>

        <div class="auth__row">
          <label class="form-check">
            <input type="checkbox" name="remember" />
            <span>Запам'ятати мене</span>
          </label>
          <a class="u-link" href="#">Забули пароль?</a>
        </div>

        <button type="submit" class="btn btn--primary btn--block" :disabled="loading">
          {{ loading ? 'Завантаження...' : 'Увійти' }}
        </button>

        <p class="u-muted">
          Ще не маєте акаунта? <RouterLink to="/register" class="u-link">Зареєструватися</RouterLink>
        </p>
      </form>
    </section>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuth } from '@/composables/useAuth'

const router = useRouter()
const { login } = useAuth()

const form = ref({
  username: '',
  password: ''
})

const loading = ref(false)
const error = ref(null)

async function handleSubmit() {
  loading.value = true
  error.value = null

  const result = await login(form.value)

  loading.value = false

  if (result.success) {
    router.push('/')
  } else {
    error.value = result.error
  }
}
</script>
