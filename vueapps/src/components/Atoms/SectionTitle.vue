<template>
  <div class="my-3">
    <h2 class="mb-2 font-weight-bold text-secondary text-left">
      {{ title }}
    </h2>
  </div>
</template>

<script>
export default {
  name: 'SectionTitle',

  props: {
    title: {
      type: String,
      required: true,
    },
  },
};
</script>

<style scoped lang="scss">
.text-secondary {
  color: #444;
}
</style>
