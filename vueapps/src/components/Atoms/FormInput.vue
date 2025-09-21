<template>
  <v-text-field
    :label="label"
    v-model="innerValue"
    :rules="RULES(rules)"
    :counter="counter"
    :length="length"
    :type="type"
    :outlined="outlined"
    required
    dense
    :disabled="disabled"
  ></v-text-field>
</template>

<script>
export default {
  name: 'FormInputComponent',
  props: {
    label: {
      type: String,
      required: true,
    },
    value: {
      type: [String, Number],
      required: false,
    },
    rules: {
      type: String,
      required: false,
    },
    length: {
      type: Number,
      required: false,
    },
    counter: {
      type: Number,
      required: false,
    },
    type: {
      type: String,
      required: false,
    },
    disabled: {
      type: Boolean,
      require: false,
    },
    outlined: {
      type: Boolean,
      default: true,
    },
  },
  data() {
    return {
      innerValue: '',
    };
  },
  computed: {
    RULES: function () {
      return function (rule) {
        if (rule === 'organizationKeyRules') {
          return [
            (v) => !!v || '必須入力項目です',
            (v) => v.length >= 3 || '3文字以下の入力値です',
          ];
        }
        if (rule === 'required') {
          return [(v) => !!v || '必須入力項目です'];
        }
        if (rule === 'loginIdRules') {
          return [
            (v) => !!v || '必須入力項目です',
            (v) =>
              /.+@.+/.test(v) ||
              'ログイン名がメールアドレスの形式でありません。',
          ];
        }
        if (rule === 'passwordRules') {
          return [
            (v) => !!v || '必須入力項目です',
            (v) => v.length >= 8 || '8文字以下の入力値です',
          ];
        }
        if (rule === 'commentMinStringRules') {
          return [
            (v) => /^[0-9]/.test(v) || 'プラスの氣最小文字数は数値入力です。',
          ];
        } else {
          return;
        }
      };
    },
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
    this.innerValue = this.value;
  },
};
</script>
