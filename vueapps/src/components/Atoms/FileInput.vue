<template>
  <v-row>
    <v-col cols="12" md="6">
      <v-file-input
        :v-model="innerValue"
        :accept="accept"
        :label="label"
        :prepend-icon="prependIcon"
        @change="onClick($event)"
      ></v-file-input>
    </v-col>

    <v-col cols="12" md="6">
      <h4 class="mb-2">プレビュー</h4>
      <img
        v-if="uploadImageUrl"
        :src="uploadImageUrl"
        id="MyImgPrev"
        class="image-area"
      />
      <div v-else class="image-area" />
    </v-col>
  </v-row>
</template>

<script>
export default {
  name: 'FileInput',
  props: {
    value: {
      type: String,
      required: false,
    },
    accept: {
      type: String,
      required: true,
    },
    label: {
      type: String,
      required: false,
    },
    prependIcon: {
      type: String,
      required: false,
    },
    uploadImageUrl: {
      type: String,
      required: false,
    },
  },
  data() {
    return {
      innerValue: '',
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

  methods: {
    onClick(event) {
      this.$emit('change', event);
    },
  },
};
</script>

<style scoped>
.image-area {
  height: 200px;
  width: 200px;
  background: #eee;
  border: 3px dotted #ccc;
  border-radius: 50%;
}
</style>
