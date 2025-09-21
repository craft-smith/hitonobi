<template>
  <p class="text-right mx-2 mb-0">
    © {{ nowYear }} WORKid All Rights Reserved.
  </p>
</template>

<script>
export default {
  name: 'Footer',
  data() {
    return {
      nowYear: new Date().getFullYear(),
    };
  },
};
</script>

<style lang="sass" scoped>
.v-footer
  display: initial
  p
    font-size: .75rem
.v-footer--fixed
    position: relative
</style>
