<template>
  <v-btn
    :color="color"
    :outlined="outlined"
    :small="small"
    :to="to"
    :disabled="disabled"
    @click="onClick($event)"
  >
    <slot />
  </v-btn>
</template>

<script>
export default {
  name: 'Button',
  props: {
    color: {
      type: String,
      default: 'primary',
    },
    outlined: {
      type: Boolean,
      default: false,
    },
    small: {
      type: Boolean,
      default: false,
    },
    to: {
      type: [String, Object],
      required: false,
    },
    disabled: {
      type: Boolean,
      default: false,
    },
  },
  methods: {
    onClick(event) {
      this.$emit('click', event);
    },
  },
};
</script>

<style lang="sass" scoped>
.v-application .primary
  background-color: #E55513!important
  padding: 1.25rem 3rem
  border-radius: 1rem

.v-application .info
  background-color: #7fd02f!important
  padding: 1.25rem 3rem
  border-radius: 1rem

.v-application .danger
  background-color: #ff65a8!important
  color: #fff
  padding: 1.25rem 3rem
  border-radius: 1rem

.v-application .secondary
  background-color: #eee!important
  color: #333
  padding: 1.25rem 3rem
  border: none
  box-shadow: none
</style>
