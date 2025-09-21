<template>
  <v-app-bar color="secondary" dark app dense flat>
    <v-app-bar-nav-icon @click="toggle()"></v-app-bar-nav-icon>
    <v-toolbar-title>{{ organizationName }}</v-toolbar-title>
    <v-spacer></v-spacer>
    <v-btn text>{{ userName }}</v-btn>
  </v-app-bar>
</template>

<script>
import { getSessionStorageItem } from '@/common.js';

export default {
  name: 'Header',
  props: {
    drawer: {
      type: Boolean,
      default: true,
    },
  },

  data() {
    return {
      organizationName: '',
      userName: '',
    };
  },

  created() {
    let userInfo = getSessionStorageItem();
    if (userInfo) {
      this.organizationName = userInfo.ORGANIZATION_NAME;
      this.userName = userInfo.USER_NAME;
    }
  },

  methods: {
    toggle() {
      this.$emit('toggle');
    },
  },
};
</script>
