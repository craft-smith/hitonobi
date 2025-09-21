<template>
  <v-dialog v-model="dialog" scrollable max-width="500">
    <v-card>
      <v-card-title>
        評価記号編集
        <v-spacer />
        <IconButton icon="mdi-close" @click="cancel" />
      </v-card-title>

      <v-card-text>
        <v-form ref="staff_form">
          <v-container>
            <v-row>
              <v-col cols="6">
                <FormInputComponent
                  label="評価記号"
                  type="string"
                  v-model="editData.SYMBOL"
                  rules="required"
                  :counter="20"
                />
              </v-col>

              <v-col cols="6">
                <FormInputComponent
                  label="ポイント"
                  type="string"
                  v-model="editData.POINT"
                  rules="required"
                  :counter="20"
                />
              </v-col>

              <v-col cols="12">
                <FormInputComponent
                  label="凡例"
                  type="string"
                  v-model="editData.EXAMPLE"
                  rules="required"
                  :counter="20"
                />
              </v-col>

              <v-col cols="12">
                <v-select
                  label="使用状態"
                  v-model="editData.IS_ACTIVE"
                  item-text="label"
                  item-value="value"
                  :items="isActiveLabels"
                  outlined
                />
              </v-col>
            </v-row>
            <v-row>
              <v-col>
                <Button @click="regist" color="primary">登録</Button>
              </v-col>
              <v-col>
                <Button color="danger">削除</Button>
              </v-col>
            </v-row>
          </v-container>
        </v-form>
      </v-card-text>
    </v-card>
  </v-dialog>
</template>

<script>
export default {
  data: () => ({
    dialog: false,

    editData: {
      ID: null,
      GRADE_NAME: '',
      USER_RANK: '',
      IS_ACTIVE: true,
    },

    userRankLabels: [
      { label: 'TOP', value: 'TOP' },
      { label: 'Manager', value: 'M' },
      { label: 'Senior', value: 'S' },
      { label: 'Junior', value: 'J' },
      { label: 'Entry', value: 'E' },
    ],

    isActiveLabels: [
      { label: '使用中', value: true },
      { label: '使用停止', value: false },
    ],
  }),

  methods: {
    open(item) {
      this.dialog = true;

      this.editData = {};

      if (item) this.editData = item;
    },

    cancel() {
      this.dialog = false;
    },

    async regist() {
      this.dialog = false;
    },
  },
};
</script>
