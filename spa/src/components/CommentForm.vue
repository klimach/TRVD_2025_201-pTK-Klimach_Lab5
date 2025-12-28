<template>
  <form class="comment-form" @submit.prevent="handleSubmit">
    <div class="field">
      <textarea
        v-model="content"
        class="field__input"
        placeholder="Напишіть коментар..."
        rows="2"
        required
      ></textarea>
    </div>

    <div class="comment-form__actions">
      <button v-if="parentId" type="button" class="btn" @click="emit('cancel')">
        Скасувати
      </button>
      <button type="submit" class="btn btn--primary" :disabled="loading">
        {{ loading ? 'Надсилання...' : 'Коментувати' }}
      </button>
    </div>
  </form>
</template>

<script setup>
import { ref } from 'vue'
import { commentsAPI } from '@/services/api'

const props = defineProps({
  postId: {
    type: Number,
    required: true
  },
  parentId: {
    type: Number,
    default: null
  }
})

const emit = defineEmits(['posted', 'cancel'])

const content = ref('')
const loading = ref(false)

async function handleSubmit() {
  loading.value = true

  try {
    await commentsAPI.create(props.postId, {
      content: content.value,
      parent_id: props.parentId
    })

    content.value = ''
    emit('posted')
  } catch (error) {
    console.error('Failed to create comment:', error)
    alert('Помилка при створенні коментаря')
  } finally {
    loading.value = false
  }
}
</script>
