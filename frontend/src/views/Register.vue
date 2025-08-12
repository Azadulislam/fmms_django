<template>
  <div class="register-container">
    <Card class="register-card">
      <template #title>
        <h2>Register</h2>
      </template>
      <template #content>
        <form @submit.prevent="handleRegister">
          <div class="field">
            <label for="name">Full Name</label>
            <InputText id="name" v-model="username" class="w-full" required />
          </div>
          <div class="field mt-3">
            <label for="email">Email</label>
            <InputText id="email" v-model="email" type="email" class="w-full" required />
          </div>
          <div class="field mt-3">
            <label for="password">Password</label>
            <Password id="password" v-model="password" toggleMask :feedback="true" class="w-full" required />
            <small>Password must be at least 8 characters long</small>
          </div>
          <div class="field mt-3">
            <label for="confirmPassword">Confirm Password</label>
            <Password id="confirmPassword" v-model="confirmPassword" toggleMask class="w-full" required />
          </div>
          <div class="flex justify-content-between mt-4">
            <Button label="Register" type="submit" class="p-button-primary" />
            <Button label="Back to Login" type="button" class="p-button-secondary" @click="goToLogin" />
          </div>
        </form>
      </template>
    </Card>
  </div>
</template>

<script>
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';

export default {
  name: 'RegisterPage',
  setup() {
    const username = ref('Azadul islam');
    const email = ref('azadkh@92558@gmail.com');
    const password = ref('@azad@1234$');
    const confirmPassword = ref('@azad@1234$');
    const router = useRouter();

    const handleRegister = () => {
      // Validate passwords match
      if (password.value !== confirmPassword.value) {
        alert('Passwords do not match!');
        return;
      }

      // Here you would typically call an API to register the user
      console.log('Registration attempt with:', { 
        username: username.value,
        email: email.value, 
        password: password.value 
      });
      const formData = {
        username: username.value,
        email: email.value, 
        password: password.value 
      }
      // For demo purposes, we'll simulate a successful registration
      // In a real app, you would send this data to your backend
      // alert('Registration successful! Please login.');
      axios.post("/auth/users/", formData).then(response => {
        console.log(response);
      })
      // Redirect to login after successful registration
      // router.push('/login');
    };

    const goToLogin = () => {
      router.push('/login');
    };

    return {
      username,
      email,
      password,
      confirmPassword,
      handleRegister,
      goToLogin
    };
  }
};
</script>

<style lang="scss" scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 2rem;
  background-color: var(--surface-ground);
}

.register-card {
  width: 100%;
  max-width: 30rem;
  box-shadow: 0 2px 1px -1px rgba(0, 0, 0, 0.2),
              0 1px 1px 0 rgba(0, 0, 0, 0.14),
              0 1px 3px 0 rgba(0, 0, 0, 0.12);
}

.field {
  margin-bottom: 1rem;
  
  label {
    display: block;
    margin-bottom: 0.5rem;
    font-weight: 500;
  }
  
  small {
    color: var(--text-color-secondary);
    font-size: 0.875rem;
  }
}
</style>