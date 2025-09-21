<template>
  <v-dialog v-model="dialog" scrollable max-width="500">
    <v-card>
      <v-card-title>
        年度複製
        <v-spacer />
        <IconButton icon="mdi-close" @click="cancel" />
      </v-card-title>

      <v-card-text>
        <v-form ref="period_form">
          <v-container>
            <v-row>
              <v-col cols="12">
                <FormInputComponent
                  label="年度名称"
                  type="string"
                  v-model="periodName"
                  rules="required"
                />
              </v-col>
              <DatePicker v-model="periodStartDate" label="開始年月日" />

              <DatePicker v-model="periodEndDate" label="終了年月日" />

              <v-col cols="12">
                <v-select
                  label="評価頻度"
                  v-model="goalInterval"
                  item-text="label"
                  item-value="value"
                  :items="goalIntervalItems"
                  return-object
                  outlined
                />
              </v-col>
            </v-row>
            <v-row>
              <v-col>
                <Button @click="erntry_confirm" color="primary">複製</Button>
              </v-col>
            </v-row>
          </v-container>
        </v-form>

        <ConfirmDialog
          ref="confirm"
          title="年度情報複製"
          :message="confirmMessage"
          buttonMessage="OK"
          @confirm="copyPeriodInfo"
        >
        </ConfirmDialog>

        <DialogMessage ref="dialog" />
      </v-card-text>
    </v-card>
  </v-dialog>
</template>

