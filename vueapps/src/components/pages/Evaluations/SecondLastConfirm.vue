<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ lastConfirmTitle }}</template>
    </PageHeader>

    <v-row>
      <v-col cols="12" class="pt-0 pb-0 pl-5 pr-0 mb-n2">
        <p>評価点数の合計は以下となります。</p>
      </v-col>
    </v-row>
    <v-row v-if="humanPowerRate > 0">
      <v-col cols="12" class="pt-0 pb-3 pl-5 pr-0">
        <h2>
          {{ humanPowerScore
          }}<small
            >点({{ humanPowerTitle }} : {{ humanPowerRate }}点満点)</small
          >
          + {{ challengePowerScore
          }}<small
            >点({{ challengeGoalTitle }} : {{ challengeGoalRate }}点満点)</small
          >
          = <strong style="color: red">{{ evaluationScore }}</strong
          ><small>点(100点満点)</small>
        </h2>
      </v-col>
    </v-row>
    <v-row v-if="humanPowerRate == 0">
      <v-col cols="12" class="pt-0 pb-3 pl-5 pr-0">
        <h2>
          <strong style="color: red">{{ evaluationScore }}</strong
          ><small> 点(100点満点)</small>
        </h2>
      </v-col>
    </v-row>
    <v-row v-if="isRankSetting">
      <v-col cols="12" class="pt-0 pb-0 pl-5 pr-0 mb-n2">
        <p>Hitonobiの評価は以下となります。</p>
      </v-col>
      <v-col cols="12" class="pt-0 pb-3 pl-5 pr-0">
        <h2 align="left">
          <strong style="color: red; text-align: left">{{
            rankSettingNameUser
          }}</strong>
        </h2>
      </v-col>
    </v-row>
    <v-row>
      <v-col>
        <h3 class="mb-2 text-secondary">・期末評価コメント</h3>
        <v-textarea
          v-model="evalComment"
          clearable
          clear-icon="cancel"
          hint="考課者コメント、アドバイス、次期への課題などの期末評価を書いてください"
        ></v-textarea>
      </v-col>
    </v-row>
    <v-row class="text-center px-3">
      <v-col v-if="isEntry" cols="6" md="4" lg="2">
        <Button @click="sendBackConfirm()" color="primary" v-if="isNotProcess"
          >差戻する</Button
        >
      </v-col>
      <v-col cols="6" md="4" lg="2">
        <Button @click="evalConfirm()" color="info" v-if="isNotProcess"
          >評価を確定する</Button
        >
      </v-col>
    </v-row>
    <v-row class="text-center" v-if="!isEntry">
      <v-col>
        <p>注）修正作業のため、差戻ボタンは表示されません。</p>
      </v-col>
    </v-row>

    <Loader :loading="loading" />

    <ConfirmDialog
      ref="confirm"
      :title="lastConfirmTitleMsg"
      :message="confirmMessage"
      buttonMessage="OK"
      @confirm="editEvaluationInfo"
    >
    </ConfirmDialog>
    <DialogMessageAsync ref="asyncdialog" @confirm="asyncDialogBack">
    </DialogMessageAsync>
    <DialogMessage ref="dialog" />
  </div>
</template>

