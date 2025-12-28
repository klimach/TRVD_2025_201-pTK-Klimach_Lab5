<template>
  <div class="auth-shell">
    <section class="card auth" aria-labelledby="register-title">
      <h1 id="register-title" class="card__title">Створити акаунт</h1>

      <form class="auth__form" @submit.prevent="handleSubmit" autocomplete="on">
        <label class="field">
          <span class="field__label">Ім'я</span>
          <input
            v-model="form.first_name"
            class="field__input"
            type="text"
            name="first_name"
            placeholder="ex. Брюс"
            autocomplete="given-name"
            required
          />
        </label>

        <label class="field">
          <span class="field__label">Фамілія</span>
          <input
            v-model="form.last_name"
            class="field__input"
            type="text"
            name="last_name"
            placeholder="ex. Вілліс"
            autocomplete="family-name"
            required
          />
        </label>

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
          <span class="field__label">Електронна пошта</span>
          <input
            v-model="form.email"
            class="field__input"
            type="email"
            name="email"
            placeholder="ex. name@example.com"
            autocomplete="email"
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
            autocomplete="new-password"
            required
          />
        </label>

        <label class="field">
          <span class="field__label">Підтвердження пароля</span>
          <input
            v-model="form.password_confirm"
            class="field__input"
            type="password"
            name="password_confirm"
            placeholder="••••••••"
            autocomplete="new-password"
            required
          />
        </label>

        <p v-if="error" class="u-error">{{ error }}</p>

        <button type="submit" class="btn btn--primary btn--block" :disabled="loading">
          {{ loading ? 'Завантаження...' : 'Зареєструватися' }}
        </button>

        <p class="u-muted">
          Вже маєте акаунт? <RouterLink to="/login" class="u-link">Увійти</RouterLink>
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
const { register } = useAuth()

const form = ref({
  first_name: '',
  last_name: '',
  username: '',
  email: '',
  password: '',
  password_confirm: ''
})

const loading = ref(false)
const error = ref(null)

async function handleSubmit() {
  loading.value = true
  error.value = null

  // Validate password confirmation
  if (form.value.password !== form.value.password_confirm) {
    error.value = 'Паролі не співпадають'
    loading.value = false
    return
  }

  const result = await register(form.value)

  loading.value = false

  if (result.success) {
    router.push('/')
  } else {
    error.value = result.error
  }
}
</script>
