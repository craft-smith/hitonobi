<template>
  <div class="container">
    <vue-loading
      type="spin"
      color="#333"
      :size="{ width: '50px', height: '50px' }"
      v-show="loading"
    ></vue-loading>
  </div>
</template>

<script>
import { VueLoading } from 'vue-loading-template';
export default {
  name: 'Loader',
  components: {
    VueLoading,
  },
  props: {
    loading: {
      type: Boolean,
      required: true,
    },
  },
};
</script>