<script>
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import config from '@/const.js';
import axios from 'axios';
import message from '@/message.js';
import moment from 'moment';
import { makeDateTimeStr, getSessionStorageItem } from '@/common.js';
export default {
  components: {
    ConfirmDialog,
  },
  data: () => ({
    dialog: false,
    picker: false,
    confirmMessage: null,
    entryFlg: false,
    resolve: null,
    reject: null,
    userInfo: {},

    goalIntervalItems: [
      {
        label: config.GOAL_INTERVAL_LABEL_1,
        value: config.GOAL_INTERVAL_VALUE_1,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_2,
        value: config.GOAL_INTERVAL_VALUE_2,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_3,
        value: config.GOAL_INTERVAL_VALUE_3,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_4,
        value: config.GOAL_INTERVAL_VALUE_4,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_5,
        value: config.GOAL_INTERVAL_VALUE_5,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_6,
        value: config.GOAL_INTERVAL_VALUE_6,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_7,
        value: config.GOAL_INTERVAL_VALUE_7,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_8,
        value: config.GOAL_INTERVAL_VALUE_8,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_9,
        value: config.GOAL_INTERVAL_VALUE_9,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_10,
        value: config.GOAL_INTERVAL_VALUE_10,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_11,
        value: config.GOAL_INTERVAL_VALUE_11,
      },
      {
        label: config.GOAL_INTERVAL_LABEL_12,
        value: config.GOAL_INTERVAL_VALUE_12,
      },
    ],

    periodId: null,
    organizationKey: null,
    periodName: '',
    periodStartDate: '',
    periodEndDate: '',
    goalInterval: { label: '', value: '' },
    periodStatus: null,

    periodIdCopyUse: '',
    periodEndDateCopyUse: '',

    createdAt: null,
    updateAt: null,
  }),
  methods: {
    open(periodIdCopyUse, periodEndDateCopyUse) {
      this.dialog = true;
      const userInfo = getSessionStorageItem();
      this.userInfo = userInfo;
      // セレクトボックス初期化
      this.goalInterval = { label: '', value: '' };

      this.periodIdCopyUse = periodIdCopyUse;
      this.periodEndDateCopyUse = periodEndDateCopyUse;

      return new Promise((resolve, reject) => {
        this.resolve = resolve;
        this.reject = reject;
      });
    },

    erntry_confirm() {
      // 入力チェック
      if (!this.$refs.period_form.validate()) {
        return;
      }

      // 日付入力チェック
      if (this.periodStartDate == null || !this.periodStartDate) {
        this.$refs.dialog.open(
          'info',
          '開始月年月日が選択されていません。開始年月日を選択して下さい。'
        );
        return;
      }
      if (this.periodEndDate == null || !this.periodEndDate) {
        this.$refs.dialog.open(
          'info',
          '終了年月日が選択されていません。終了年月日を選択して下さい。'
        );
        return;
      }

      // 日付開始チェック
      if (
        makeDateTimeStr('S', this.periodEndDateCopyUse) >=
        makeDateTimeStr('S', this.periodStartDate)
      ) {
        this.$refs.dialog.open(
          'info',
          '入力された開始年月日は、複製元の終了年月日より古いか、同じです。\n' +
            ' 複製元の終了年月日より未来の日付を入力してください。'
        );
        return;
      }

      // 日付From Toチェック
      if (
        makeDateTimeStr('S', this.periodStartDate) >
        makeDateTimeStr('E', this.periodEndDate)
      ) {
        this.$refs.dialog.open(
          'info',
          '開始年月日は終了年月日以前の日付を指定してください'
        );
        return;
      }

      // 評価頻度チェック
      if (this.goalInterval.value == null || !this.goalInterval.value) {
        this.$refs.dialog.open(
          'info',
          '評価頻度が選択されていません。評価頻度を選択して下さい。'
        );
        return;
      }

      // 日付差分チェック
      var startDate = new Date(this.periodStartDate);
      var endDate = new Date(this.periodEndDate);
      var y1 = startDate.getFullYear();
      var m1 = startDate.getMonth();
      var y2 = endDate.getFullYear();
      var m2 = endDate.getMonth();
      //var monthDiff = y2 * 12 + m2 - (y1 * 12 + m1);
      var monthDiff = (y2 - y1) * 12 + (m2 - m1) + 1;

      if (monthDiff > 12) {
        this.$refs.dialog.open(
          'info',
          '開始年月と終了年月の期間が1年を超えています。\n' +
            ' 開始・終了年月日は1年以内の期間で指定してください。'
        );
        return;
      }

      if (monthDiff < this.goalInterval.value) {
        this.$refs.dialog.open(
          'info',
          '開始年月と終了年月の期間が評価頻度と同じか小さいです。\n' +
            ' 開始・終了年月日または評価頻度の見直しをお願いします。'
        );
        return;
      }

      if (monthDiff % Number(this.goalInterval.value) != 0) {
        this.$refs.dialog.open(
          'info',
          '開始・終了年月の期間と評価頻度の関係が不正です(割り切れません)。\n' +
            ' 開始・終了年月日または評価頻度の見直しをお願いします。'
        );
        return;
      }

      // 確認ダイアログ表示
      this.confirmMessage =
        '[' + this.periodName + ']年度情報の複製処理を開始しますか？';
      this.$refs.confirm.open();
    },
    copyPeriodInfo() {
      // セッションチェック
      let userInfo = getSessionStorageItem();
      if (userInfo == null) {
        this.$refs.dialog.open(
          'error',
          message.MSG_ERROR_SESSION + message.MSG_ERROR_SESSION_DETAIL
        );
        this.loading = false;
        return;
      }
      // 年度複製処理
      this.copyPeriodInfoRequest();
    },
    copyPeriodInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 共通
      this.periodId =
        userInfo.ORGANIZATION_KEY + moment().format('YYYYMMDDHHmmss');
      this.createdAt = moment().format('YYYYMMDDHHmmss');

      //----- 目標作成状態チェック
      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/Organization/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          let userMakeStatus = response.data[0].GOAL_MAKE_STATUS;
          if (userMakeStatus == config.EXEC_RUN) {
            // ローディング画像終了
            this.loading = false;

            // 1:実行中の場合は処理終了
            this.$refs.dialog.open('info', message.MSG_BULK_PROGRAM_RUNNING);
            return;
          } else {
            //----- 年度一括複製リクエストPOST
            this.loading = true;
            axios
              .post(
                config.CONNECT_EVALUATIONS_URL +
                  '/Evaluations/manages/period/copy',
                {
                  SESSION_ID: userInfo.SESSION_ID,
                  SESSION_USER_ID: userInfo.USER_ID,
                  PERIOD_ID_COPY_USE: this.periodIdCopyUse,

                  PERIOD_ID: this.periodId,
                  ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
                  PERIOD_NAME: this.periodName,
                  PERIOD_START_DATE: this.periodStartDate.replaceAll('-', ''),
                  PERIOD_END_DATE: this.periodEndDate.replaceAll('-', ''),
                  GOAL_INTERVAL: this.goalInterval.value,

                  UPDATED_AT: this.createdAt,
                }
              )
              .then((response) => {
                // ローディング画像終了
                this.loading = false;

                let msgStr = '';
                if (response.status == 200) {
                  msgStr = message.MSG_INFO_BULK_COPY_PERIOD_COMPLETE;
                  this.$refs.dialog.open('info', msgStr);
                  this.$emit('editCopy');
                }
              })
              .catch((error) => {
                // ローディング画像終了
                this.loading = false;

                let errStr = '';
                if (error.status == 400) {
                  errStr = message.MSG_ERROR_SESSION_ERROR + error;
                  this.$refs.dialog.open('error', errStr);
                } else {
                  errStr = message.MSG_ERROR_SYTEM_ERROR + error;
                  this.$refs.dialog.open('error', errStr);
                }
              });
          }
        })
        .catch((error) => {
          // ローディング画像終了
          this.loading = false;

          let errStr = '';
          if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION_ERROR + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM_ERROR + error;
            this.$refs.dialog.open('error', errStr);
          }
        });
      this.resolve(true);
      this.dialog = false;
    },

    async regist() {
      this.dialog = false;
    },

    cancel() {
      this.dialog = false;
    },
  },
};
</script>