<script>
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import DialogMessageAsync from '@/components/Common/DialogMessageAsync.vue';
import config from '@/const.js';
import axios from 'axios';
import message from '@/message.js';
import moment from 'moment';
import {
  getSessionStorageItem,
  makeDateFormatStr,
  calcActEvlScoreMathFloor,
  calcChgEvlScoreMathFloor,
  totalActEvlScoreMathFloor,
  totalChgEvlScoreMathFloor,
  getStrByteLength,
} from '@/common.js';
export default {
  components: {
    ConfirmDialog,
    DialogMessageAsync,
  },
  props: {
    goalId: {
      type: [String, String],
      required: true,
    },
    userId: {
      type: [String, String],
      required: true,
    },
    entryKind: {
      type: [String, String],
      required: true,
    },
    evalKind: {
      type: [Number, Number],
      required: true,
    },
  },
  data() {
    return {
      // Breadcrumbs
      crumbs: [
        {
          name: 'スタッフ評価設定',
          route: 'StaffEvaluationSetting',
        },
      ],
      userInfo: {},
      loading: false,
      singleSelect: true,
      selected: [],

      isEdit: false,
      isEntry: false,
      isShowFix: false,
      isShowConfirm: false,
      isSendBack: false, // 差戻フラグ
      isRankSetting: false,
      confirmMessage: null,

      humanPowerTitle: '',
      challengeGoalTitle: '',
      lastConfirmTitle: '',
      lastConfirmTitleMsg: '',

      // 人間力比率(0の場合は人間力の入力なし)
      humanPowerRate: 0,
      // チャレンジ目標比率
      challengeGoalRate: 0,

      // 年度名称
      periodName: '',
      periodId: '',
      // 評価対象ユーザ名
      userName: '',

      // 評価年月
      nowEvalMonth: config.EVAL_MONTH_INIT_VAL,
      nextEvalMonth: config.EVAL_MONTH_INIT_VAL,
      backEvalMonth: config.EVAL_MONTH_INIT_VAL,

      // ##### 評価点数
      humanPowerScore: 0,
      challengePowerScore: 0,
      // 最終評価
      evaluationScore: 0,

      // ##### 人間力(二次評価)
      actEmt1Goal1SecondScore: 0,
      actEmt1Goal2SecondScore: 0,
      actEmt2Goal1SecondScore: 0,
      actEmt2Goal2SecondScore: 0,
      actEmt3Goal1SecondScore: 0,
      actEmt3Goal2SecondScore: 0,
      actEmt4Goal1SecondScore: 0,
      actEmt4Goal2SecondScore: 0,
      actEmt5Goal1SecondScore: 0,
      actEmt5Goal2SecondScore: 0,
      actEmt6Goal1SecondScore: 0,
      actEmt6Goal2SecondScore: 0,

      // ウェイト
      actEmt1Weight1: 0,
      actEmt1Weight2: 0,
      actEmt2Weight1: 0,
      actEmt2Weight2: 0,
      actEmt3Weight1: 0,
      actEmt3Weight2: 0,
      actEmt4Weight1: 0,
      actEmt4Weight2: 0,
      actEmt5Weight1: 0,
      actEmt5Weight2: 0,
      actEmt6Weight1: 0,
      actEmt6Weight2: 0,

      // 目標
      actEmtGoalVal: 0,

      // 評価点数
      actEmt1Goal1CalcScore: 0,
      actEmt1Goal2CalcScore: 0,
      actEmt2Goal1CalcScore: 0,
      actEmt2Goal2CalcScore: 0,
      actEmt3Goal1CalcScore: 0,
      actEmt3Goal2CalcScore: 0,
      actEmt4Goal1CalcScore: 0,
      actEmt4Goal2CalcScore: 0,
      actEmt5Goal1CalcScore: 0,
      actEmt5Goal2CalcScore: 0,
      actEmt6Goal1CalcScore: 0,
      actEmt6Goal2CalcScore: 0,

      // ##### チャレンジ目標(二次評価)
      chgGoalSecondScore1: 0,
      chgGoalSecondScore2: 0,
      chgGoalSecondScore3: 0,
      chgGoalSecondScore4: 0,

      // ウェイト
      chgWeight1: 0,
      chgWeight2: 0,
      chgWeight3: 0,
      chgWeight4: 0,

      // 目標値
      chgGoalGoalVal1: 0,
      chgGoalGoalVal2: 0,
      chgGoalGoalVal3: 0,
      chgGoalGoalVal4: 0,

      // 評価点数
      chgGoalCalcScore1: 0,
      chgGoalCalcScore2: 0,
      chgGoalCalcScore3: 0,
      chgGoalCalcScore4: 0,

      //----- 更新する値(評価テーブル)
      // 状態
      evalStatus: '',
      // 自己評価完了No.
      evalNoCompleteSelf: 0,
      // 一次評価完了No.
      evalNoCompleteFirst: 0,
      // 一次評価者ユーザID
      firstUserId: config.GOAL_EMPTY_STRING,
      // 一次評価者ユーザ名
      firstUserName: config.GOAL_EMPTY_STRING,
      // 二次評価者ユーザID
      secondUserId: config.GOAL_EMPTY_STRING,
      // 二次評価者ユーザ名
      secondUserName: config.GOAL_EMPTY_STRING,
      // 最終面談日
      lastInterviewDate: '',
      // 評価コメント
      evalComment: '',

      //----- 更新する値(Todoテーブル)
      todoId: '',
      todoEvalKbn: '',
      todoUserId: '',
      todoSendDate: '',
      todoRequestComment: '',
      todoPeriodId: '',
      todoEvalNoComplete: 0,

      //----- ランク設定
      rankSettingNameUser: '',

      // 評価者選択スタイル
      isNotProcess: true,
    };
  },
  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;
    // 初期化
    this.isNotProcess = true;

    // 評価確定、差戻ボタン表示/非表示制御
    this.isEntry = false;
    if (this.entryKind == config.ENTRY_KIND_ENTRY) {
      this.isEntry = true;
    }

    this.get_init_evaluation();
  },
  methods: {
    asyncDialogBack() {
      // TOP画面遷移処理
      this.$router.push({ name: 'Top' });
    },

    editEvaluationInfo() {
      // 処理中はボタン非表示
      this.isNotProcess = false;
      if (this.isSendBack) {
        // 差戻処理
        this.sendBackEvaluationInfoRequest();
      } else {
        // 状態更新
        this.editEvaluationInfoRequest();
      }
    },
    editEvaluationInfoRequest() {
      // ##### 確定処理 #####

      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 最終面談日
      if (
        this.evalStatus == config.EVAL_STATUS_SECOND_WAIT ||
        this.evalStatus == config.EVAL_STATUS_SECOND_WAIT
      ) {
        this.lastInterviewDate = moment().format('YYYYMMDD');
      }

      // ----- 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 状態更新リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/second/evaluation/confirm/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            USER_ID: this.userId,
            EVAL_STATUS: config.EVAL_STATUS_COMPLETE,
            LAST_INTERVIEW_DATE: this.lastInterviewDate,
            EVAL_COMMENT: this.evalComment,
            HUMAN_POWER_SCORE: this.humanPowerScore,
            CHALLENGE_GOAL_SCORE: this.challengePowerScore,
            EVALUATION_SCORE: this.evaluationScore,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          let msgStr = '';
          if (response.status == 200) {
            msgStr = '二次評価の確定処理が成功しました。';
            // TOP画面遷移
            this.$refs.asyncdialog.open('info', msgStr);
          }
        })
        .catch((error) => {
          let errStr = '';
          if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION_ERROR + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM_ERROR + error;
            this.$refs.dialog.open('error', errStr);
          }
        })
        .finally(() => {
          // ローディング画像終了
          this.loading = false;
          // ボタン表示
          this.isNotProcess = true;
        });
    },
    sendBackEvaluationInfoRequest() {
      // ##### 差戻処理 #####

      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 状態：一次評価中
      var evalStatusUpdate = config.EVAL_STATUS_FIRST_DURING;
      var evalNoCompleteFirstUpdate = this.evalNoCompleteFirst - 1;

      // ##### TODO作成
      this.todoId = this.goalId + this.userId;
      this.todoSendDate = moment().format('YYYYMMDD');
      this.todoEvalKbn = config.TODO_EVAL_KBN_FIRST;
      this.todoUserId = this.firstUserId;
      this.todoPeriodId = this.periodId;
      this.todoEvalNoComplete = evalNoCompleteFirstUpdate;

      // ----- 依頼文言
      var yearStr = '9999';
      var monthStr = '99';

      // 一次評価差戻依頼作成
      this.todoRequestComment = config.TODO_REQUEST_COMMENT_FIRST;
      this.todoRequestComment = this.todoRequestComment.replace(
        'PERIOD_NAME',
        this.periodName
      );
      yearStr = this.backEvalMonth.substring(0, 4);
      monthStr = this.backEvalMonth.substring(4, 6);
      this.todoRequestComment = this.todoRequestComment.replace(
        'YYYY',
        yearStr
      );
      this.todoRequestComment = this.todoRequestComment.replace('MM', monthStr);
      this.todoRequestComment = this.todoRequestComment.replace(
        'X',
        this.userName
      );

      // ----- 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 状態更新リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/second/evaluation/sendback/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            USER_ID: this.userId,
            EVAL_STATUS: evalStatusUpdate,
            EVAL_NO_COMPLETE_SELF: this.evalNoCompleteSelf,
            EVAL_NO_COMPLETE_FIRST: evalNoCompleteFirstUpdate,
            GOAL_EDIT_FLG: config.EDIT_NO,

            TODO_ID: this.todoId,
            TODO_EVAL_KBN: this.todoEvalKbn,
            TODO_USER_ID: this.todoUserId,
            TODO_SEND_DATE: this.todoSendDate,
            TODO_REQUEST_COMMENT: this.todoRequestComment,
            TODO_PERIOD_ID: this.todoPeriodId,
            TODO_EVAL_NO_COMPLETE: this.todoEvalNoComplete,

            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          let msgStr = '';
          if (response.status == 200) {
            msgStr = '一次評価の差戻処理が成功しました。';
            // OK押下後、TOP画面遷移
            this.$refs.asyncdialog.open('info', msgStr);
          }
        })
        .catch((error) => {
          let errStr = '';
          if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION_ERROR + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM_ERROR + error;
            this.$refs.dialog.open('error', errStr);
          }
        })
        .finally(() => {
          // ローディング画像終了
          this.loading = false;
          // ボタン表示
          this.isNotProcess = true;
        });
    },
    sendFixEvaluationInfoRequest() {
      // ##### 修正処理 #####

      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 状態：二次評価中
      var evalStatusUpdate = config.EVAL_STATUS_SECOND_DURING;

      // ##### TODO作成
      this.todoId = this.goalId + this.userId;
      this.todoSendDate = moment().format('YYYYMMDD');
      this.todoEvalKbn = config.TODO_EVAL_KBN_SECOND;
      this.todoUserId = this.secondUserId;

      // 二次評価差戻依頼作成
      this.todoRequestComment = config.TODO_REQUEST_COMMENT_SECOND;
      this.todoRequestComment = this.todoRequestComment.replace(
        'PERIOD_NAME',
        this.periodName
      );
      this.todoRequestComment = this.todoRequestComment.replace(
        'X',
        this.userName
      );

      // ----- 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 状態更新リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/second/evaluation/fix/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            USER_ID: this.userId,
            EVAL_STATUS: evalStatusUpdate,

            TODO_ID: this.todoId,
            TODO_EVAL_KBN: this.todoEvalKbn,
            TODO_USER_ID: this.todoUserId,
            TODO_SEND_DATE: this.todoSendDate,
            TODO_REQUEST_COMMENT: this.todoRequestComment,

            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            msgStr = '二次評価の修正処理が成功しました。';
            // OK押下後、TOP画面遷移
            this.$refs.dialog.open('info', msgStr);

            // 評価データ再取得
            this.get_init_evaluation();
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
    },
    evalConfirm() {
      // 評価情報を取得し、チェック処理を実施
      this.isSendBack = false;
      this.isNotProcess = false;
      this.get_evaluation();
    },
    sendBackConfirm() {
      // ##### 差戻処理 #####
      this.isSendBack = true;
      this.isNotProcess = false;
      var backEvalMonthStr = makeDateFormatStr(
        this.backEvalMonth,
        '年',
        '月',
        ''
      );

      // 差戻メッセージ
      this.confirmMessage =
        backEvalMonthStr + 'の一次評価を差戻してよろしいですか？';

      this.isNotProcess = true;
      // 確認メッセージ表示
      this.$refs.confirm.open();
    },
    sendFixConfirm() {
      // ##### 修正処理 #####

      // 修正メッセージ
      this.confirmMessage =
        this.userName +
        'さんの評価は完了しています。\n' +
        ' 二次評価中の状態に戻してよろしいですか？';

      // 確認メッセージ表示
      this.$refs.confirm.open();
    },
    get_init_evaluation() {
      this.loading = true;
      if (this.userInfo == null) {
        this.$refs.dialog.open(
          'error',
          message.MSG_ERROR_SESSION + message.MSG_ERROR_SESSION_DETAIL
        );
        this.loading = false;
        return;
      }

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/evaluation/primary/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.goalId +
            '/' +
            this.userId
        )
        .then((response) => {
          if (response.data[0] == null) {
            let infoStr = message.MSG_INFO_EVALUATION_NO_DATA;
            this.$refs.dialog.open('info', infoStr);
            return;
          }
          // タイトル設定
          this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
          this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          this.lastConfirmTitle = response.data[0].LAST_CONFIRM_TITLE;
          this.lastConfirmTitleMsg =
            this.lastConfirmTitle + config.MESSAGE_EDIT;

          // 活性制御
          if (
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SECOND_WAIT ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SECOND_DURING
          ) {
            // 5:二次評価待ち、6:二次評価中
            this.isShowFix = false;
          } else if (
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_COMPLETE
          ) {
            // 7:完了
            this.isShowFix = true;
          }

          // 評価完了No.を設定
          this.evalNoCompleteSelf = Number(
            response.data[0].EVAL_NO_COMPLETE_SELF
          );
          this.evalNoCompleteFirst = Number(
            response.data[0].EVAL_NO_COMPLETE_FIRST
          );

          // ----- 差戻年月取得
          var evalNoSendBack = 0;
          // 一次評価完了No.を設定
          evalNoSendBack = Number(response.data[0].EVAL_NO_COMPLETE_FIRST);

          this.backEvalMonth = config.EVAL_MONTH_INIT_VAL;
          if (evalNoSendBack == 1) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_1;
          } else if (evalNoSendBack == 2) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_2;
          } else if (evalNoSendBack == 3) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_3;
          } else if (evalNoSendBack == 4) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_4;
          } else if (evalNoSendBack == 5) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_5;
          } else if (evalNoSendBack == 6) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_6;
          } else if (evalNoSendBack == 7) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_7;
          } else if (evalNoSendBack == 8) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_8;
          } else if (evalNoSendBack == 9) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_9;
          } else if (evalNoSendBack == 10) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_10;
          } else if (evalNoSendBack == 11) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_11;
          } else if (evalNoSendBack == 12) {
            this.backEvalMonth = response.data[0].EVAL_MONTH_12;
          }

          // 期末評価コメント
          this.evalComment = response.data[0].EVAL_COMMENT;
          if (this.evalComment == config.GOAL_EMPTY_STRING) {
            this.evalComment = '';
          }

          // 年度名称
          this.periodName = response.data[0].PERIOD_NAME;
          this.periodId = response.data[0].PERIOD_ID;
          // 評価対象ユーザ名
          this.userName = response.data[0].USER_NAME;
          // 一次評価者ユーザID
          this.firstUserId = response.data[0].FIRST_USER_ID;
          // 一次評価者名
          this.firstUserName = response.data[0].FIRST_USER_NAME;
          // 二次評価者ユーザID
          this.secondUserId = response.data[0].SECOND_USER_ID;
          // 二次評価者名
          this.secondUserName = response.data[0].SECOND_USER_NAME;
          // 最終面談日
          this.lastInterviewDate = response.data[0].LAST_INTERVIEW_DATE;

          // 人間力比率
          this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
          // チャレンジ目標比率
          this.challengeGoalRate = Number(response.data[0].CHALLENGE_GOAL_RATE);
          // 人間力目標
          this.actEmtGoalVal = Number(response.data[0].ACT_EMT_GOAL_VAL);

          // ##### 行動内容評価計算 #####
          if (this.humanPowerRate > 0) {
            // ##### 行動内容1-1
            // 評価点数
            this.actEmt1Goal1CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_1_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_1_WEIGHT1
            );

            // ##### 行動内容1-2
            // 評価点数
            this.actEmt1Goal2CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_1_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_1_WEIGHT2
            );

            // ##### 行動内容2-1
            // 評価点数
            this.actEmt2Goal1CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_2_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_2_WEIGHT1
            );

            // ##### 行動内容2-2
            // 評価点数
            this.actEmt2Goal2CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_2_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_2_WEIGHT2
            );

            // ##### 行動内容3-1
            // 評価点数
            this.actEmt3Goal1CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_3_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_3_WEIGHT1
            );

            // ##### 行動内容3-2
            // 評価点数
            this.actEmt3Goal2CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_3_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_3_WEIGHT2
            );

            // ##### 行動内容4-1
            // 評価点数
            this.actEmt4Goal1CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_4_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_4_WEIGHT1
            );

            // ##### 行動内容4-2
            // 評価点数
            this.actEmt4Goal2CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_4_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_4_WEIGHT2
            );

            // ##### 行動内容5-1
            // 評価点数
            this.actEmt5Goal1CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_5_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_5_WEIGHT1
            );

            // ##### 行動内容5-2
            // 評価点数
            this.actEmt5Goal2CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_5_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_5_WEIGHT2
            );

            // ##### 行動内容6-1
            // 評価点数
            this.actEmt6Goal1CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_6_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_6_WEIGHT1
            );

            // ##### 行動内容6-2
            // 評価点数
            this.actEmt6Goal2CalcScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_6_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_6_WEIGHT2
            );

            //##### 人間力評価点数合計
            this.humanPowerScore = totalActEvlScoreMathFloor(
              this.actEmt1Goal1CalcScore,
              this.actEmt1Goal2CalcScore,
              this.actEmt2Goal1CalcScore,
              this.actEmt2Goal2CalcScore,
              this.actEmt3Goal1CalcScore,
              this.actEmt3Goal2CalcScore,
              this.actEmt4Goal1CalcScore,
              this.actEmt4Goal2CalcScore,
              this.actEmt5Goal1CalcScore,
              this.actEmt5Goal2CalcScore,
              this.actEmt6Goal1CalcScore,
              this.actEmt6Goal2CalcScore
            );
          }

          // ##### チャレンジ目標評価計算 #####
          // 目標1
          this.chgGoalCalcScore1 = calcChgEvlScoreMathFloor(
            response.data[0].CHG_GOAL_1_SECOND_SCORE_TOTAL,
            response.data[0].CHG_GOAL_1_GOAL_VAL,
            response.data[0].CHG_GOAL_1_WEIGHT
          );
          // 目標2
          this.chgGoalCalcScore2 = calcChgEvlScoreMathFloor(
            response.data[0].CHG_GOAL_2_SECOND_SCORE_TOTAL,
            response.data[0].CHG_GOAL_2_GOAL_VAL,
            response.data[0].CHG_GOAL_2_WEIGHT
          );
          // 目標3
          this.chgGoalCalcScore3 = calcChgEvlScoreMathFloor(
            response.data[0].CHG_GOAL_3_SECOND_SCORE_TOTAL,
            response.data[0].CHG_GOAL_3_GOAL_VAL,
            response.data[0].CHG_GOAL_3_WEIGHT
          );
          // 目標4
          this.chgGoalCalcScore4 = calcChgEvlScoreMathFloor(
            response.data[0].CHG_GOAL_4_SECOND_SCORE_TOTAL,
            response.data[0].CHG_GOAL_4_GOAL_VAL,
            response.data[0].CHG_GOAL_4_WEIGHT
          );

          // ##### チャレンジ評価合計
          this.challengePowerScore = totalChgEvlScoreMathFloor(
            this.chgGoalCalcScore1,
            this.chgGoalCalcScore2,
            this.chgGoalCalcScore3,
            this.chgGoalCalcScore4
          );

          //##### 合計点数表示
          var localHumanPowerScore = this.humanPowerScore * 10;
          var localChallengePowerScore = this.challengePowerScore * 10;
          var localEvaluationScore =
            localHumanPowerScore + localChallengePowerScore;
          this.evaluationScore = Math.floor(localEvaluationScore) / 10;

          // ランク設定
          this.getRankSetting();
        })
        .catch((error) => {
          let errStr = '';
          if (error.status == 404) {
            errStr = message.MSG_INFO_ORGANIZATION_NOT_FOUND;
            this.$refs.dialog.open('info', errStr);
          } else if (error.status == 400) {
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
    getRankSetting() {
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

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/rank/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          // ランク設定データ取得
          var rankName = 'ランク設定の該当なし';
          this.isRankSetting = false;
          for (var i = 0; i < response.data.length; i++) {
            var rankScoreStart = Number(response.data[i].RANK_SCORE_START) * 10;
            var rankScoreEnd = Number(response.data[i].RANK_SCORE_END) * 10;
            var finalScore = Number(this.evaluationScore) * 10;
            if (finalScore >= rankScoreStart && finalScore <= rankScoreEnd) {
              rankName = response.data[i].RANK_SETTING_NAME;
              // ランク名表示
              this.isRankSetting = true;
              break;
            }
          }
          // ランク名設定
          this.rankSettingNameUser = rankName;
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
    get_evaluation() {
      this.loading = true;

      if (this.userInfo == null) {
        this.$refs.dialog.open(
          'error',
          message.MSG_ERROR_SESSION + message.MSG_ERROR_SESSION_DETAIL
        );
        this.loading = false;
        return;
      }

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/evaluation/primary/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.goalId +
            '/' +
            this.userId
        )
        .then((response) => {
          if (response.data[0] == null) {
            let infoStr = message.MSG_INFO_EVALUATION_NO_DATA;
            this.$refs.dialog.open('info', infoStr);
            return;
          }

          // 期末評価コメントチェック
          if (!this.evalComment) {
            this.$refs.dialog.open(
              'info',
              '期末評価コメントが入力されていません。\n' +
                ' 入力後、評価確定ボタンをクリックしてください。'
            );
            return;
          }

          var evalCommentMaxLength = config.EVAL_COMMENT_ENTRY_MAX_LENGTH * 3;
          // 期末評価コメント文字数チェック
          if (getStrByteLength(this.evalComment) > evalCommentMaxLength) {
            var infoStr = message.MSG_INFO_TOTAL_GOAL_ENTRY_LENGTH_NG;
            var infoStrReplace = infoStr.replace(/a/g, '期末評価コメント');
            this.$refs.dialog.open('info', infoStrReplace);
            return;
          }

          // 年度名称
          this.periodName = response.data[0].PERIOD_NAME;
          // 評価対象ユーザ名
          this.userName = response.data[0].USER_NAME;

          //----- 二次評価入力チェック
          var hasSecondError = false;
          var secondErrorMessage =
            '二次評価で以下のエラーが発生しています。入力内容の見直しをお願いします。\n\n';

          // 人間力比率が0より大きい場合、行動評価の入力チェック
          if (this.humanPowerRate > 0) {
            if (
              response.data[0].ACT_EMT_1_CONTENT1 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_1_GOAL1_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素1-1 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素1-1の評価が入力されていません。\n';
            }
            if (
              response.data[0].ACT_EMT_1_CONTENT2 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_1_GOAL2_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素1-2 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素1-2の評価が入力されていません。\n';
            }

            if (
              response.data[0].ACT_EMT_2_CONTENT1 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_2_GOAL1_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素2-1 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素2-1の評価が入力されていません。\n';
            }
            if (
              response.data[0].ACT_EMT_2_CONTENT2 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_2_GOAL2_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素2-2 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素2-2の評価が入力されていません。\n';
            }

            if (
              response.data[0].ACT_EMT_3_CONTENT1 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_3_GOAL1_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素3-1 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素3-1の評価が入力されていません。\n';
            }
            if (
              response.data[0].ACT_EMT_3_CONTENT2 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_3_GOAL2_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素3-2 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素3-2の評価が入力されていません。\n';
            }

            if (
              response.data[0].ACT_EMT_4_CONTENT1 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_4_GOAL1_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素4-1 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素4-1の評価が入力されていません。\n';
            }
            if (
              response.data[0].ACT_EMT_4_CONTENT2 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_4_GOAL2_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素4-2 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素4-2の評価が入力されていません。\n';
            }

            if (
              response.data[0].ACT_EMT_5_CONTENT1 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_5_GOAL1_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素5-1 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素5-1の評価が入力されていません。\n';
            }
            if (
              response.data[0].ACT_EMT_5_CONTENT2 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_5_GOAL2_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素5-2 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素5-2の評価が入力されていません。\n';
            }

            if (
              response.data[0].ACT_EMT_6_CONTENT1 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_6_GOAL1_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素6-1 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素6-1の評価が入力されていません。\n';
            }
            if (
              response.data[0].ACT_EMT_6_CONTENT2 != config.GOAL_EMPTY_STRING &&
              response.data[0].ACT_EMT_6_GOAL2_SECOND_SCORE ==
                config.GOAL_INIT_VAL
            ) {
              // 行動要素6-2 未入力
              hasSecondError = true;
              secondErrorMessage =
                secondErrorMessage +
                '・二次評価 行動要素6-2の評価が入力されていません。\n';
            }
          }

          // チャレンジ目標評価入力チェック
          if (
            response.data[0].CHG_GOAL_1_SECOND_SCORE_TOTAL ==
            config.GOAL_INIT_VAL
          ) {
            // チャレンジ目標1 未入力
            hasSecondError = true;
            secondErrorMessage =
              secondErrorMessage +
              '・二次評価 チャレンジ目標1の評価が入力されていません。\n';
          }
          if (
            response.data[0].CHG_GOAL_2_SECOND_SCORE_TOTAL ==
            config.GOAL_INIT_VAL
          ) {
            // チャレンジ目標1 未入力
            hasSecondError = true;
            secondErrorMessage =
              secondErrorMessage +
              '・二次評価 チャレンジ目標2の評価が入力されていません。\n';
          }
          if (
            response.data[0].CHG_GOAL_3_SECOND_SCORE_TOTAL ==
            config.GOAL_INIT_VAL
          ) {
            // チャレンジ目標1 未入力
            hasSecondError = true;
            secondErrorMessage =
              secondErrorMessage +
              '・二次評価 チャレンジ目標3の評価が入力されていません。\n';
          }
          if (
            response.data[0].CHG_GOAL_4_SECOND_SCORE_TOTAL ==
            config.GOAL_INIT_VAL
          ) {
            // チャレンジ目標1 未入力
            hasSecondError = true;
            secondErrorMessage =
              secondErrorMessage +
              '・二次評価 チャレンジ目標4の評価が入力されていません。\n';
          }

          if (hasSecondError) {
            this.$refs.dialog.open('info', secondErrorMessage);
            return;
          }

          this.confirmMessage =
            '二次評価を確定してよろしいですか？\n' +
            ' ※評価確定は集計を行いますので、少々お時間がかかっています。';

          // 確認メッセージ表示
          this.$refs.confirm.open();
        })
        .catch((error) => {
          let errStr = '';
          if (error.status == 404) {
            errStr = message.MSG_INFO_ORGANIZATION_NOT_FOUND;
            this.$refs.dialog.open('info', errStr);
          } else if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM + error;
            this.$refs.dialog.open('error', errStr);
          }
        })
        .finally(() => {
          this.loading = false;
          this.isNotProcess = true;
        });
    },
  },
};
</script>
