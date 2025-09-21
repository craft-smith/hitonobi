<template>
  <v-row class="text-center">
    <v-col>
      <v-img
        v-if="imagePath"
        class="my-3"
        :src="require(`../../assets/${imagePath}`)"
        contain
        :height="size"
      />
      <h2 class="mb-3">{{ title }}</h2>
      <slot />
    </v-col>
  </v-row>
</template>

<script>
export default {
  name: 'EmptyState',
  props: {
    imagePath: {
      type: String,
      required: false,
    },
    title: {
      type: String,
      required: false,
    },
    size: {
      type: String,
      required: false,
    },
  },
};
</script>

<style scoped>
h2,
p {
  color: #999;
}
</style>
