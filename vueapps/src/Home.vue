<template>
  <v-app>
    <Sidebar :drawer="drawer" />

    <Header :drawer="drawer" @toggle="toggle" />

    <v-content class="main">
      <router-view />
    </v-content>
  </v-app>
</template>

<script>
import Header from '@/components/Templates/Header.vue';
import Sidebar from '@/components/Templates/Sidebar.vue';

export default {
  components: {
    Header,
    Sidebar,
  },

  data() {
    return {
      drawer: true,
      organizationName: '',
      userName: '',
    };
  },

  methods: {
    toggle() {
      this.drawer = !this.drawer;
    },
  },
};
</script>

<style scoped>
.main {
  background-color: #f9f2e8;
}
</style>
