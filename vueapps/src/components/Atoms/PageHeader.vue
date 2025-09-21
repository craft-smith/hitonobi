<template>
  <div>
    <div class="mx-3 my-3">
      <h1 class="mb-2 font-weight-bold text-secondary">
        <slot name="header" />
      </h1>
      <p><slot name="annotation" /></p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'PageHeader',
};
</script>

<style scoped lang="scss">
.text-secondary {
  color: #444;
}
</style>
