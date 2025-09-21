<template>
  <v-container>
    <Breadcrumbs :crumbs="crumbs" />
    <PageHeader>
      <template v-slot:header
        ><span style="margin-right: 50px">自己評価</span
        ><v-btn @click="downloadHalfPage()" text color="blue"
          >帳票空枠(半年分)</v-btn
        ><v-btn @click="downloadFullPage()" text color="blue"
          >帳票空枠(一年分)</v-btn
        ><v-btn @click="printTemplate()" text color="blue"
          >帳票(目標入力あり)</v-btn
        ></template
      >
      <template v-slot:annotation>期間（年度）を選択してください。</template>
    </PageHeader>

    <div class="text-center px-3">
      <v-row class="text-center">
        <v-col cols="12" md="4">
          <v-select
            label="期間（年度）"
            v-model="period"
            item-text="label"
            item-value="value"
            :items="periodItems"
            dense
            return-object
          />
        </v-col>
        <v-col class="text-left">
          <Button @click="get_evaluation()" color="primary">検索</Button>
        </v-col>
      </v-row>

      <v-row>
        <v-col>
          <v-data-table
            :headers="headers"
            :items="items"
            :loading="loading"
            loading-text="読み込み中..."
            no-data-text="自己評価は見つかりませんでした。"
          >
            <template v-slot:[`item.BUTTON`]="{ item }">
              <Button
                color="secondary"
                class="mr-1"
                style="width: 80px"
                @click="onClickEvaluationView(item)"
                :small="true"
                >閲覧</Button
              >
              <Button
                color="secondary"
                class="mr-1"
                style="width: 100px"
                @click="print(item)"
                :small="true"
                >ダウンロード</Button
              >
              <Button
                v-if="
                  (item.EVAL_STATUS == '1' || item.EVAL_STATUS == '2') &&
                  isEvalEntryActive
                "
                color="secondary"
                class="mr-1"
                style="width: 100px"
                @click="onClickSelfEvaluationDetail(item)"
                :small="true"
                >自己評価入力</Button
              >
              <Button
                v-if="
                  (item.EVAL_STATUS == '3' || item.EVAL_STATUS == '4') &&
                  isEvalEntryActive
                "
                color="secondary"
                class="mr-1"
                style="width: 100px"
                @click="onClickSelfEvaluationDetailEdit(item)"
                :small="true"
                >自己評価修正</Button
              >
            </template>
          </v-data-table>
        </v-col>
      </v-row>
    </div>
    <EvaluationPrintDialog v-if="resetPrintFlag" ref="print" />
    <EvaluationPrintTemplateDialog
      v-if="resetPrintTemplateFlag"
      ref="printTemplate"
    />
    <DialogMessage ref="dialog" />
    <Loader :loading="loading" />
  </v-container>
</template>

<script>
import config from '../../../const.js';
import axios from 'axios';
import message from '../../../message.js';
import EvaluationPrintDialog from './EvaluationPrintDialog.vue';
import EvaluationPrintTemplateDialog from './EvaluationPrintTemplateDialog.vue';

