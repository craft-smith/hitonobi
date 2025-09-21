<template>
  <v-dialog v-model="dialog" scrollable max-width="500">
    <v-card>
      <v-card-title>
        総合目標編集
        <v-spacer />
        <IconButton icon="mdi-close" @click="cancel" />
      </v-card-title>

      <v-card-text>
        <v-form ref="staff_form">
          <v-container>
            <v-row>
              <v-col cols="6">
                <FormInputComponent
                  label="表示順"
                  type="number"
                  v-model="editData.ORDER"
                  rules="required"
                />
              </v-col>

              <v-col cols="12">
                <FormInputComponent
                  label="総合目標"
                  type="string"
                  v-model="editData.TOTAL_TARGET"
                  rules="required"
                  :counter="20"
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
    editData: {},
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
