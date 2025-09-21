import Vue from 'vue';
import App from './App.vue';
import router from './router';
import vuetify from './plugins/vuetify';
import '@fortawesome/fontawesome-free/css/all.css';
import Components from './plugins/global-components';
import VueSwal from 'vue-swal';

Vue.use(Components);
Vue.use(VueSwal);
Vue.config.productionTip = false;

new Vue({
  router,
  vuetify,
  render: (h) => h(App),
}).$mount('#app');
