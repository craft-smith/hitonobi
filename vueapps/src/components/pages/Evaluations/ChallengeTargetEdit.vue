<template>
  <v-dialog v-model="dialog" scrollable max-width="500">
    <v-card>
      <v-card-title>
        {{ challengeGoalTitle }}評価
        <v-spacer />
        <IconButton icon="mdi-close" @click="cancel" />
      </v-card-title>

      <v-card-text>
        <v-form ref="chg_form">
          <v-container>
            <v-row>
              <v-col cols="12" class="pt-0 pb-3 pl-1 pr-0">
                <h3>No.{{ groupId }}</h3>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="12" class="pa-0">
                <h3
                  v-html="chgGoalContent"
                  style="
                    border: 2px double #ff7f50;
                    padding: 20px 10px 10px 10px;
                  "
                ></h3>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>目標数 : {{ chgGoalGoalVal }}</h3>
              </v-col>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>自己合計 : {{ chgGoalSelfScoreTotal }}</h3>
              </v-col>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>一次合計 : {{ chgGoalFirstScoreTotal }}</h3>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="6" class="pt-6 pb-0 pl-0 pr-0">
                <FormInputComponent
                  label="自己評価"
                  type="number"
                  v-model="chgGoalSelfScore"
                  v-bind:disabled="!isSelf"
                />
              </v-col>
            </v-row>
            <v-row v-if="isFirst">
              <v-col cols="6" class="pt-0 pb-0 pl-0 pr-0">
                <FormInputComponent
                  label="一次評価"
                  type="number"
                  v-model="chgGoalFirstScore"
                />
              </v-col>
            </v-row>
            <v-row>
              <v-col>
                <Button @click="erntry_confirm" color="primary"
                  >評価設定</Button
                >
              </v-col>
            </v-row>
          </v-container>
        </v-form>

        <Loader :loading="loading" />

        <ConfirmDialog
          ref="confirm"
          title="チャレンジ目標編集"
          :message="confirmMessage"
          buttonMessage="OK"
          @confirm="editEvaluationInfo"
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
import { convertInitScoreVal } from '../../../common.js';

export default {
  components: {
    ConfirmDialog,
  },
  data: () => ({
    dialog: false,
    resolve: null,
    reject: null,
    loading: false,
    groupId: 0,
    confirmMessage: null,
    challengeGoalTitle: '',
    goalId: '',
    userId: '',
    periodId: '',
    evalKind: '',
    chgGoalContent: '',
    chgGoalSelfScore: '',
    chgGoalFirstScore: '',
    chgGoalGoalVal: '',
    chgGoalSelfScoreTotal: 0,
    chgGoalFirstScoreTotal: 0,
    chgGoalSelfScoreTotalShow: 0,
    chgGoalFirstScoreTotalShow: 0,
    evalNoCurrentSelf: 0,
    evalNoCurrentFirst: 0,
    evalStatus: '',
    isSelf: true,
    isFirst: true,
  }),

  methods: {
    open(
      goalId,
      userId,
      periodId,
      evalKind,
      groupId,
      chgGoalContent,
      chgGoalSelfScore,
      chgGoalFirstScore,
      chgGoalGoalVal,
      chgGoalSelfScoreTotal,
      chgGoalFirstScoreTotal,
      evalNoCurrentSelf,
      evalNoCurrentFirst,
      evalStatus,
      challengeGoalTitle
    ) {
      // 初期化
      this.goalId = goalId;
      this.userId = userId;
      this.periodId = periodId;

      this.challengeGoalTitle = challengeGoalTitle;

      this.evalKind = evalKind;
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価
        this.isSelf = true;
        this.isFirst = false;
      } else if (this.evalKind == config.EVAL_KIND_FIRST) {
        // 一次評価
        this.isSelf = false;
        this.isFirst = true;
      }

      this.evalStatus = evalStatus;

      this.dialog = true;

      this.groupId = groupId;
      this.chgGoalContent = chgGoalContent;
      this.chgGoalSelfScore = convertInitScoreVal(chgGoalSelfScore);
      this.chgGoalFirstScore = convertInitScoreVal(chgGoalFirstScore);
      this.chgGoalGoalVal = chgGoalGoalVal;
      this.chgGoalSelfScoreTotal = chgGoalSelfScoreTotal;
      this.chgGoalFirstScoreTotal = chgGoalFirstScoreTotal;
      this.chgGoalSelfScoreTotalShow =
        Number(this.chgGoalSelfScoreTotal) + Number(this.chgGoalSelfScore);
      this.chgGoalFirstScoreTotalShow =
        Number(this.chgGoalFirstScoreTotal) + Number(this.chgGoalFirstScore);

      this.evalNoCurrentSelf = evalNoCurrentSelf;
      this.evalNoCurrentFirst = evalNoCurrentFirst;

      return new Promise((resolve, reject) => {
        this.resolve = resolve;
        this.reject = reject;
      });
    },
    erntry_confirm() {
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価の場合(マイナスの場合にエラー)
        if (!this.chgGoalSelfScore < 0) {
          this.$refs.dialog.open(
            'info',
            '自己評価が入力されていません。自己評価を入力して下さい。'
          );
          return;
        }
      } else if (this.evalKind == config.EVAL_KIND_FIRST) {
        // 一次評価の場合(マイナスの場合にエラー)
        if (!this.chgGoalFirstScore < 0) {
          this.$refs.dialog.open(
            'info',
            '一次評価が入力されていません。一次評価を入力して下さい。'
          );
          return;
        }
      }

      // 評価設定
      this.editEvaluationInfo();
    },
    editEvaluationInfo() {
      // 評価設定
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価中の場合、一次評価に自己評価と同じ値を設定
        if (
          this.evalStatus == config.EVAL_STATUS_SELF_WAIT ||
          this.evalStatus == config.EVAL_STATUS_SELF_DURING
        ) {
          this.chgGoalFirstScore = this.chgGoalSelfScore;
        }
      }

      // 設定値を親画面に渡す
      this.resolve(true);
      this.dialog = false;
      this.$emit(
        'edit',
        this.groupId,
        this.chgGoalSelfScore,
        this.chgGoalFirstScore
      );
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
<style>
.ql-container {
  background-color: white;
  font-size: 16px;
}
.ql-toolbar {
  display: block;
  background-color: #f5f5f5;
}
</style>
