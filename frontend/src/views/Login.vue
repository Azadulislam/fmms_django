<template>
  <div class="login-container">
    <Card class="login-card">
      <template #title>
        <h2>Login</h2>
      </template>
      <template #content>
        <form @submit.prevent="handleLogin">
          <div class="field">
            <label for="email">Email</label>
            <InputText id="email" v-model="username" type="text" class="w-full" required />
          </div>
          <div class="field mt-4">
            <label for="password">Password</label>
            <Password id="password" v-model="password" toggleMask class="w-full" required />
          </div>
          <div class="flex justify-content-between mt-4">
            <Button label="Login" type="submit" class="p-button-primary" />
            <Button label="Register" type="button" class="p-button-secondary" @click="goToRegister" />
          </div>
        </form>
      </template>
    </Card>
  </div>
  <Toast/>
</template>

<script>
import { ref } from 'vue';
import { useStore } from 'vuex';
import { useRouter } from 'vue-router';
import axios from '../axios';
import { useToast } from 'primevue/usetoast';
import Toast from 'primevue/toast';
export default {
  name: 'LoginPage',
  components:{
      Toast
  },
  setup() {
    const toast = useToast();
    const username = ref('');
    const password = ref('');
    const router = useRouter();
    const store = useStore();

    const handleLogin = async () => {
      // Here you would typically call an API to authenticate the user
      console.log('Login attempt with:', { username: username.value, password: password.value });
      const data = { username: username.value, password: password.value };
      await axios.post('/auth/jwt/create/', data).then((res) =>  {
        const token = res.data.access
        store.commit('setToken', token)
        axios.defaults.headers.common['Authorization'] = "Bearer " + token
        localStorage.setItem('access', token)
        localStorage.setItem('isAuthenticated', 'true');
        localStorage.setItem('refresh', res.data.refresh)
        toast.add({
            severity: 'success',
            summary: 'Success',
            detail: 'Logged in successful',
            life: 3000
        })
        setTimeout(() => {
          router.push('/home')
        }, 2000)
      }).catch( (error) => {
        toast.add({
            severity: 'error',
            summary: error.code,
            detail: error.response.data.detail,
            life: 3000
        })
      })
      // For demo purposes, we'll simulate a successful login
      // In a real app, you would validate credentials with your backend
      
      // Redirect to home page after successful login
    };

    const goToRegister = () => {
      router.push('/register');
    };

    return {
      username,
      password,
      handleLogin,
      goToRegister
    };
  }
};
</script>

<style lang="scss" scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 2rem;
  background-color: var(--surface-ground);
}

.login-card {
  width: 100%;
  max-width: 30rem;
  box-shadow: 0 2px 1px -1px rgba(0, 0, 0, 0.2),
              0 1px 1px 0 rgba(0, 0, 0, 0.14),
              0 1px 3px 0 rgba(0, 0, 0, 0.12);
}

.field {
  margin-bottom: 1.5rem;
  
  label {
    display: block;
    margin-bottom: 0.5rem;
    font-weight: 500;
  }
}
</style>