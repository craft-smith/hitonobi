<template>
  <v-col cols="5" sm="6" md="4">
    <v-menu
      v-model="picker"
      :close-on-content-click="false"
      :nudge-right="40"
      transition="scale-transition"
      offset-y
      min-width="auto"
    >
      <template v-slot:activator="{ on, attrs }">
        <v-text-field
          v-model="innerValue"
          :label="label"
          prepend-icon="mdi-calendar"
          :disabled="disabled"
          v-bind="attrs"
          v-on="on"
        ></v-text-field>
      </template>
      <v-date-picker
        v-model="innerValue"
        type="month"
        @input="picker = false"
      ></v-date-picker>
    </v-menu>
  </v-col>
</template>

<script>
export default {
  name: 'MonthPicker',
  props: {
    value: {
      type: String,
      required: false,
    },
    label: {
      type: String,
      required: true,
    },
    disabled: {
      type: String,
      required: true,
    },
  },
  data() {
    return {
      innerValue: '',
      picker: false,
    };
  },

  watch: {
    innerValue(newValue) {
      this.$emit('input', newValue);
    },
    value(newValue) {
      this.innerValue = newValue;
    },
  },

  created() {
    if (this.value) {
      this.innerValue = this.value;
    }
  },
};
</script>