import {
  getSessionStorageItem,
  makeDateFormatStr,
  convertEvaluationStatus,
  makeDateTimeStr,
  makeSystemDateStr,
} from '@/common.js';
export default {
  components: { EvaluationPrintDialog, EvaluationPrintTemplateDialog },
  data() {
    return {
      // Breadcrumbs
      crumbs: [
        {
          name: '自己評価',
          route: 'SelfEvaluation',
        },
      ],
      userInfo: {},

      loading: false,
      isEvalEntryActive: false,
      items: [],
      period: { value: '', label: '' },
      periodItems: [],
      periodItemsSearch: [],
      emptyHalfPdf: '',
      emptyFullPdf: '',

      headers: [
        {
          text: '期間(年度)名称',
          value: 'PERIOD_NAME',
          width: '20%',
        },
        {
          text: '開始日',
          value: 'PERIOD_START_DATE',
        },
        {
          text: '終了日',
          value: 'PERIOD_END_DATE',
        },
        {
          text: '評価の状態',
          value: 'STATUS',
        },
        {
          text: '',
          value: 'BUTTON',
        },
      ],
      hasPeriod: false,
      initPeriodId: '',
      gradeId: '',
      resetPrintFlag: false,
      resetPrintTemplateFlag: false,
    };
  },
  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;
    this.emptyHalfPdf =
      config.S3_END_POINT + config.PRINT_DIRECTORY + config.PDF_NAME_HALF_YEAR;
    this.emptyFullPdf =
      config.S3_END_POINT + config.PRINT_DIRECTORY + config.PDF_NAME_ONE_YEAR;
    // 期間(年度)の設定
    this.getPeriod();
  },

  methods: {
    downloadHalfPage() {
      window.open(this.emptyHalfPdf, '_blank');
    },
    downloadFullPage() {
      window.open(this.emptyFullPdf, '_blank');
    },
    print(item) {
      this.$refs.print.open(
        item.GOAL_ID,
        item.USER_ID,
        this.period.value,
        item.EVAL_NUM,
        item.PERIOD_NAME
      );
    },
    printTemplate() {
      if (!this.resetPrintTemplateFlag) {
        // 検索ボタンが押下されていなかった場合
        this.$refs.dialog.open(
          'info',
          '帳票を出力したい期間（年度）を選択し、検索ボタンをクリック後、\n' +
            ' 該当年度の「帳票(目標入力あり)」の帳票を出力できます。'
        );
        return;
      }
      let logongUserGoalId =
        this.period.value +
        this.userInfo.DEPARTMENT_KEY +
        this.userInfo.USER_RANK;
      this.$refs.printTemplate.open(
        logongUserGoalId,
        this.period.value,
        this.period.label,
        this.gradeId
      );
    },
    onClickSelfEvaluationDetail(item) {
      var completeNo = Number(item.EVAL_NO_COMPLETE_SELF) + 1;
      this.$router.push({
        name: 'SelfEvaluationDetail',
        params: {
          goalId: Buffer.from(item.GOAL_ID).toString('base64'),
          userId: Buffer.from(item.USER_ID).toString('base64'),
          completeNo: completeNo,
          entryKind: config.ENTRY_KIND_ENTRY,
        },
      });
    },
    onClickSelfEvaluationDetailEdit(item) {
      var completeNo = Number(item.EVAL_NO_COMPLETE_SELF);
      this.$router.push({
        name: 'SelfEvaluationDetail',
        params: {
          goalId: Buffer.from(item.GOAL_ID).toString('base64'),
          userId: Buffer.from(item.USER_ID).toString('base64'),
          completeNo: completeNo,
          entryKind: config.ENTRY_KIND_UPDATE,
        },
      });
    },
    onClickEvaluationView(item) {
      this.$router.push({
        name: 'EvaluationView',
        params: {
          goalId: Buffer.from(item.GOAL_ID).toString('base64'),
          userId: Buffer.from(item.USER_ID).toString('base64'),
          periodId: Buffer.from(this.period.value).toString('base64'),
          evalKind: config.EVAL_KIND_SELF,
        },
      });
    },
    async get_evaluation() {
      // ユーザ情報取得
      let userInfo = getSessionStorageItem();

      // 印刷コンポーネントの初期化
      this.resetPrintFlag = false;
      this.resetPrintTemplateFlag = false;

      // セッションチェック
      if (userInfo == null) {
        this.$refs.dialog.open(
          'error',
          message.MSG_ERROR_SESSION + message.MSG_ERROR_SESSION_DETAIL
        );
        return;
      }

      // 期間(年度)チェック
      if (!this.period.value) {
        this.$refs.dialog.open(
          'info',
          '期間(年度)が選択されていません。期間(年度)は必須選択です。'
        );
        return;
      }
      // 年度ID
      var periodId = this.period.value;
      // 目標ID
      var goalId = periodId + userInfo.DEPARTMENT_KEY + userInfo.USER_RANK;

      let vm = this;
      this.loading = true;

      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/self/evaluation/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            periodId +
            '/' +
            goalId
        )
        .then((response) => {
          // スタッフデータ取得
          vm.items = response.data;
          if (vm.items.length == 0) {
            // 評価0件のため、処理終了
            this.loading = false;
            return;
          }
          for (var i = 0; i < vm.items.length; i++) {
            // 開始年月
            vm.items[i].PERIOD_START_DATE = makeDateFormatStr(
              vm.items[i].PERIOD_START_DATE,
              '/',
              '/',
              ''
            );
            // 終了年月
            vm.items[i].PERIOD_END_DATE = makeDateFormatStr(
              vm.items[i].PERIOD_END_DATE,
              '/',
              '/',
              ''
            );
            // 状態
            vm.items[i].STATUS = convertEvaluationStatus(
              vm.items[i].EVAL_STATUS
            );
          }
          // 評価修正データ表示制御
          var selectPeriodId = this.period.value;
          for (var j = 0; j < this.periodItemsSearch.length; j++) {
            if (selectPeriodId == this.periodItemsSearch[j].PERIOD_ID) {
              if (
                this.periodItemsSearch[j].PERIOD_STATUS ==
                config.PERIOD_STATUS_EVAL_COMPLETE
              ) {
                // 評価完了の場合、非表示
                this.isEvalEntryActive = false;
              } else {
                // 上記以外、表示
                this.isEvalEntryActive = true;
              }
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
          // 印刷コンポーネントの再描画
          this.resetPrintFlag = true;
          this.resetPrintTemplateFlag = true;
          // ローディング画像終了
          this.loading = false;
        });
    },
    async getPeriod() {
      this.loading = true;
      let vm = this;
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
          // 年度データ取得
          vm.tmpItems = response.data;
          var nowStr = makeSystemDateStr();
          this.hasPeriod = false;
          this.initPeriodId = '';

          for (var i = 0; i < vm.tmpItems.length; i++) {
            var periodStartDate = makeDateTimeStr(
              'S',
              vm.tmpItems[i].PERIOD_START_DATE
            );
            var periodEndDate = makeDateTimeStr(
              'E',
              vm.tmpItems[i].PERIOD_END_DATE
            );
            // 現在日時が年度開始・終了の期間内かを判定
            if (periodStartDate <= nowStr && periodEndDate >= nowStr) {
              //this.hasPeriod = true;
              this.initPeriodId = vm.tmpItems[i].PERIOD_ID;
            }

            var item = {
              label: vm.tmpItems[i].PERIOD_NAME,
              value: vm.tmpItems[i].PERIOD_ID,
            };
            this.periodItems.push(item);
            var itemSearch = {
              PERIOD_ID: vm.tmpItems[i].PERIOD_ID,
              PERIOD_STATUS: vm.tmpItems[i].PERIOD_STATUS,
            };
            this.periodItemsSearch.push(itemSearch);
          }
          // ラベル設定
          for (var j = 0; j < vm.tmpItems.length; j++) {
            if (vm.tmpItems[j].PERIOD_ID == this.initPeriodId) {
              this.period.label = vm.tmpItems[j].PERIOD_NAME;
            }
          }

          this.period.value = this.initPeriodId;
          // 等級ID取得
          this.getUserGrade();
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
        });

      this.loading = false;
    },
    async getUserGrade() {
      this.loading = true;

      // ユーザ情報取得
      let userInfo = getSessionStorageItem();

      // セッションチェック
      if (userInfo == null) {
        this.$refs.dialog.open(
          'error',
          message.MSG_ERROR_SESSION + message.MSG_ERROR_SESSION_DETAIL
        );
        this.loading = false;
        return;
      }
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/usergrade/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY +
            '/' +
            userInfo.USER_ID
        )
        .then((response) => {
          // ユーザ等級データ取得
          if (response.data.length > 0) {
            // 等級ID取得
            this.gradeId = response.data[0].GRADE_ID;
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
        });
      // ローディング画像終了
      this.loading = false;
    },
    selfEvaluation() {
      this.loading = true;
      // dammy
      this.items = [
        {
          ID: 1,
          PERIOD_NAME: '新年度',
          START_DATE: '2021-10-01',
          END_DATE: '2021-11-01',
          STATUS: '自己評価待ち',
        },
      ];

      this.loading = false;
    },
  },
};
</script>
<style>
.pageout {
  position: fixed;
  top: 200vh;
}
</style>
