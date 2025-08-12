<template>
    <Toast />
    <Dialog v-model:visible="dialogVisible" modal header="Create Source" :style="{ width: '25rem' }">
        <span class="text-surface-500 dark:text-surface-400 block mb-8">Add new source</span>
        <div class="flex items-center gap-4 mb-4">
            <label for="username" class="font-semibold w-24">Name</label>
            <InputText id="name" class="flex-auto" v-model="source.name" autocomplete="off" />
        </div>
        <div class="flex items-center gap-4 mb-4">
            <label for="amount" class="font-semibold w-24">Amount</label>
            <InputNumber id="amount" class="flex-auto" v-model="source.amount" autocomplete="off" />
        </div>
        <div class="flex items-center gap-4 mb-4">
            <label for="year" class="font-semibold w-24">Year</label>
            <!-- year not price`` -->
            <InputNumber id="year" class="flex-auto" v-model="source.year" :useGrouping="false" autocomplete="off" /> 
        </div>
        <div class="flex items-center gap-4 mb-4">
            <label for="month" class="font-semibold w-24">Month</label>
            <InputNumber id="month" class="flex-auto" v-model="source.month" :useGrouping="false" autocomplete="off" />
        </div>
        <div class="flex items-center gap-4 mb-4">
            <label for="status" class="font-semibold w-24">Status</label>
            <div class="flex flex-col gap-2">
                <RadioButtonGroup name="status" v-model="source.status" class="flex flex-wrap gap-4">
                    <div class="flex items-center gap-2" v-for="status, index in statuses" :value="status.id" :key="status.id">
                        <RadioButton :inputId="status.title" :value="status.id"/>
                        <label :for="status.title">{{ status.title }}</label>
                    </div>
                </RadioButtonGroup>
            </div>
        </div>
        <div class="flex justify-end gap-2">
            <Button type="button" label="Cancel" severity="secondary" @click="closeModal"></Button>
            <Button type="button" label="Save" @click="saveSource"></Button>
        </div>
    </Dialog>
</template>
<script setup>
    import {ref, watch, onMounted} from 'vue'
    import { STATUS_CHOICES } from '../../../backend/fmms/static/constants/status_choices'
    import { useToast } from 'primevue/usetoast'
    import RadioButtonGroup from 'primevue/radiobuttongroup'
    import RadioButton from 'primevue/radiobutton'
    import axiosInstance from '../axios'
    import Toast from 'primevue/toast'
    const toast = useToast()
    const emit = defineEmits(['update:visible', 'source-created'])
    const statuses = ref(STATUS_CHOICES);
    const dialogVisible = ref(false)
    const source = ref({
        name: 'DBBL',
        amount: 10000,
        year: 2025,
        month: 6,
        status: 6
    })
    const props = defineProps({
        visible: {
            type: Boolean,
            default: false
        }
    })
    // Watch for changes in the visible prop
    watch(() => props.visible, (newValue) => {
        dialogVisible.value = newValue
    })
    onMounted(() => {
        dialogVisible.value = props.visible
    })
    // Watch for changes in dialogVisible and emit to parent
    watch(dialogVisible, (newValue) => {
        emit('update:visible', newValue)
    })
    const closeModal = () => {
        dialogVisible.value = false
    }
    
    const saveSource = async () => {
        try {
            const response = await axiosInstance.post('source/', {
                name: source.value.name,
                year: source.value.year,
                month: source.value.month,
                amount: source.value.amount,
                status: source.value.status
            })
            
            toast.add({
                severity: 'success',
                summary: 'Success',
                detail: 'Source created successfully',
                life: 3000
            })
            emit('source-created', response.data) // Pass new source to parent
            console.log('Source saved:', response.data)
            closeModal()
            
            // Reset form
            source.value = {
                name: 'DBBL',
                amount: 10000,
                year: 2025,
                month: 6,
                status: 6
            }
            
        } catch (error) {
            console.error('Error saving source:', error)
            toast.add({
                severity: 'error',
                summary: 'Error',
                detail: error.message,
                life: 3000
            })
        }
    }
</script>