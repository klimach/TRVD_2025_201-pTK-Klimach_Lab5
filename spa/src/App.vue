<template>
  <div id="app-container">
    <TheNavbar />
    <RouterView />
    <TheFooter />
  </div>
</template>

<script setup>
import { RouterView } from 'vue-router'
import TheNavbar from '@/components/TheNavbar.vue'
import TheFooter from '@/components/TheFooter.vue'
</script>

<style>
/* Global styles are in assets/style.css */
#app-container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}
</style>
