<template>
  <div class="home-container">
    <div class="content p-4">
      <Card>
        <template #title> Welcome to FMMS </template>
        <template #content>
          <p class="m-0">
            Facility Management and Maintenance System helps you manage your facilities efficiently.
            Use the navigation menu above to access different features.
          </p>
          <CreateIncome />
        </template>
      </Card>
    </div>
  </div>
</template>

<script>
import { onMounted, ref, watch, computed } from 'vue';
import { useRouter } from 'vue-router';
import { useStore } from 'vuex';
import CreateBudget from '../components/CreateBudget.vue'
import CreateIncome from '../components/CreateSource.vue'
import Header from '../components/Header.vue'

export default {
  name: 'HomePage',
  components: {
    CreateBudget, // Register the component
    CreateIncome, // Register the component
    Header,
  },
  setup() {
    const store = useStore();
    const router = useRouter();
    const user = computed(() => store.getters.getUser);
    const visible = ref(false);
    
    onMounted(()=>{
    })
    watch(user, (newUser, oldUser)=>{
      console.log('user changed')
      console.log(newUser);
    },{deep: true})
    return {
      user,
    };
  }
};
</script>

<style lang="scss" scoped>
.home-container {
  background-color: var(--surface-ground);
}

.content {
  max-width: 1200px;
  margin: 0 auto;
}

/* PrimeVue utility classes */
.mb-4 {
  margin-bottom: 1.5rem;
}

.mr-2 {
  margin-right: 0.5rem;
}

.p-4 {
  padding: 1.5rem;
}

.m-0 {
  margin: 0;
}
</style>