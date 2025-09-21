<template>
  <v-avatar :size="size">
    <img :src="src" />
  </v-avatar>
</template>

<script>
export default {
  name: 'Avatar',

  props: {
    src: {
      type: String,
      required: true,
    },
    size: {
      type: Number,
      required: true,
    },
  },
};
</script>
