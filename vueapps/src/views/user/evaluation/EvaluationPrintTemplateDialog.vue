<template>
  <v-dialog v-model="dialog" scrollable max-width="500">
    <v-card>
      <v-card-title>
        <v-spacer />
        <IconButton icon="mdi-close" @click="cancel" />
      </v-card-title>
      <v-card-text align="center">
        <v-row v-if="!isDownloadShow">
          <v-col class="pt-0 pb-3 pl-0 pr-0">
            <h3>{{ periodName }}の人事考課シート(空枠)を作成中です・・・</h3>
          </v-col>
        </v-row>
        <v-row v-if="!isDownloadShow">
          <v-col>
            <Loader :loading="loading" />
          </v-col>
        </v-row>
        <v-row v-if="isDownloadShow">
          <v-col class="pt-0 pb-3 pl-0 pr-0">
            <h3>
              {{
                periodName
              }}の人事考課シート(目標入力あり)をダウンロードしますか？
            </h3>
          </v-col>
        </v-row>
        <v-row v-if="isDownloadShow">
          <v-col>
            <Button
              color="primary"
              class="mr-1"
              style="width: 100px"
              @click="printPDF"
              :small="true"
              >はい</Button
            >
          </v-col>
        </v-row>
      </v-card-text>
      <div v-if="!isOneYear" id="print" class="A3">
        <div class="pageout">
          <PrintElement
            ref="print"
            :goalId="goalId"
            :userId="userId"
            :periodId="periodId"
            :gradeId="gradeId"
            @catchMessage="displayMessage"
          />
        </div>
      </div>
      <div v-if="isOneYear" id="print">
        <div class="pageout">
          <Print1YearElement
            ref="print"
            :goalId="goalId"
            :userId="userId"
            :periodId="periodId"
            :gradeId="gradeId"
            @catchMessage="displayMessage"
          />
        </div>
      </div>
    </v-card>
    <DialogMessageAsync ref="asyncdialog" @confirm="asyncDialogBack">
    </DialogMessageAsync>
  </v-dialog>
</template>

<script>
import PrintElement from './EvaluationPrint.vue';
import Print1YearElement from './EvaluationPrint1Year.vue';
import { createPdfFromHtml } from '@/print.js';
import config from '../../../const.js';
import axios from 'axios';
import message from '../../../message.js';
import '@/print.css';
import DialogMessageAsync from '@/components/Common/DialogMessageAsync.vue';
import { getSessionStorageItem } from '@/common.js';
export default {
  components: { PrintElement, Print1YearElement, DialogMessageAsync },
  data: () => ({
    dialog: false,
    resolve: null,
    reject: null,
    goalId: '',
    gradeId: '',
    userId: config.TEMPLATE_USER_ID,
    periodId: '',
    evalNum: 0,
    periodName: '',
    isDownloadShow: false,
    isOneYear: false,
    loading: false,
  }),
  methods: {
    open(goalId, periodId, periodName, gradeId) {
      this.dialog = true;
      this.loading = true;

      this.goalId = goalId;
      this.periodId = periodId;
      this.periodName = periodName;

      this.gradeId = gradeId;

      // 年度情報取得
      this.getPeriod(this.periodId);

      return new Promise((resolve, reject) => {
        this.resolve = resolve;
        this.reject = reject;
      });
    },
    asyncDialogBack() {
      // ダイアログを閉じる
      this.cancel();
    },
    displayMessage(message) {
      if (message == config.EXEC_COMPLETE) {
        this.isDownloadShow = true;
        this.loading = false;
      }
    },
    printPDF() {
      // PDF出力
      createPdfFromHtml(this.$refs.print.$el);
      this.dialog = false;
    },
    cancel() {
      this.dialog = false;
    },
    async getPeriod(periodId) {
      const userInfo = getSessionStorageItem();

      // セッションチェック
      if (userInfo == null) {
        this.$refs.dialog.open(
          'error',
          message.MSG_ERROR_SESSION + message.MSG_ERROR_SESSION_DETAIL
        );
        return;
      }

      this.loading = true;
      let vm = this;

      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/primary/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            periodId
        )
        .then((response) => {
          // 年度データ取得
          vm.tmpItems = response.data;
          if (vm.tmpItems.length > 0) {
            // 開始日取得
            let periodStartDateDb = vm.tmpItems[0].PERIOD_START_DATE;
            let periodStartDate =
              periodStartDateDb.substr(0, 4) +
              '-' +
              periodStartDateDb.substr(4, 2) +
              '-' +
              periodStartDateDb.substr(6, 2);
            const startDate = new Date(periodStartDate);
            // 終了日取得
            let periodEndDateDb = vm.tmpItems[0].PERIOD_END_DATE;
            let periodEndDate =
              periodEndDateDb.substr(0, 4) +
              '-' +
              periodEndDateDb.substr(4, 2) +
              '-' +
              periodEndDateDb.substr(6, 2);
            const endDate = new Date(periodEndDate);
            // 評価間隔
            let interval = Number(vm.tmpItems[0].GOAL_INTERVAL);
            // 評価終了から開始までの月数算出
            let y1 = startDate.getFullYear();
            let m1 = startDate.getMonth();
            let y2 = endDate.getFullYear();
            let m2 = endDate.getMonth();
            let monthDiff = (y2 - y1) * 12 + (m2 - m1) + 1;
            // 評価回数
            let evalNum = monthDiff / interval;
            this.evalNum = evalNum;
            if (this.evalNum > 6) {
              // 評価回数が6回以上の場合、人事考課シートは1年用を使用
              this.isOneYear = true;
            } else {
              this.isOneYear = false;
            }
          } else {
            this.$refs.asyncdialog.open(
              'info',
              '年度情報が存在しません。帳票出力処理を中断します。\n' +
                ' 期間(年度)を選択後、帳票(目標入力あり)をクリックしてください。'
            );
            return;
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

      this.loading = false;
    },
  },
};
</script>

<style></style>
