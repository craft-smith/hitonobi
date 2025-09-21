<template>
  <v-dialog v-model="dialog" scrollable max-width="500">
    <v-card>
      <v-card-title>
        年度編集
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
                  v-bind:disabled="!isEdit && !isPeriodUpdate"
                />
              </v-col>
              <v-col
                v-if="isEdit || isPeriodUpdate"
                cols="12"
                class="pt-0 pb-0 pl-0 pr-0 mt-n9"
              >
                <DatePicker
                  v-model="periodStartDate"
                  label="開始年月日"
                  type="month"
                />
              </v-col>
              <v-col
                v-if="isEdit || isPeriodUpdate"
                cols="12"
                class="pt-0 pb-0 pl-0 pr-0 mt-n6 mb-n2"
              >
                <DatePicker
                  v-model="periodEndDate"
                  label="終了年月日"
                  type="month"
                />
              </v-col>
              <v-col
                v-if="!isEdit && !isPeriodUpdate"
                cols="12"
                class="pt-0 pb-3 pl-5 pr-0 mt-n4"
              >
                <small>開始年月日：</small>
                <h2 style="padding: 0px 0px 0px 0px">
                  {{ periodStartDate }}
                </h2>
              </v-col>
              <v-col
                v-if="!isEdit && !isPeriodUpdate"
                cols="12"
                class="pt-0 pb-5 pl-5 pr-0"
              >
                <small>終了年月日：</small>
                <h2 style="padding: 0px 0px 0px 0px">
                  {{ periodEndDate }}
                </h2>
              </v-col>
              <v-col cols="12" class="pt-2 pb-0 pl-3 pr-3">
                <v-select
                  label="評価頻度"
                  v-model="goalInterval"
                  item-text="label"
                  item-value="value"
                  :items="goalIntervalItems"
                  return-object
                  outlined
                  v-bind:disabled="!isEdit && !isPeriodUpdate"
                />
              </v-col>
            </v-row>
            <v-row class="pb-4">
              <v-col cols="9" class="pt-0 pb-0 pl-2 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <b>＜ 評価記号 ＞</b>
                </p>
              </v-col>
              <v-col
                v-if="isShowExample1"
                cols="9"
                class="pt-0 pb-0 pl-4 pr-0 mt-n3"
              >
                <p style="padding: 0px 0px 0px 0px">
                  {{ actExample1 }}
                </p>
              </v-col>
              <v-col
                v-if="isShowExample2"
                cols="9"
                class="pt-0 pb-0 pl-4 pr-0 mt-n3"
              >
                <p style="padding: 0px 0px 0px 0px">
                  {{ actExample2 }}
                </p>
              </v-col>
              <v-col
                v-if="isShowExample3"
                cols="9"
                class="pt-0 pb-0 pl-4 pr-0 mt-n3"
              >
                <p style="padding: 0px 0px 0px 0px">
                  {{ actExample3 }}
                </p>
              </v-col>
              <v-col
                v-if="isShowExample4"
                cols="9"
                class="pt-0 pb-0 pl-4 pr-0 mt-n3"
              >
                <p style="padding: 0px 0px 0px 0px">
                  {{ actExample4 }}
                </p>
              </v-col>
              <v-col
                v-if="isShowExample5"
                cols="9"
                class="pt-0 pb-0 pl-4 pr-0 mt-n3"
              >
                <p style="padding: 0px 0px 0px 0px">
                  {{ actExample5 }}
                </p>
              </v-col>
            </v-row>
            <v-row v-if="isShowActionElement">
              <v-col cols="9" class="pt-0 pb-0 pl-2 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <b>＜ 行動要素 ＞</b>
                </p>
              </v-col>
            </v-row>
            <v-row v-if="isShowActionElement" class="pb-5">
              <v-col class="pt-0 pb-0 pl-0 pr-0 mt-n5 border:none">
                <v-list disabled dense class="pt-0">
                  <v-list-item
                    v-for="(item, i) in items"
                    :key="i"
                    class="pt-0 pl-4 pr-0 mb-n4"
                    ><v-list-item-title
                      class="grey--text text--darken-2"
                      v-text="item.ACT_EMT_NAME"
                    ></v-list-item-title
                  ></v-list-item>
                </v-list>
              </v-col>
            </v-row>
            <v-row>
              <v-col v-if="isEdit">
                <Button @click="erntry_confirm" color="primary">登録</Button>
              </v-col>
              <v-col v-if="isPeriodUpdate">
                <Button @click="erntry_confirm" color="primary"
                  >年度情報更新</Button
                >
              </v-col>
              <v-col v-if="isEvalStart">
                <Button @click="eval_start_confirm" color="info"
                  >評価開始</Button
                >
              </v-col>
              <v-col v-if="isEvalEnd">
                <Button v-if="isEvalEnd" @click="eval_end_confirm" color="info"
                  >評価終了</Button
                >
              </v-col>
              <v-col v-if="isEvalSendBack">
                <Button
                  v-if="isEvalSendBack"
                  @click="eval_send_back"
                  color="info"
                  >評価修正</Button
                >
              </v-col>
            </v-row>
          </v-container>
        </v-form>

        <Loader :loading="loading" />

        <ConfirmDialog
          ref="confirm"
          title="年度情報編集"
          :message="confirmMessage"
          buttonMessage="OK"
          @confirm="editPeriodInfo"
        >
        </ConfirmDialog>

        <DialogMessage ref="dialog" />
      </v-card-text>
    </v-card>
  </v-dialog>
