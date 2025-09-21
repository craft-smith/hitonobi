<template>
  <v-card :color="color">
    <v-card-title class="text-h5">
      <v-icon color="primary" class="mr-2">{{ icon }}</v-icon>
      {{ title }}</v-card-title
    >
    <v-card-subtitle>{{ subTitle }}</v-card-subtitle>
    <v-card-text><slot name="text" /></v-card-text>

    <v-card-actions>
      <slot name="actions" />
    </v-card-actions>
  </v-card>
</template>

<script>
export default {
  name: 'SimpleCard',

  props: {
    color: {
      type: String,
      required: false,
    },
    icon: {
      type: String,
      required: false,
    },
    title: {
      type: String,
      required: true,
    },
    subTitle: {
      type: String,
      required: false,
    },
  },

  methods: {
    onClick(event) {
      this.$emit('click', event);
    },
  },
};
</script>
