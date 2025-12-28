<template>
  <div class="card composer">
    <form @submit.prevent="handleSubmit">
      <div class="field">
        <textarea
          v-model="content"
          class="field__input"
          placeholder="Що нового?"
          rows="3"
          required
        ></textarea>
      </div>

      <div class="composer__row">
        <div class="file">
          <input
            ref="fileInput"
            type="file"
            class="file__input"
            id="image-upload"
            accept="image/*"
            @change="handleFileChange"
          />
          <label for="image-upload" class="btn file__label" aria-label="Додати зображення">
            <span class="material-symbols-outlined" aria-hidden="true">image</span>
          </label>
          <span v-if="selectedFile" class="file__name">{{ selectedFile.name }}</span>
        </div>

        <div class="composer__actions">
          <button type="submit" class="btn btn--primary" :disabled="loading">
            {{ loading ? 'Публікація...' : 'Опублікувати' }}
          </button>
        </div>
      </div>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { postsAPI } from '@/services/api'

const emit = defineEmits(['posted'])

const content = ref('')
const selectedFile = ref(null)
const fileInput = ref(null)
const loading = ref(false)

function handleFileChange(event) {
  const file = event.target.files[0]
  if (file) {
    selectedFile.value = file
  }
}

async function handleSubmit() {
  loading.value = true

  try {
    if (selectedFile.value) {
      const formData = new FormData()
      formData.append('content', content.value)
      formData.append('image', selectedFile.value)
      await postsAPI.createWithImage(formData)
    } else {
      await postsAPI.create({ content: content.value })
    }

    content.value = ''
    selectedFile.value = null
    if (fileInput.value) {
      fileInput.value.value = ''
    }

    emit('posted')
  } catch (error) {
    console.error('Failed to create post:', error)
    alert('Помилка при створенні поста')
  } finally {
    loading.value = false
  }
}
</script>
