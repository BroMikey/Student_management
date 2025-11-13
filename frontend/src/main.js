import { createApp } from 'vue'
import App from './App.vue' // 引入App.vue组件
import ElementPlus from 'element-plus' // 引入element-plus组件库
import 'element-plus/dist/index.css' // 引入element-plus组件库的css文件
import router from './router' // 引入router路由模块

const app = createApp(App)
app.use(ElementPlus)
app.use(router)
app.mount('#app')
