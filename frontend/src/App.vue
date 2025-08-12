<script setup>
// We'll keep the script empty for now as the router will handle the components
import { ref, computed, onBeforeMount, onMounted } from 'vue'
import { useStore } from 'vuex'
import axios from 'axios'
import Header from './components/Header.vue'
// Vuex store
const store = useStore()

onBeforeMount(() => {
  store.commit('initializeApp')
})
onMounted(()=>{
  if(store.state.isAuthenticated == true){
    store.dispatch('fetchUser')
  }
})
</script>

<template>
  <div class="app-container">
    <Header />
    <router-view />
  </div>
</template>

<style lang="scss">
.app-container {
  background-color: var(--surface-ground);
}
</style>
