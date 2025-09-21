<template>
  <span>{{ label }}</span>
</template>

<script>
import { convertDateFormat } from '@/utils/day.js';

export default {
  name: 'YearMonthDay',

  props: {
    value: {
      type: [String, Number, Date],
      default: new Date(),
    },
    format: {
      type: [String],
      default: 'YYYY年MM月DD日',
    },
  },

  computed: {
    label() {
      return convertDateFormat(this.value, this.format);
    },
  },
};
</script>
