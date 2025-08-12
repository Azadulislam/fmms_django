<template>
    <Menubar :model="items" class="mb-4">
      <template #start>
        <img src="/vite.svg" height="40" class="mr-2" alt="logo" />
      </template>
      <template #item="{ item, props, root, hasSubmenu }">
      <router-link
        v-if="item.to"
        :to="item.to"
        v-ripple
        class="flex items-center"
        v-bind="props.action"
      >
        <i :class="item.icon" class="mr-2" />
        <span>{{ item.label }}</span>
        <Badge v-if="item.badge" :class="{ 'ml-auto': !root, 'ml-2': root }" :value="item.badge" />
        <span v-if="item.shortcut" class="ml-auto border border-surface rounded bg-emphasis text-muted-color text-xs p-1">{{ item.shortcut }}</span>
        <i v-if="hasSubmenu" :class="['pi pi-angle-down ml-auto', { 'pi-angle-down': root, 'pi-angle-right': !root }]" />
      </router-link>
      <a
        v-else-if="item.url"
        :href="item.url"
        v-ripple
        class="flex items-center"
        v-bind="props.action"
      >
        <i :class="item.icon" class="mr-2" />
        <span>{{ item.label }}</span>
        <Badge v-if="item.badge" :class="{ 'ml-auto': !root, 'ml-2': root }" :value="item.badge" />
        <span v-if="item.shortcut" class="ml-auto border border-surface rounded bg-emphasis text-muted-color text-xs p-1">{{ item.shortcut }}</span>
        <i v-if="hasSubmenu" :class="['pi pi-angle-down ml-auto', { 'pi-angle-down': root, 'pi-angle-right': !root }]" />
      </a>
      <span v-else class="flex items-center" v-bind="props.action">
        <i :class="item.icon" class="mr-2" />
        <span>{{ item.label }}</span>
        <Badge v-if="item.badge" :class="{ 'ml-auto': !root, 'ml-2': root }" :value="item.badge" />
        <span v-if="item.shortcut" class="ml-auto border border-surface rounded bg-emphasis text-muted-color text-xs p-1">{{ item.shortcut }}</span>
        <i v-if="hasSubmenu" :class="['pi pi-angle-down ml-auto', { 'pi-angle-down': root, 'pi-angle-right': !root }]" />
      </span>
    </template>
      <template #end>
        <Button icon="pi pi-user" :label="user?.username || 'Profile'" class="p-button-text" />
        <Button icon="pi pi-sign-out" label="Logout" class="p-button-text p-button-danger" @click="logout" />
      </template>
    </Menubar>
</template>
<script setup>
    import { ref, computed } from 'vue';
    import { useStore } from 'vuex';
    import { useRouter } from 'vue-router';

    const store = useStore();
    const router = useRouter();
    const user = computed(() => store.getters.getUser);
    const logout = () => {
      localStorage.setItem('isAuthenticated', 'false');
      localStorage.removeItem('token')
      store.commit('removeToken');
      router.push('/login');
    };
    const items = ref([
      {
        label: 'Home',
        icon: 'pi pi-home',
        to: '/'
      },
      {
        label: 'Source',
        icon: 'pi pi-building',
        items: [
          {
            label: 'View All',
            icon: 'pi pi-list',
            to: '/source'
            // command: () => router.push('/source')
          },
          {
            label: 'Add New',
            icon: 'pi pi-plus'
          }
        ]
      },
      {
        label: 'Budget',
        icon: 'pi pi-wrench',
        to: '/budget'
      },
      {
        label: 'Reports',
        icon: 'pi pi-chart-bar'
      }
    ]);
</script>