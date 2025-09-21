<template>
  <p class="mb-0">
    <v-chip class="ma-2" :color="color" label :text-color="textColor" small>
      <v-icon left> {{ icon }} </v-icon>
      {{ lavel }}
    </v-chip>
    <slot />
  </p>
</template>

<script>
export default {
  name: 'Chip',
  props: {
    icon: {
      type: String,
      required: true,
    },
    color: {
      type: String,
      required: false,
      default: '#e55513',
    },
    textColor: {
      type: String,
      required: false,
      default: 'white',
    },
    lavel: {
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
