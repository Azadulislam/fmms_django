import { createApp } from 'vue'
import PrimeVue from 'primevue/config'
import Aura from '@primeuix/themes/aura'
import 'primeicons/primeicons.css'
import './style.scss'
import App from './App.vue'
import store from './store'
import router from './router'

// import 'primevue/resources/themes/lara-light-indigo/theme.css' // or other themes
// import 'primevue/primevue.min.css'

// PrimeVue Components
import Menubar from 'primevue/menubar'
import Card from 'primevue/card'
import Button from 'primevue/button'
import InputText from 'primevue/inputtext'
import InputNumber from 'primevue/inputnumber'
import Password from 'primevue/password'
import ToastService from 'primevue/toastservice';
import Dialog from 'primevue/dialog';
import DataTable from 'primevue/datatable';
import Column from 'primevue/column';
import Ripple from 'primevue/ripple';
import Badge from 'primevue/badge';
import axios from 'axios'
const app = createApp(App)

app.use(store)
app.use(router)
// app.use(axios)
// Use PrimeVue with theme preset
app.use(PrimeVue, {
  theme: {
    preset: Aura
  },
  ripple: true, inputStyle: 'outlined', unstyled: false
})
app.use(ToastService);
// Use Vue Router

// Register PrimeVue Components
app.component('Menubar', Menubar)
app.component('Card', Card)
app.component('Button', Button)
app.component('InputText', InputText)
app.component('InputNumber', InputNumber)
app.component('Dialog', Dialog)
app.component('Password', Password)
app.component('DataTable', DataTable)
app.component('Column', Column)
app.component('Badge', Badge)
app.directive('ripple', Ripple)
app.mount('#app')
