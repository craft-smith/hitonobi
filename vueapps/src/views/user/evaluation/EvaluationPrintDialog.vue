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
            <h3>{{ periodName }}の人事考課シートを作成中です・・・</h3>
          </v-col>
        </v-row>
        <v-row v-if="!isDownloadShow">
          <v-col>
            <Loader :loading="loading" />
          </v-col>
        </v-row>
        <v-row v-if="isDownloadShow">
          <v-col class="pt-0 pb-3 pl-0 pr-0">
            <h3>{{ periodName }}の人事考課シートをダウンロードしますか？</h3>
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
      <div v-if="!isOneYear && resetPrintFlag" id="print" class="A3">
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
      <div v-if="isOneYear && resetPrintFlag" id="print">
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
  </v-dialog>
</template>

<script>
import PrintElement from './EvaluationPrint.vue';
import Print1YearElement from './EvaluationPrint1Year.vue';
import { createPdfFromHtml } from '@/print.js';
import config from '../../../const.js';
import '@/print.css';
export default {
  components: { PrintElement, Print1YearElement },
  data: () => ({
    dialog: false,
    resolve: null,
    reject: null,
    goalId: '',
    userId: '',
    periodId: '',
    gradeId: '',
    evalNum: 0,
    periodName: '',
    isDownloadShow: false,
    isOneYear: false,
    loading: false,
    resetPrintFlag: false,
  }),
  methods: {
    open(goalId, userId, periodId, evalNum, periodName) {
      this.dialog = true;
      this.loading = true;

      this.goalId = goalId;
      this.userId = userId;
      this.periodId = periodId;
      this.evalNum = Number(evalNum);
      this.periodName = periodName;

      if (this.evalNum > 6) {
        // 評価回数が6回以上の場合、人事考課シートは1年用を使用
        this.isOneYear = true;
      } else {
        this.isOneYear = false;
      }

      // 印刷コンポーネントの作成
      this.resetPrintFlag = true;

      return new Promise((resolve, reject) => {
        this.resolve = resolve;
        this.reject = reject;
      });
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
      // 印刷コンポーネントの初期化
      this.resetPrintFlag = false;
    },
    cancel() {
      this.dialog = false;
      // 印刷コンポーネントの初期化
      this.resetPrintFlag = false;
    },
  },
};
</script>

<style></style>
