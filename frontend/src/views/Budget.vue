<template>
    <CreateBudget :visible="visible" @source-created="addSource" @update:visible="visible = $event"/>
    <div class="">
      <div class="content p-4 flex justify-between">
        <h1 class="text-2xl font-bold">Sources</h1>
        <Button label="Create Budget" @click="visible = true" />
      </div>
    </div>
    <DataTable :value="sources" :loading="loading" responsiveLayout="scroll">
      <Column field="name" header="Name" />
      <Column field="amount" header="Amount" />
      <Column field="year" header="Year" />
      <Column field="month" header="Month" />
      <Column field="status_detail.title" header="Status" :body="statusTemplate" />
      <Column field="created_at" header="Created At" />
      <Column field="updated_at" header="Updated At" />
      <Column header="Action">
        <template #body="slotProps">
          <!-- <Button label="Edit" class="p-button-text p-button-sm" @click="handleEdit(slotProps.data)" /> -->
          <Button label="Delete" class="p-button-text p-button-danger p-button-sm" @click="handleDelete(slotProps.data)" />
        </template>
      </Column>
    </DataTable>
  </template>
  
  <script setup>
  import { ref, onMounted } from 'vue'
  import axios from '../axios'
  import CreateBudget from '../components/CreateBudget.vue'
  const sources = ref([])
  const loading = ref(true)
  const visible = ref(false)
  
  const fetchSources = async () => {
    loading.value = true
    try {
      const res = await axios.get('/source/')
      sources.value = res.data
      console.log(sources.value)
    } catch (e) {
      console.error('Error fetching sources:', e)
      sources.value = []
    }
    loading.value = false
  }
  
  const addSource = (newSource) => {
    sources.value.unshift(newSource)
  }
  
  const statusTemplate = (row) => {
    console.log(row)
    // Adjust this if your status is an object or string
    return row.status_detail?.title || row.status_detail || '-'
  }
  
  const handleEdit = (row) => {
    // Implement edit logic here
    alert('Edit: ' + row.name)
  }
  
  const handleDelete = async (row) => {
    if (confirm(`Are you sure you want to delete source: ${row.name}?`)) {
      try {
        await axios.delete(`/source/${row.uid}/`)
        // Remove the deleted item from the sources list
        sources.value = sources.value.filter(source => source.id !== row.id)
      } catch (e) {
        alert('Failed to delete source!')
        console.error('Delete error:', e)
      }
    }
  }
  
  onMounted(fetchSources)
  </script>