</template>

<script>
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import config from '../../../const.js';
import axios from 'axios';
import message from '../../../message.js';
import moment from 'moment';
import { makeDateTimeStr, getSessionStorageItem } from '@/common.js';
export default {
  components: {
    ConfirmDialog,
  },
  data: () => ({
    loading: false,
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

    periodNameInit: '',
    periodStartDateInit: '',
    periodEndDateInit: '',
    goalIntervalInit: '',

    goalInterval: { label: '', value: '' },
    periodStatus: null,
    symbolMark1: '',
    symbolMark2: '',
    symbolMark3: '',
    symbolMark4: '',
    symbolMark5: '',
    symbolPoint1: 0,
    symbolPoint2: 0,
    symbolPoint3: 0,
    symbolPoint4: 0,
    symbolPoint5: 0,
    symbolExample1: '',
    symbolExample2: '',
    symbolExample3: '',
    symbolExample4: '',
    symbolExample5: '',
    symbolExpiration1: '',
    symbolExpiration2: '',
    symbolExpiration3: '',
    symbolExpiration4: '',
    symbolExpiration5: '',
    createdAt: null,
    updateAt: null,
    isEdit: false,
    isEvalStart: false,
    isEvalEnd: false,
    isEvalSendBack: false,
    isPeriodUpdate: false,
    actExample1: '',
    actExample2: '',
    actExample3: '',
    actExample4: '',
    actExample5: '',
    isShowExample1: false,
    isShowExample2: false,
    isShowExample3: false,
    isShowExample4: false,
    isShowExample5: false,

    items: [],
    headers: [
      {
        text: '行動要素名',
        align: 'left',
        value: 'ACT_EMT_NAME',
      },
    ],
    isShowActionElement: false,
  }),
  methods: {
    open(item) {
      this.dialog = true;
      const userInfo = getSessionStorageItem();
      this.userInfo = userInfo;
      // セレクトボックス初期化
      this.goalInterval = { label: '', value: '' };

      this.isEdit = false;
      this.isEvalStart = false;
      this.isEvalEnd = false;
      this.isShowActionElement = false;
      this.isPeriodUpdate = false;

      if (item == null) {
        this.entryFlg = true;
        this.periodId = null;
        this.organizationKey = null;
        this.periodName = null;
        this.periodStartDate = null;
        this.periodEndDate = null;
        this.goalInterval = { label: '', value: '' };

        this.periodNameInit = null;
        this.periodStartDateInit = null;
        this.periodEndDateInit = null;
        this.goalIntervalInit = '';

        this.periodStatus = config.PERIOD_STATUS_BEFORE_GOAL;
        this.createdAt = null;
        this.updateAt = null;
        this.isEdit = true;
        // 評価記号取得
        this.getSymbol();
      } else {
        this.entryFlg = false;
        this.periodId = item.PERIOD_ID;
        this.organizationKey = item.ORGANIZATION_KEY;
        this.periodName = item.PERIOD_NAME;
        this.periodStartDate = item.PERIOD_START_DATE.replaceAll('/', '-');
        this.periodEndDate = item.PERIOD_END_DATE.replaceAll('/', '-');
        this.goalInterval.value = item.GOAL_INTERVAL;

        this.periodNameInit = item.PERIOD_NAME;
        this.periodStartDateInit = item.PERIOD_START_DATE.replaceAll('/', '-');
        this.periodEndDateInit = item.PERIOD_END_DATE.replaceAll('/', '-');
        this.goalIntervalInit = item.GOAL_INTERVAL;

        this.periodStatus = item.PERIOD_STATUS;

        this.symbolMark1 = item.SYMBOL_MARK_1;
        this.symbolMark2 = item.SYMBOL_MARK_2;
        this.symbolMark3 = item.SYMBOL_MARK_3;
        this.symbolMark4 = item.SYMBOL_MARK_4;
        this.symbolMark5 = item.SYMBOL_MARK_5;

        this.symbolPoint1 = Number(item.SYMBOL_POINT_1);
        this.symbolPoint2 = Number(item.SYMBOL_POINT_2);
        this.symbolPoint3 = Number(item.SYMBOL_POINT_3);
        this.symbolPoint4 = Number(item.SYMBOL_POINT_4);
        this.symbolPoint5 = Number(item.SYMBOL_POINT_5);

        this.symbolExample1 = item.SYMBOL_EXAMPLE_1;
        this.symbolExample2 = item.SYMBOL_EXAMPLE_2;
        this.symbolExample3 = item.SYMBOL_EXAMPLE_3;
        this.symbolExample4 = item.SYMBOL_EXAMPLE_4;
        this.symbolExample5 = item.SYMBOL_EXAMPLE_5;

        this.symbolExpiration1 = item.SYMBOL_EXPIRATION_1;
        this.symbolExpiration2 = item.SYMBOL_EXPIRATION_2;
        this.symbolExpiration3 = item.SYMBOL_EXPIRATION_3;
        this.symbolExpiration4 = item.SYMBOL_EXPIRATION_4;
        this.symbolExpiration5 = item.SYMBOL_EXPIRATION_5;

        this.createdAt = item.CREATED_AT;
        this.updateAt = item.UPDATED_AT;

        // 評価記号凡例作成
        this.makeSymbolExample();
        // 評価情報取得
        this.getEvaluation();
      }

      return new Promise((resolve, reject) => {
        this.resolve = resolve;
        this.reject = reject;
      });
    },
    makeSymbolExample() {
      // 凡例作成
      this.actExample1 = '';
      this.actExample2 = '';
      this.actExample3 = '';
      this.actExample4 = '';
      this.actExample5 = '';
      this.isShowExample1 = false;
      this.isShowExample2 = false;
      this.isShowExample3 = false;
      this.isShowExample4 = false;
      this.isShowExample5 = false;

      if (this.symbolExpiration1 == config.USE_IN) {
        this.actExample1 =
          this.symbolMark1 +
          ' (' +
          this.symbolExample1 +
          ') = ' +
          this.symbolPoint1 +
          '点 ';
        this.isShowExample1 = true;
      }
      if (this.symbolExpiration2 == config.USE_IN) {
        this.actExample2 =
          this.symbolMark2 +
          ' (' +
          this.symbolExample2 +
          ') = ' +
          this.symbolPoint2 +
          '点 ';
        this.isShowExample2 = true;
      }
      if (this.symbolExpiration3 == config.USE_IN) {
        this.actExample3 =
          this.symbolMark3 +
          ' (' +
          this.symbolExample3 +
          ') = ' +
          this.symbolPoint3 +
          '点 ';
        this.isShowExample3 = true;
      }
      if (this.symbolExpiration4 == config.USE_IN) {
        this.actExample4 =
          this.symbolMark4 +
          ' (' +
          this.symbolExample4 +
          ') = ' +
          this.symbolPoint4 +
          '点 ';
        this.isShowExample4 = true;
      }
      if (this.symbolExpiration5 == config.USE_IN) {
        this.actExample5 =
          this.symbolMark5 +
          ' (' +
          this.symbolExample5 +
          ') = ' +
          this.symbolPoint5 +
          '点 ';
        this.isShowExample5 = true;
      }
    },
    async getEvaluation() {
      this.loading = true;
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/evaluation/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.periodId
        )
        .then((response) => {
          // 年度データ取得
          if (response.data.length == 0) {
            // 評価情報が存在しない場合、活性
            this.isEdit = true;
            this.isEvalStart = false;
            this.isEvalEnd = false;
            this.isEvalSendBack = false;

            this.isPeriodUpdate = false;
          } else {
            // 評価情報が存在する場合、非活性
            this.isEdit = false;
            this.isEvalStart = false;
            this.isEvalEnd = false;
            this.isEvalSendBack = false;

            this.isPeriodUpdate = false;

            if (this.periodStatus == config.PERIOD_STATUS_MAKE_GOAL) {
              // 1:目標作成
              //this.isEvalStart = true;
              this.isEvalStart = false;
              this.isPeriodUpdate = true;
            } else if (this.periodStatus == config.PERIOD_STATUS_EVAL_DURING) {
              // 2:評価中
              //this.isEvalEnd = true;
              this.isEvalEnd = false;
            } else if (
              this.periodStatus == config.PERIOD_STATUS_EVAL_COMPLETE
            ) {
              // 3:評価完了
              //this.isEvalSendBack = true;
              this.isEvalSendBack = false;
            }

            // 行動要素一覧表示制御
            this.items = [];
            const items = response.data;
            for (var i = 0; i < items.length; i++) {
              if (
                !this.isShowActionElement &&
                Number(items[i].HUMAN_POWER_RATE) > 0
              ) {
                // 行動要素一覧表示
                this.isShowActionElement = true;
              }
              // 行動要素1追加
              this.pushEntryActionElement(
                items[i].ACT_EMT_1_ID,
                items[i].ACT_EMT_1_NAME
              );
              // 行動要素2追加
              this.pushEntryActionElement(
                items[i].ACT_EMT_2_ID,
                items[i].ACT_EMT_2_NAME
              );
              // 行動要素3追加
              this.pushEntryActionElement(
                items[i].ACT_EMT_3_ID,
                items[i].ACT_EMT_3_NAME
              );
              // 行動要素4追加
              this.pushEntryActionElement(
                items[i].ACT_EMT_4_ID,
                items[i].ACT_EMT_4_NAME
              );
              // 行動要素5追加
              this.pushEntryActionElement(
                items[i].ACT_EMT_5_ID,
                items[i].ACT_EMT_5_NAME
              );
            }
          }
        })
        .catch((error) => {
          let errStr = '';
          if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM + error;
            this.$refs.dialog.open('error', errStr);
          }
        })
        .finally(() => {
          // ローディング画像終了
          this.loading = false;
        });
    },
    pushEntryActionElement(actEmtId, actEmtName) {
      if (actEmtId != config.GOAL_EMPTY_STRING) {
        // 行動要素IDが「入力なし」の場合は、要素を追加しない
        if (
          this.items.find(({ ACT_EMT_ID }) => ACT_EMT_ID == actEmtId) ==
          undefined
        ) {
          // 行動要素が追加されていない場合のみ要素を追加
          var actEmt = {
            ACT_EMT_ID: actEmtId,
            ACT_EMT_NAME: actEmtName,
          };
          this.items.push(actEmt);
        }
      }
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

      // 年度情報更新チェック
      if (this.isPeriodUpdate) {
        if (
          this.periodName == this.periodNameInit &&
          this.periodStartDate == this.periodStartDateInit &&
          this.periodEndDate == this.periodEndDateInit &&
          this.goalInterval.value == this.goalIntervalInit
        ) {
          this.$refs.dialog.open(
            'info',
            '年度情報が変更されていないため、年度情報更新処理を中止します。\n' +
              ' 入力項目の見直しをお願いします。'
          );
          return;
        }
      }

      // 確認ダイアログ表示
      this.confirmMessage = '年度情報を登録しますか？';
      if (!this.isEdit && this.isPeriodUpdate) {
        // 評価期間更新ボタン押下
        this.confirmMessage = '年度情報を更新しますか？';
      }
      this.$refs.confirm.open();
    },

    async eval_start_confirm() {
      this.loading = true;
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          this.loading = false;
          // 年度データ取得
          var isExistUnderEvaluation = false;
          for (var i = 0; i < response.data.length; i++) {
            if (
              response.data[i].PERIOD_STATUS == config.PERIOD_STATUS_EVAL_DURING
            ) {
              // 評価中のデータあり
              isExistUnderEvaluation = true;
              break;
            }
          }
          if (isExistUnderEvaluation) {
            this.$refs.dialog.open(
              'info',
              '評価中の年度データが存在するため、評価を開始できません。\n' +
                ' 評価が完了後に、本年度の評価を開始してください。'
            );
            return;
          } else {
            // 確認ダイアログ表示
            this.confirmMessage =
              '【' +
              this.periodName +
              '】の評価を開始してよろしいですか？\n' +
              '  ※評価開始すると以下の処理が実行されます。ご確認をお願いします。\n\n' +
              '  ・該当の年度評価の状態が「評価中」となります。\n' +
              '  ・評価開始を促すToDo情報がスタッフ様に送信されます。\n' +
              '  ・年度項目設定画面から評価情報を追加することができなくなります。\n' +
              '  ・各スタッフ様の評価情報を削除することができなくなります。';
            this.$refs.confirm.open();
          }
        })
        .catch((error) => {
          this.loading = false;
          let errStr = '';
          if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM + error;
            this.$refs.dialog.open('error', errStr);
          }
        });
    },

    eval_end_confirm() {
      // 確認ダイアログ表示
      this.confirmMessage =
        '【' +
        this.periodName +
        '】の評価を終了してよろしいですか？\n' +
        '  ※評価終了すると以下の処理が実行されます。ご確認をお願いします。\n\n' +
        '  ・該当の年度評価の状態が「完了」となります。\n' +
        '  ・評価が終了したスタッフ様の集計表示一覧を閲覧することができます。';
      this.$refs.confirm.open();
    },
    async eval_send_back() {
      this.loading = true;
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          this.loading = false;
          // 年度データ取得
          var isExistUnderEvaluation = false;
          for (var i = 0; i < response.data.length; i++) {
            if (
              response.data[i].PERIOD_STATUS == config.PERIOD_STATUS_EVAL_DURING
            ) {
              // 評価中のデータあり
              isExistUnderEvaluation = true;
              break;
            }
          }
          if (isExistUnderEvaluation) {
            this.$refs.dialog.open(
              'info',
              '評価中の年度データが存在するため、評価中に戻すことができません。\n' +
                ' 評価が完了後に、本年度の評価を評価中に戻してください。'
            );
            return;
          } else {
            // 確認ダイアログ表示
            this.confirmMessage =
              '【' +
              this.periodName +
              '】の年度を評価中に戻してよろしいですか？\n' +
              '  ※評価修正すると以下の処理が実行されます。ご確認をお願いします。\n\n' +
              '  ・該当の年度評価の状態が「評価中」となります。\n' +
              '  ・評価が終了したスタッフ様の集計表示一覧を一時的に閲覧できなくなります。';
            this.$refs.confirm.open();
          }
        })
        .catch((error) => {
          this.loading = false;
          let errStr = '';
          if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM + error;
            this.$refs.dialog.open('error', errStr);
          }
        });
    },

    editPeriodInfo() {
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
      if (
        this.isEdit &&
        !this.isEvalStart &&
        !this.isEvalEnd &&
        !this.isEvalSendBack &&
        !this.isPeriodUpdate
      ) {
        // 年度情報登録処理
        this.editPariodInfoRequest();
      } else if (
        !this.isEdit &&
        this.isEvalStart &&
        !this.isEvalEnd &&
        !this.isEvalSendBack &&
        !this.isPeriodUpdate
      ) {
        // 評価開始処理
        this.startEvaluationInfoRequest();
      } else if (
        !this.isEdit &&
        !this.isEvalStart &&
        this.isEvalEnd &&
        !this.isEvalSendBack &&
        !this.isPeriodUpdate
      ) {
        // 評価終了処理
        this.endEvaluationInfoRequest();
      } else if (
        !this.isEdit &&
        !this.isEvalStart &&
        !this.isEvalEnd &&
        this.isEvalSendBack &&
        !this.isPeriodUpdate
      ) {
        // 評価差戻処理
        this.sendBackEvaluationInfoRequest();
      } else if (
        !this.isEdit &&
        !this.isEvalStart &&
        !this.isEvalEnd &&
        !this.isEvalSendBack &&
        this.isPeriodUpdate
      ) {
        // 年度情報更新処理
        this.evaluationPeriodUpdateRequest();
      }
    },
    evaluationPeriodUpdateRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();
      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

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
            //----- 年度データ一括更新リクエストPOST
            this.loading = true;
            axios
              .post(
                config.CONNECT_EVALUATIONS_URL +
                  '/Evaluations/manages/period/update',
                {
                  SESSION_ID: userInfo.SESSION_ID,
                  SESSION_USER_ID: userInfo.USER_ID,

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
                  msgStr = message.MSG_INFO_BULK_PERIOD_UPDATE_COMPLETE;
                  this.$refs.dialog.open('info', msgStr);
                  this.$emit('edit');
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
    startEvaluationInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      //----- 評価開始リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL + '/Evaluations/manages/period/start',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
            PERIOD_ID: this.periodId,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            msgStr =
              '【' +
              this.periodName +
              '】' +
              message.MSG_INFO_BULK_START_EVALUATION_COMPLETE;
            this.$refs.dialog.open('info', msgStr);
            this.$emit('edit');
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
    endEvaluationInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();
      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 評価終了リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL + '/Evaluations/manages/period/end',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
            PERIOD_ID: this.periodId,
            PERIOD_STATUS: config.PERIOD_STATUS_EVAL_COMPLETE,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            msgStr = '【' + this.periodName + '】の評価を終了しました。';
            this.$refs.dialog.open('info', msgStr);
            this.$emit('edit');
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
    sendBackEvaluationInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();
      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 評価差戻リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/sendback',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
            PERIOD_ID: this.periodId,
            PERIOD_STATUS: config.PERIOD_STATUS_EVAL_DURING,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            msgStr = '【' + this.periodName + '】の評価を終了しました。';
            this.$refs.dialog.open('info', msgStr);
            this.$emit('edit');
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
    editPariodInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 年度ID作成
      if (this.entryFlg) {
        // 新規登録
        this.periodId =
          userInfo.ORGANIZATION_KEY + moment().format('YYYYMMDDHHmmss');
        this.createdAt = moment().format('YYYYMMDDHHmmss');
      }

      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 年度情報登録リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL + '/Evaluations/manages/period/entry',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            PERIOD_ID: this.periodId,
            ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
            PERIOD_NAME: this.periodName,
            PERIOD_START_DATE: this.periodStartDate.replaceAll('-', ''),
            PERIOD_END_DATE: this.periodEndDate.replaceAll('-', ''),
            GOAL_INTERVAL: this.goalInterval.value,
            PERIOD_STATUS: this.periodStatus,

            SYMBOL_MARK_1: this.symbolMark1,
            SYMBOL_MARK_2: this.symbolMark2,
            SYMBOL_MARK_3: this.symbolMark3,
            SYMBOL_MARK_4: this.symbolMark4,
            SYMBOL_MARK_5: this.symbolMark5,
            SYMBOL_POINT_1: this.symbolPoint1,
            SYMBOL_POINT_2: this.symbolPoint2,
            SYMBOL_POINT_3: this.symbolPoint3,
            SYMBOL_POINT_4: this.symbolPoint4,
            SYMBOL_POINT_5: this.symbolPoint5,
            SYMBOL_EXAMPLE_1: this.symbolExample1,
            SYMBOL_EXAMPLE_2: this.symbolExample2,
            SYMBOL_EXAMPLE_3: this.symbolExample3,
            SYMBOL_EXAMPLE_4: this.symbolExample4,
            SYMBOL_EXAMPLE_5: this.symbolExample5,
            SYMBOL_EXPIRATION_1: this.symbolExpiration1,
            SYMBOL_EXPIRATION_2: this.symbolExpiration2,
            SYMBOL_EXPIRATION_3: this.symbolExpiration3,
            SYMBOL_EXPIRATION_4: this.symbolExpiration4,
            SYMBOL_EXPIRATION_5: this.symbolExpiration5,

            CREATED_AT: this.createdAt,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            msgStr = message.MSG_INFO_GRADE_ENTRY_COMPLETE;
            this.$refs.dialog.open('info', msgStr);
            this.$emit('edit');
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
    async getSymbol() {
      this.loading = true;
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/symbol/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          // 評価記号データ取得
          const items = response.data[0];
          this.organizationKey = items.ORGANIZATION_KEY;
          this.symbolMark1 = items.SYMBOL_MARK_1;
          this.symbolMark2 = items.SYMBOL_MARK_2;
          this.symbolMark3 = items.SYMBOL_MARK_3;
          this.symbolMark4 = items.SYMBOL_MARK_4;
          this.symbolMark5 = items.SYMBOL_MARK_5;

          this.symbolPoint1 = Number(items.SYMBOL_POINT_1);
          this.symbolPoint2 = Number(items.SYMBOL_POINT_2);
          this.symbolPoint3 = Number(items.SYMBOL_POINT_3);
          this.symbolPoint4 = Number(items.SYMBOL_POINT_4);
          this.symbolPoint5 = Number(items.SYMBOL_POINT_5);

          this.symbolExample1 = items.SYMBOL_EXAMPLE_1;
          this.symbolExample2 = items.SYMBOL_EXAMPLE_2;
          this.symbolExample3 = items.SYMBOL_EXAMPLE_3;
          this.symbolExample4 = items.SYMBOL_EXAMPLE_4;
          this.symbolExample5 = items.SYMBOL_EXAMPLE_5;

          this.symbolExpiration1 = items.SYMBOL_EXPIRATION_1;
          this.symbolExpiration2 = items.SYMBOL_EXPIRATION_2;
          this.symbolExpiration3 = items.SYMBOL_EXPIRATION_3;
          this.symbolExpiration4 = items.SYMBOL_EXPIRATION_4;
          this.symbolExpiration5 = items.SYMBOL_EXPIRATION_5;

          // 凡例作成
          this.actExample1 = '';
          this.actExample2 = '';
          this.actExample3 = '';
          this.actExample4 = '';
          this.actExample5 = '';
          this.isShowExample1 = false;
          this.isShowExample2 = false;
          this.isShowExample3 = false;
          this.isShowExample4 = false;
          this.isShowExample5 = false;

          if (this.symbolExpiration1 == config.USE_IN) {
            this.actExample1 =
              this.symbolMark1 +
              ' (' +
              this.symbolExample1 +
              ') = ' +
              this.symbolPoint1 +
              '点 ';
            this.isShowExample1 = true;
          }
          if (this.symbolExpiration2 == config.USE_IN) {
            this.actExample2 =
              this.symbolMark2 +
              ' (' +
              this.symbolExample2 +
              ') = ' +
              this.symbolPoint2 +
              '点 ';
            this.isShowExample2 = true;
          }
          if (this.symbolExpiration3 == config.USE_IN) {
            this.actExample3 =
              this.symbolMark3 +
              ' (' +
              this.symbolExample3 +
              ') = ' +
              this.symbolPoint3 +
              '点 ';
            this.isShowExample3 = true;
          }
          if (this.symbolExpiration4 == config.USE_IN) {
            this.actExample4 =
              this.symbolMark4 +
              ' (' +
              this.symbolExample4 +
              ') = ' +
              this.symbolPoint4 +
              '点 ';
            this.isShowExample4 = true;
          }
          if (this.symbolExpiration5 == config.USE_IN) {
            this.actExample5 =
              this.symbolMark5 +
              ' (' +
              this.symbolExample5 +
              ') = ' +
              this.symbolPoint5 +
              '点 ';
            this.isShowExample5 = true;
          }
        })
        .catch((error) => {
          let errStr = '';
          if (error.response.status == 404) {
            errStr = message.MSG_INFO_ORGANIZATION_NOT_FOUND;
            this.$refs.dialog.open('info', errStr);
          } else if (error.response.status == 400) {
            errStr = message.MSG_ERROR_SESSION + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM + error;
            this.$refs.dialog.open('error', errStr);
          }
        })
        .finally(() => {
          this.loading = false;
        });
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
<style scoped>
.myTable-1 td {
  background: #f0f8ff;
}
.myTable-1 tr:nth-child(odd) td {
  background: #fff;
}
</style>
