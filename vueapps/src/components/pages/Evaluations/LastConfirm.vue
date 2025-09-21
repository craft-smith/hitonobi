<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ lastConfirmTitle }}</template>
    </PageHeader>

    <v-row v-if="isSelfEdit">
      <v-col cols="12" class="pt-0 pb-0 pl-5 pr-0">
        <p>
          <small
            >入力内容を再度確認した後、一次評価を実施して頂く方を選択して、評価確定ボタンをクリックして下さい。</small
          >
        </p>
      </v-col>
    </v-row>
    <v-row v-if="isFirstEdit">
      <v-col cols="12" class="pt-0 pb-0 pl-5 pr-0">
        <p>
          <small
            >入力内容を再度確認した後、評価確定ボタンをクリックして下さい。</small
          >
        </p>
      </v-col>
    </v-row>
    <v-row v-if="isFirstLastEdit">
      <v-col cols="12" class="pt-0 pb-0 pl-5 pr-0">
        <p>
          <small
            >入力内容を再度確認した後、二次評価を実施して頂く方を選択して、評価確定ボタンをクリックして下さい。</small
          >
        </p>
      </v-col>
    </v-row>
    <div v-if="isSelfEdit || isFirstLastEdit">
      <v-row class="text-center px-3">
        <v-col v-if="isDepartmentActive" cols="3" md="3">
          <v-select
            label="部署"
            v-model="departmentSearch"
            item-text="label"
            item-value="value"
            :items="departmentItems"
            dense
            return-object
          />
        </v-col>
        <v-col cols="3" md="3">
          <v-select
            label="優先順位"
            v-model="userRankSearch"
            item-text="label"
            item-value="value"
            :items="userRankItems"
            dense
            return-object
          />
        </v-col>
        <v-col cols="3" md="3">
          <FormInputComponent
            label="氏名"
            v-model="userNameSearch"
            :length="10"
            :counter="10"
          />
        </v-col>
        <v-col class="text-left">
          <Button @click="get_member()" color="primary" v-if="isNotProcess"
            >検索</Button
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-5 pr-0 mb-n5">
          <p>
            <span style="margin-right: 5px">{{ strEvalLevel }}評価者 : </span
            >&nbsp;
            <span v-if="selectUserId === ''" style="margin-left: 5px"
              ><strong style="color: red">選択されていません。</strong></span
            >
            <span v-if="selectUserId !== ''" style="margin-left: 5px"
              ><strong style="color: blue">{{ selectUserName }}</strong>
            </span>
          </p>
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-data-table
            :headers="headers"
            :items="items"
            item-key="USER_AVATER"
            :loading="loading"
            @click:row="clickRow"
            loading-text="読み込み中..."
            no-data-text="評価データは見つかりませんでした。検索条件を変更して再度検索してください。"
            class="elevation-1"
          >
            <template v-slot:[`item.USER_AVATER`]="{ item }">
              <Avatar
                v-if="item.USER_AVATER"
                :src="item.USER_AVATER"
                :size="40"
                class="mr-2"
              />
            </template>
          </v-data-table>
        </v-col>
      </v-row>
    </div>
    <v-row class="text-center px-3" v-if="isEntry">
      <v-col cols="6" md="4" lg="2">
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
        <p>注）修正作業のため、評価確定・差戻ボタンは表示されません。</p>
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
  convertInitScoreVal,
  makeActTotalScore,
  makeDateFormatStr,
  calcAvarageScoreMathFloor,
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
    completeNo: {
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

      lastConfirmTitle: '',
      lastConfirmTitleMsg: '',

      humanPowerTitle: '',
      challengeGoalTitle: '',
      totalTargetTitle: '',
      commentTitle: '',

      isEdit: false,
      isEntry: false,
      isDepartmentActive: true,
      isSelfEdit: false,
      isFirstEdit: false,
      isFirstLastEdit: false,
      isSendBack: false, // 差戻フラグ
      confirmMessage: null,
      departmentSearch: {},
      departmentItems: [],
      userRankSearch: {},
      userRankItems: [],
      userRank: '',
      userNameSearch: '',
      selectUserId: '',
      selectUserName: '',
      items: [],
      headers: [
        { text: '', align: 'center', value: 'USER_AVATER', width: '10%' },
        { text: '氏名', value: 'USER_NAME', width: '30%' },
        { text: '部署', value: 'DEPARTMENT_NAME', width: '30%' },
        { text: '役職', value: 'POSITION_NAME', width: '30%' },
      ],

      evalNoCurrentSelf: 0,
      evalNoCurrentFirst: 0,
      evalNum: 0,

      // 人間力比率(0の場合は人間力の入力なし)
      humanPowerRate: 0,

      actEmt1Content1: '',
      actEmt1Content2: '',
      actEmt2Content1: '',
      actEmt2Content2: '',
      actEmt3Content1: '',
      actEmt3Content2: '',
      actEmt4Content1: '',
      actEmt4Content2: '',
      actEmt5Content1: '',
      actEmt5Content2: '',
      actEmt6Content1: '',
      actEmt6Content2: '',

      //----- チェックする値
      // 総合目標
      totalGo1l1Content: '',
      totalGo1l2Content: '',
      totalGo1l3Content: '',

      // 行動目標の評価
      actEmt1Goal1SelfScore: 0,
      actEmt1Goal2SelfScore: 0,
      actEmt2Goal1SelfScore: 0,
      actEmt2Goal2SelfScore: 0,
      actEmt3Goal1SelfScore: 0,
      actEmt3Goal2SelfScore: 0,
      actEmt4Goal1SelfScore: 0,
      actEmt4Goal2SelfScore: 0,
      actEmt5Goal1SelfScore: 0,
      actEmt5Goal2SelfScore: 0,
      actEmt6Goal1SelfScore: 0,
      actEmt6Goal2SelfScore: 0,

      actEmt1Goal1FirstScore: 0,
      actEmt1Goal2FirstScore: 0,
      actEmt2Goal1FirstScore: 0,
      actEmt2Goal2FirstScore: 0,
      actEmt3Goal1FirstScore: 0,
      actEmt3Goal2FirstScore: 0,
      actEmt4Goal1FirstScore: 0,
      actEmt4Goal2FirstScore: 0,
      actEmt5Goal1FirstScore: 0,
      actEmt5Goal2FirstScore: 0,
      actEmt6Goal1FirstScore: 0,
      actEmt6Goal2FirstScore: 0,

      // チャレンジ目標の内容
      chgGoal1Content: '',
      chgGoal2Content: '',
      chgGoal3Content: '',
      chgGoal4Content: '',

      // チャレンジ目標の評価
      chgGoal1SelfScore: 0,
      chgGoal2SelfScore: 0,
      chgGoal3SelfScore: 0,
      chgGoal4SelfScore: 0,

      chgGoal1FirstScore: 0,
      chgGoal2FirstScore: 0,
      chgGoal3FirstScore: 0,
      chgGoal4FirstScore: 0,

      // チャレンジ目標の合計
      chgGoal1SelfScoreTotal: 0,
      chgGoal2SelfScoreTotal: 0,
      chgGoal3SelfScoreTotal: 0,
      chgGoal4SelfScoreTotal: 0,

      chgGoal1FirstScoreTotal: 0,
      chgGoal2FirstScoreTotal: 0,
      chgGoal3FirstScoreTotal: 0,
      chgGoal4FirstScoreTotal: 0,

      // 課題内容
      taskSelf1Content: '',
      taskSelf2Content: '',
      taskSelf3Content: '',

      taskManage1Content: '',
      taskManage2Content: '',
      taskManage3Content: '',

      // 年度名称
      periodName: '',
      periodId: '',
      // 評価対象ユーザ名
      userName: '',

      // 評価年月
      nowEvalMonth: config.EVAL_MONTH_INIT_VAL,
      nextEvalMonth: config.EVAL_MONTH_INIT_VAL,
      backEvalMonth: config.EVAL_MONTH_INIT_VAL,

      //----- 更新する値(評価テーブル)
      // 状態
      evalStatus: '',
      // 自己評価完了No.
      evalNoCompleteSelf: 0,
      // 一次評価完了No.
      evalNoCompleteFirst: 0,
      // 目標編集フラグ(状態が[1:自己評価待ち]、[2:自己評価中]の場合にのみ[0:編集許可]を設定)
      goalEditFlg: 0,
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
      // 行動目標合計
      actEmt1Goal1SelfScoreTotal: 0,
      actEmt1Goal2SelfScoreTotal: 0,
      actEmt2Goal1SelfScoreTotal: 0,
      actEmt2Goal2SelfScoreTotal: 0,
      actEmt3Goal1SelfScoreTotal: 0,
      actEmt3Goal2SelfScoreTotal: 0,
      actEmt4Goal1SelfScoreTotal: 0,
      actEmt4Goal2SelfScoreTotal: 0,
      actEmt5Goal1SelfScoreTotal: 0,
      actEmt5Goal2SelfScoreTotal: 0,
      actEmt6Goal1SelfScoreTotal: 0,
      actEmt6Goal2SelfScoreTotal: 0,
      actEmt1Goal1FirstScoreTotal: 0,
      actEmt1Goal2FirstScoreTotal: 0,
      actEmt2Goal1FirstScoreTotal: 0,
      actEmt2Goal2FirstScoreTotal: 0,
      actEmt3Goal1FirstScoreTotal: 0,
      actEmt3Goal2FirstScoreTotal: 0,
      actEmt4Goal1FirstScoreTotal: 0,
      actEmt4Goal2FirstScoreTotal: 0,
      actEmt5Goal1FirstScoreTotal: 0,
      actEmt5Goal2FirstScoreTotal: 0,
      actEmt6Goal1FirstScoreTotal: 0,
      actEmt6Goal2FirstScoreTotal: 0,
      // 二次評価
      actEmt1Goal1SecondScore: config.GOAL_INIT_VAL,
      actEmt1Goal2SecondScore: config.GOAL_INIT_VAL,
      actEmt2Goal1SecondScore: config.GOAL_INIT_VAL,
      actEmt2Goal2SecondScore: config.GOAL_INIT_VAL,
      actEmt3Goal1SecondScore: config.GOAL_INIT_VAL,
      actEmt3Goal2SecondScore: config.GOAL_INIT_VAL,
      actEmt4Goal1SecondScore: config.GOAL_INIT_VAL,
      actEmt4Goal2SecondScore: config.GOAL_INIT_VAL,
      actEmt5Goal1SecondScore: config.GOAL_INIT_VAL,
      actEmt5Goal2SecondScore: config.GOAL_INIT_VAL,
      actEmt6Goal1SecondScore: config.GOAL_INIT_VAL,
      actEmt6Goal2SecondScore: config.GOAL_INIT_VAL,
      // チャレンジ目標合計
      chgGoal1SelfTotalScore: 0,
      chgGoal2SelfTotalScore: 0,
      chgGoal3SelfTotalScore: 0,
      chgGoal4SelfTotalScore: 0,
      chgGoal1FirstTotalScore: 0,
      chgGoal2FirstTotalScore: 0,
      chgGoal3FirstTotalScore: 0,
      chgGoal4FirstTotalScore: 0,
      // 二次評価
      chgGoal1SecondScore: config.GOAL_INIT_VAL,
      chgGoal2SecondScore: config.GOAL_INIT_VAL,
      chgGoal3SecondScore: config.GOAL_INIT_VAL,
      chgGoal4SecondScore: config.GOAL_INIT_VAL,

      // 最終評価
      humanPowerScore: 0,
      challengeGoalScore: 0,
      evaluationScore: 0,

      //----- 更新する値(Todoテーブル)
      todoId: '',
      todoEvalKbn: '',
      todoUserId: '',
      todoSendDate: '',
      todoRequestComment: '',
      todoPeriodId: '',
      todoEvalNoComplete: 0,

      // 評価者選択スタイル
      strEvalLevel: '',
      isNotProcess: true,
    };
  },
  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    // 初期化
    this.selectUserId = '';
    this.selectUserName = '';
    this.selected = [];
    this.isNotProcess = true;

    // 活性制御
    if (this.evalKind == config.EVAL_KIND_SELF) {
      // 自己評価
      this.isSelfEdit = true;
      this.isFirstEdit = false;
      this.strEvalLevel = '一次';
    } else if (this.evalKind == config.EVAL_KIND_FIRST) {
      // 一次評価
      this.isSelfEdit = false;
      this.isFirstEdit = true;
      this.strEvalLevel = '二次';
    }

    // ユーザランク設定
    if (userInfo) {
      this.userRank = userInfo.USER_RANK;
    }

    // 評価確定、差戻ボタン表示/非表示制御
    this.isEntry = false;
    if (this.entryKind == config.ENTRY_KIND_ENTRY) {
      this.isEntry = true;
    }

    // ユーザランク情報の設定
    //this.get_userRank();
    // 部署情報の設定
    this.get_department();
    // 評価情報の取得
    this.get_init_evaluation();
  },
  methods: {
    saveSendBack() {
      this.$emit('saveDraft');
    },
    asyncDialogBack() {
      // TOP画面遷移処理
      this.$router.push({ name: 'Top' });
    },
    clickRow(item) {
      if (item.USER_ID == this.selectUserId) {
        // 選択者が同じ場合は処理終了
        return;
      } else {
        this.selectUserId = item.USER_ID;
        this.selectUserName = item.USER_NAME;
      }
      this.get_member_select();
    },

    async editEvaluationInfo() {
      // 処理中はボタン非表示
      this.isNotProcess = false;

      // ローディング画像表示
      this.loading = true;

      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/login/user/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID
        )
        .then((response) => {
          // 評価データ取得
          if (response.status == 200) {
            if (response.data[0].USER_RANK != this.userInfo.USER_RANK) {
              this.$refs.dialog.open(
                'info',
                'Hitonobiを操作しているスタッフ様の等級が変更されています。\n' +
                  ' 操作で不具合が発生する可能性があるため、Hitonobiからログアウトしてください。'
              );
              return;
            } else {
              if (this.isSendBack) {
                // 差戻処理
                this.sendBackEvaluationInfoRequest();
              } else {
                // 状態更新
                this.editEvaluationInfoRequest();
              }
            }
          }
        })
        .catch((error) => {
          let errStr = '';
          if (error.response.status == 400) {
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
    editEvaluationInfoRequest() {
      // ##### 確定処理 #####

      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      let evalNoCompleteSelfUpdate = this.evalNoCompleteSelf;
      let evalNoCompleteFirstUpdate = this.evalNoCompleteFirst;
      // 評価完了No
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価の場合
        evalNoCompleteSelfUpdate = evalNoCompleteSelfUpdate + 1;
      } else {
        // 一次評価の場合
        evalNoCompleteFirstUpdate = evalNoCompleteFirstUpdate + 1;
      }

      // 最終面談日
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価で且つ評価1回目の場合は初期値設定
        if (this.evalNoCompleteSelf == 0) {
          this.lastInterviewDate = config.GOAL_EMPTY_STRING;
        }
      } else {
        // 一次評価の場合はシステム日付設定
        this.lastInterviewDate = moment().format('YYYYMMDD');
      }

      // ----- 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 状態更新リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/self/evaluation/confirm/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            USER_ID: this.userId,
            EVAL_STATUS: this.evalStatus,
            EVAL_NO_COMPLETE_SELF: evalNoCompleteSelfUpdate,
            EVAL_NO_COMPLETE_FIRST: evalNoCompleteFirstUpdate,
            GOAL_EDIT_FLG: this.goalEditFlg,
            FIRST_USER_ID: this.firstUserId,
            FIRST_USER_NAME: this.firstUserName,
            SECOND_USER_ID: this.secondUserId,
            SECOND_USER_NAME: this.secondUserName,
            LAST_INTERVIEW_DATE: this.lastInterviewDate,

            ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL: this.actEmt1Goal1SelfScoreTotal,
            ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL: this.actEmt1Goal2SelfScoreTotal,
            ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL: this.actEmt2Goal1SelfScoreTotal,
            ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL: this.actEmt2Goal2SelfScoreTotal,
            ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL: this.actEmt3Goal1SelfScoreTotal,
            ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL: this.actEmt3Goal2SelfScoreTotal,
            ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL: this.actEmt4Goal1SelfScoreTotal,
            ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL: this.actEmt4Goal2SelfScoreTotal,
            ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL: this.actEmt5Goal1SelfScoreTotal,
            ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL: this.actEmt5Goal2SelfScoreTotal,
            ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL: this.actEmt6Goal1SelfScoreTotal,
            ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL: this.actEmt6Goal2SelfScoreTotal,

            ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL: this.actEmt1Goal1FirstScoreTotal,
            ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL: this.actEmt1Goal2FirstScoreTotal,
            ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL: this.actEmt2Goal1FirstScoreTotal,
            ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL: this.actEmt2Goal2FirstScoreTotal,
            ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL: this.actEmt3Goal1FirstScoreTotal,
            ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL: this.actEmt3Goal2FirstScoreTotal,
            ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL: this.actEmt4Goal1FirstScoreTotal,
            ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL: this.actEmt4Goal2FirstScoreTotal,
            ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL: this.actEmt5Goal1FirstScoreTotal,
            ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL: this.actEmt5Goal2FirstScoreTotal,
            ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL: this.actEmt6Goal1FirstScoreTotal,
            ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL: this.actEmt6Goal2FirstScoreTotal,

            ACT_EMT_1_GOAL1_SECOND_SCORE: this.actEmt1Goal1SecondScore,
            ACT_EMT_1_GOAL2_SECOND_SCORE: this.actEmt1Goal2SecondScore,
            ACT_EMT_2_GOAL1_SECOND_SCORE: this.actEmt2Goal1SecondScore,
            ACT_EMT_2_GOAL2_SECOND_SCORE: this.actEmt2Goal2SecondScore,
            ACT_EMT_3_GOAL1_SECOND_SCORE: this.actEmt3Goal1SecondScore,
            ACT_EMT_3_GOAL2_SECOND_SCORE: this.actEmt3Goal2SecondScore,
            ACT_EMT_4_GOAL1_SECOND_SCORE: this.actEmt4Goal1SecondScore,
            ACT_EMT_4_GOAL2_SECOND_SCORE: this.actEmt4Goal2SecondScore,
            ACT_EMT_5_GOAL1_SECOND_SCORE: this.actEmt5Goal1SecondScore,
            ACT_EMT_5_GOAL2_SECOND_SCORE: this.actEmt5Goal2SecondScore,
            ACT_EMT_6_GOAL1_SECOND_SCORE: this.actEmt6Goal1SecondScore,
            ACT_EMT_6_GOAL2_SECOND_SCORE: this.actEmt6Goal2SecondScore,

            CHG_GOAL_1_SELF_SCORE_TOTAL: this.chgGoal1SelfTotalScore,
            CHG_GOAL_2_SELF_SCORE_TOTAL: this.chgGoal2SelfTotalScore,
            CHG_GOAL_3_SELF_SCORE_TOTAL: this.chgGoal3SelfTotalScore,
            CHG_GOAL_4_SELF_SCORE_TOTAL: this.chgGoal4SelfTotalScore,

            CHG_GOAL_1_FIRST_SCORE_TOTAL: this.chgGoal1FirstTotalScore,
            CHG_GOAL_2_FIRST_SCORE_TOTAL: this.chgGoal2FirstTotalScore,
            CHG_GOAL_3_FIRST_SCORE_TOTAL: this.chgGoal3FirstTotalScore,
            CHG_GOAL_4_FIRST_SCORE_TOTAL: this.chgGoal4FirstTotalScore,

            CHG_GOAL_1_SECOND_SCORE_TOTAL: this.chgGoal1SecondScore,
            CHG_GOAL_2_SECOND_SCORE_TOTAL: this.chgGoal2SecondScore,
            CHG_GOAL_3_SECOND_SCORE_TOTAL: this.chgGoal3SecondScore,
            CHG_GOAL_4_SECOND_SCORE_TOTAL: this.chgGoal4SecondScore,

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
            if (this.evalKind == config.EVAL_KIND_SELF) {
              // 自己評価
              msgStr = '自己評価の確定処理が成功しました。';
            } else {
              // 一次評価
              msgStr = '一次評価の確定処理が成功しました。';
            }
            this.$refs.asyncdialog.open('info', msgStr);
            // TOP画面遷移処理
            //this.$router.push({ name: 'Top' });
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
          /*
          // ボタン表示
          this.isNotProcess = true;
          */
        });
    },
    sendBackEvaluationInfoRequest() {
      // ##### 差戻処理 #####

      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      var evalStatusUpdate = config.EVAL_STATUS_SELF_WAIT;
      var evalNoCompleteSelfUpdate = this.evalNoCompleteSelf;
      var evalNoCompleteFirstUpdate = this.evalNoCompleteFirst;

      // ----- 状態、評価完了No
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価差戻の場合
        evalStatusUpdate = config.EVAL_STATUS_FIRST_DURING; // 一次評価中
        evalNoCompleteFirstUpdate = evalNoCompleteFirstUpdate - 1;
      } else {
        // 一次評価差戻の場合
        evalStatusUpdate = config.EVAL_STATUS_SELF_DURING; // 自己評価中
        evalNoCompleteSelfUpdate = evalNoCompleteSelfUpdate - 1;
      }

      // ----- 目標編集フラグ
      var goalEditFlgUpdate = config.EDIT_NO;
      if (
        evalNoCompleteSelfUpdate == 0 &&
        evalStatusUpdate == config.EVAL_STATUS_SELF_DURING
      ) {
        // 自己評価完了No.が[0]で、且つ、状態が[2:自己評価中]の場合
        goalEditFlgUpdate = config.EDIT_OK;
      }

      // ##### TODO作成
      this.todoId = this.goalId + this.userId;
      this.todoSendDate = moment().format('YYYYMMDD');
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価
        this.todoEvalKbn = config.TODO_EVAL_KBN_FIRST;
        this.todoUserId = this.firstUserId;
        this.todoEvalNoComplete = evalNoCompleteFirstUpdate;
      } else {
        // 一次評価
        this.todoEvalKbn = config.TODO_EVAL_KBN_SELF;
        this.todoUserId = this.userId;
        this.todoEvalNoComplete = evalNoCompleteSelfUpdate;
      }
      // ----- 依頼文言
      var yearStr = '9999';
      var monthStr = '99';
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価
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
        this.todoRequestComment = this.todoRequestComment.replace(
          'MM',
          monthStr
        );
        this.todoRequestComment = this.todoRequestComment.replace(
          'X',
          this.userName
        );
      } else {
        // 一次評価
        this.todoRequestComment = config.TODO_REQUEST_COMMENT_SELF;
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
        this.todoRequestComment = this.todoRequestComment.replace(
          'MM',
          monthStr
        );
      }

      // ----- 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 状態更新リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/self/evaluation/sendback/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            USER_ID: this.userId,
            EVAL_STATUS: evalStatusUpdate,
            EVAL_NO_COMPLETE_SELF: evalNoCompleteSelfUpdate,
            EVAL_NO_COMPLETE_FIRST: evalNoCompleteFirstUpdate,
            GOAL_EDIT_FLG: goalEditFlgUpdate,

            TODO_ID: this.todoId,
            TODO_EVAL_KBN: this.todoEvalKbn,
            TODO_USER_ID: this.todoUserId,
            TODO_SEND_DATE: this.todoSendDate,
            TODO_REQUEST_COMMENT: this.todoRequestComment,
            TODO_PERIOD_ID: this.periodId,
            TODO_EVAL_NO_COMPLETE: this.todoEvalNoComplete,

            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          let msgStr = '';
          if (response.status == 200) {
            if (this.evalKind == config.EVAL_KIND_SELF) {
              // 自己評価
              msgStr = '一次評価の差戻処理が成功しました。';
            } else {
              // 一次評価
              msgStr = '自己評価の差戻処理が成功しました。';
            }
            this.$refs.asyncdialog.open('info', msgStr);
            // TOP画面遷移処理
            //this.$router.push({ name: 'Top' });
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
          /*
          // ボタン表示
          this.isNotProcess = true;
          */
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
      if (this.backEvalMonth == config.EVAL_MONTH_INIT_VAL) {
        // 初回の自己評価
        this.$refs.dialog.open(
          'info',
          '初回の自己評価のため、差戻処理を行うことができません。'
        );
        return;
      }

      var backEvalMonthStr = makeDateFormatStr(
        this.backEvalMonth,
        '年',
        '月',
        ''
      );

      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価
        this.confirmMessage =
          backEvalMonthStr + 'の一次評価を差戻してよろしいですか？';
      } else {
        // 一次評価
        this.confirmMessage =
          backEvalMonthStr + 'の自己評価を差戻してよろしいですか？';
      }

      this.isNotProcess = true;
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
          // 年度名称
          this.periodName = response.data[0].PERIOD_NAME;
          this.periodId = response.data[0].PERIOD_ID;
          // 評価対象ユーザ名
          this.userName = response.data[0].USER_NAME;
          // 一次評価者設定
          this.firstUserId = response.data[0].FIRST_USER_ID;
          this.firstUserName = response.data[0].FIRST_USER_NAME;
          // 最終面談日設定
          this.lastInterviewDate = response.data[0].LAST_INTERVIEW_DATE;

          // タイトル設定
          this.lastConfirmTitle = response.data[0].LAST_CONFIRM_TITLE;
          this.lastConfirmTitleMsg =
            this.lastConfirmTitle + config.MESSAGE_EDIT;

          this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
          this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          this.totalTargetTitle = response.data[0].TOTAL_TARGET_TITLE;
          this.lastConfirmTitle = response.data[0].LAST_CONFIRM_TITLE;

          // 評価完了No.を設定
          this.evalNoCompleteSelf = Number(
            response.data[0].EVAL_NO_COMPLETE_SELF
          );
          this.evalNoCompleteFirst = Number(
            response.data[0].EVAL_NO_COMPLETE_FIRST
          );

          // ----- 一次評価の最終月判定
          if (this.evalKind == config.EVAL_KIND_FIRST) {
            // 一次評価の場合
            var evalNum = Number(response.data[0].EVAL_NUM);
            var evalNoCompleteFirst =
              Number(response.data[0].EVAL_NO_COMPLETE_FIRST) + 1;
            if (
              evalNum == evalNoCompleteFirst &&
              evalNum == this.evalNoCompleteSelf
            ) {
              // 最終月((一次評価完了No. + 1) = 評価回数 AND 自己評価完了No. = 評価回数)の場合
              this.isFirstLastEdit = true;
              this.isFirstEdit = false;
            } else {
              // 最終月以外の場合
              this.isFirstLastEdit = false;
            }
          } else {
            // 上記以外
            this.isFirstLastEdit = false;
          }

          // ----- ユーザランク情報の設定
          this.get_userRank();

          // ----- 差戻年月取得
          var evalNoSendBack = 0;
          if (this.evalKind == config.EVAL_KIND_SELF) {
            // 自己評価の場合、一次評価完了No.を設定
            evalNoSendBack = Number(response.data[0].EVAL_NO_COMPLETE_FIRST);
          } else {
            // 一次評価の場合、自己評価完了No.を設定
            evalNoSendBack = Number(response.data[0].EVAL_NO_COMPLETE_SELF);
          }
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

          // 評価対象者検索
          if (this.evalKind == config.EVAL_KIND_SELF) {
            // 自己評価で、且つ、自己評価完了No.が1回以上の場合
            if (this.evalNoCompleteSelf > 0) {
              this.secondUserId = this.firstUserId;
              this.get_member_init();
            }
          }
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

          //----- 初期チェック追加(評価の途中で評価内容を変更された場合のチェック) 2025.1.12 START
          //---- 行動内容チェック
          // タイトル
          let humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
          if (!humanPowerTitle) {
            this.$refs.dialog.open(
              'info',
              '行動内容のタイトルが未入力です。\n' +
                ' タイトルを入力するよう、管理者様に依頼してください。'
            );
            return;
          }
          // ウェイト
          let humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
          if (humanPowerRate > 0) {
            let actEmt1Weight1 = Number(response.data[0].ACT_EMT_1_WEIGHT1);
            let actEmt1Weight2 = Number(response.data[0].ACT_EMT_1_WEIGHT2);
            let actEmt2Weight1 = Number(response.data[0].ACT_EMT_2_WEIGHT1);
            let actEmt2Weight2 = Number(response.data[0].ACT_EMT_2_WEIGHT2);
            let actEmt3Weight1 = Number(response.data[0].ACT_EMT_3_WEIGHT1);
            let actEmt3Weight2 = Number(response.data[0].ACT_EMT_3_WEIGHT2);
            let actEmt4Weight1 = Number(response.data[0].ACT_EMT_4_WEIGHT1);
            let actEmt4Weight2 = Number(response.data[0].ACT_EMT_4_WEIGHT2);
            let actEmt5Weight1 = Number(response.data[0].ACT_EMT_5_WEIGHT1);
            let actEmt5Weight2 = Number(response.data[0].ACT_EMT_5_WEIGHT2);
            let actEmt6Weight1 = Number(response.data[0].ACT_EMT_6_WEIGHT1);
            let actEmt6Weight2 = Number(response.data[0].ACT_EMT_6_WEIGHT2);

            let humanPowerTotal =
              actEmt1Weight1 +
              actEmt1Weight2 +
              actEmt2Weight1 +
              actEmt2Weight2 +
              actEmt3Weight1 +
              actEmt3Weight2 +
              actEmt4Weight1 +
              actEmt4Weight2 +
              actEmt5Weight1 +
              actEmt5Weight2 +
              actEmt6Weight1 +
              actEmt6Weight2;

            if (humanPowerRate != humanPowerTotal) {
              this.$refs.dialog.open(
                'info',
                '行動内容ウェイトの合計が' +
                  humanPowerRate +
                  'でありません。\n' +
                  ' 各行動内容のウェイトの合計が' +
                  humanPowerRate +
                  'となるよう、管理者様に依頼してください。'
              );
              return;
            }
          }

          //----- チャレンジ目標チェック
          // タイトル
          let challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          if (
            !challengeGoalTitle ||
            challengeGoalTitle == config.GOAL_EMPTY_STRING
          ) {
            this.$refs.dialog.open(
              'info',
              'チャレンジ目標のタイトルが未入力です。\n' +
                ' タイトルを入力するよう、管理者様に依頼してください。'
            );
            return;
          }
          // 凡例
          let challengeGoalGuide = response.data[0].CHALLENGE_GOAL_GUIDE;
          if (
            !challengeGoalGuide ||
            challengeGoalGuide == config.GOAL_EMPTY_STRING
          ) {
            this.$refs.dialog.open(
              'info',
              'チャレンジ目標の凡例が未入力です。\n' +
                ' 凡例を入力するよう、管理者様に依頼してください。'
            );
            return;
          }

          if (response.data[0].CHG_GOAL_1_CONTENT == config.GOAL_EMPTY_STRING) {
            this.$refs.dialog.open(
              'info',
              this.challengeGoalTitle +
                'の入力が不足しています。\n' +
                ' ' +
                this.challengeGoalTitle +
                'は最大4つ、最小で1つを追加するよう、管理者様に依頼してください。'
            );
            return;
          }
          // ウェイト
          let challengeGoalRate = Number(response.data[0].CHALLENGE_GOAL_RATE);
          let chgGoal1Weight = Number(response.data[0].CHG_GOAL_1_WEIGHT);
          let chgGoal2Weight = Number(response.data[0].CHG_GOAL_2_WEIGHT);
          let chgGoal3Weight = Number(response.data[0].CHG_GOAL_3_WEIGHT);
          let chgGoal4Weight = Number(response.data[0].CHG_GOAL_4_WEIGHT);

          let challengeGoalTotal =
            chgGoal1Weight + chgGoal2Weight + chgGoal3Weight + chgGoal4Weight;
          if (challengeGoalRate != challengeGoalTotal) {
            this.$refs.dialog.open(
              'info',
              'チャレンジ目標ウェイトの合計が' +
                challengeGoalRate +
                'でありません。\n' +
                ' 各チャレンジ目標のウェイトの合計が' +
                challengeGoalRate +
                'となるよう、管理者様に依頼してください。'
            );
            return;
          }

          //----- 総合目標、他チェック
          // 総合目標タイトル
          let totalGoalTitle1 = response.data[0].TOTAL_GOAL_TITLE_1;
          let totalGoalTitle2 = response.data[0].TOTAL_GOAL_TITLE_2;
          let totalGoalTitle3 = response.data[0].TOTAL_GOAL_TITLE_3;
          if (!totalGoalTitle1 || !totalGoalTitle2 || !totalGoalTitle3) {
            this.$refs.dialog.open(
              'info',
              '総合目標タイトル1～3のいずれかが未入力です。\n' +
                ' 総合目標タイトルを入力するよう、管理者様に依頼してください。'
            );
            return;
          }
          // 課題自己タイトル
          let taskSelfTitle1 = response.data[0].TASK_SELF_TITLE_1;
          let taskSelfTitle2 = response.data[0].TASK_SELF_TITLE_2;
          let taskSelfTitle3 = response.data[0].TASK_SELF_TITLE_3;
          if (!taskSelfTitle1 || !taskSelfTitle2 || !taskSelfTitle3) {
            this.$refs.dialog.open(
              'info',
              '課題自己タイトル1～3のいずれかが未入力です。\n' +
                ' 課題自己タイトルを入力するよう、管理者様に依頼してください。'
            );
            return;
          }
          // 課題管理タイトル
          let taskManageTitle1 = response.data[0].TASK_MANAGE_TITLE_1;
          let taskManageTitle2 = response.data[0].TASK_MANAGE_TITLE_2;
          let taskManageTitle3 = response.data[0].TASK_MANAGE_TITLE_3;
          if (!taskManageTitle1 || !taskManageTitle2 || !taskManageTitle3) {
            this.$refs.dialog.open(
              'info',
              '課題管理タイトル1～3のいずれかが未入力です。\n' +
                ' 課題管理タイトルを入力するよう、管理者様に依頼してください。'
            );
            return;
          }
          //----- 初期チェック追加(評価の途中で評価内容を変更された場合のチェック) 2025.1.12 END

          // 年度名称
          this.periodName = response.data[0].PERIOD_NAME;
          // 評価対象ユーザ名
          this.userName = response.data[0].USER_NAME;

          // 評価確定チェック
          if (this.evalKind == config.EVAL_KIND_SELF) {
            // 自己評価の場合
            if (
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_SELF_WAIT &&
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_SELF_DURING
            ) {
              // 自己評価確定済み
              this.$refs.dialog.open(
                'info',
                '自己評価は確定済みです。\n' +
                  ' 評価を確定する処理を行うことができません。'
              );
              return;
            }
            // 評価番号設定
            this.evalNoCurrentSelf =
              Number(response.data[0].EVAL_NO_COMPLETE_SELF) + 1;
            this.evalNoCompleteSelf = Number(
              response.data[0].EVAL_NO_COMPLETE_SELF
            );
            this.evalNoCompleteFirst = Number(
              response.data[0].EVAL_NO_COMPLETE_FIRST
            );
          } else {
            // 一次評価の場合
            if (
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_FIRST_WAIT &&
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_FIRST_DURING
            ) {
              // 一次評価確定済み
              this.$refs.dialog.open(
                'info',
                '一次評価は確定済みです。\n' +
                  ' 評価を確定する処理を行うことができません。'
              );
              return;
            }
            // 評価番号設定
            this.evalNoCurrentFirst =
              Number(response.data[0].EVAL_NO_COMPLETE_FIRST) + 1;
            this.evalNoCompleteSelf = Number(
              response.data[0].EVAL_NO_COMPLETE_SELF
            );
            this.evalNoCompleteFirst = Number(
              response.data[0].EVAL_NO_COMPLETE_FIRST
            );
          }

          // 評価回数を設定
          this.evalNum = Number(response.data[0].EVAL_NUM);

          // 人間力比率
          this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
          if (this.humanPowerRate > 0) {
            // 人間力比率が0より大きい場合
            this.actEmt1Content1 = response.data[0].ACT_EMT_1_CONTENT1;
            this.actEmt1Content2 = response.data[0].ACT_EMT_1_CONTENT2;
            this.actEmt2Content1 = response.data[0].ACT_EMT_2_CONTENT1;
            this.actEmt2Content2 = response.data[0].ACT_EMT_2_CONTENT2;
            this.actEmt3Content1 = response.data[0].ACT_EMT_3_CONTENT1;
            this.actEmt3Content2 = response.data[0].ACT_EMT_3_CONTENT2;
            this.actEmt4Content1 = response.data[0].ACT_EMT_4_CONTENT1;
            this.actEmt4Content2 = response.data[0].ACT_EMT_4_CONTENT2;
            this.actEmt5Content1 = response.data[0].ACT_EMT_5_CONTENT1;
            this.actEmt5Content2 = response.data[0].ACT_EMT_5_CONTENT2;
            this.actEmt6Content1 = response.data[0].ACT_EMT_6_CONTENT1;
            this.actEmt6Content2 = response.data[0].ACT_EMT_6_CONTENT2;
          }

          if (this.evalKind == config.EVAL_KIND_SELF) {
            //----- 自己評価
            if (this.selected[0] == null) {
              // 自己評価で評価者未選択
              this.$refs.dialog.open(
                'info',
                '一次評価者が選択されていません。\n' +
                  ' 選択後、評価確定ボタンをクリックしてください。'
              );
              return;
            }

            // 自己評価値設定
            this.decideSelfValue(response.data[0], this.evalNoCurrentSelf);
            var hasSelfError = false;
            var selfErrorMessage =
              '自己評価で以下のエラーが発生しています。入力内容の見直しをお願いします。\n\n';

            // 総合目標入力値チェック
            if (this.totalGo1l1Content == config.GOAL_EMPTY_STRING) {
              // 総合目標1未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・' +
                this.totalTargetTitle +
                '1が入力されていません。\n';
            }
            if (!this.totalGo1l2Content == config.GOAL_EMPTY_STRING) {
              // 総合目標2未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・' +
                this.totalTargetTitle +
                '2が入力されていません。\n';
            }
            if (!this.totalGo1l3Content == config.GOAL_EMPTY_STRING) {
              // 総合目標3未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・' +
                this.totalTargetTitle +
                '3が入力されていません。\n';
            }

            // 人間力比率が0より大きい場合、行動評価の入力チェック
            if (this.humanPowerRate > 0) {
              if (
                this.actEmt1Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt1Goal1SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素1-1 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '1-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt1Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt1Goal2SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素1-2 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '1-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt2Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt2Goal1SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素2-1 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '2-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt2Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt2Goal2SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素2-2 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '2-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt3Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt3Goal1SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素3-1 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '3-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt3Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt3Goal2SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素3-2 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '3-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt4Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt4Goal1SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素4-1 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '4-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt4Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt4Goal2SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素4-2 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '4-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt5Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt5Goal1SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素5-1 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '5-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt5Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt5Goal2SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素5-2 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '5-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt6Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt6Goal1SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素6-1 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '6-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt6Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt6Goal2SelfScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素6-2 未入力
                hasSelfError = true;
                selfErrorMessage =
                  selfErrorMessage +
                  '・自己評価 ' +
                  this.humanPowerTitle +
                  '6-2の評価が入力されていません。\n';
              }
            }

            // チャレンジ目標評価入力チェック

            // チャレンジ目標設定
            this.chgGoal1Content = response.data[0].CHG_GOAL_1_CONTENT;
            this.chgGoal2Content = response.data[0].CHG_GOAL_2_CONTENT;
            this.chgGoal3Content = response.data[0].CHG_GOAL_3_CONTENT;
            this.chgGoal4Content = response.data[0].CHG_GOAL_4_CONTENT;

            if (
              this.chgGoal1Content != config.GOAL_EMPTY_STRING &&
              this.chgGoal1SelfScore == config.GOAL_INIT_VAL
            ) {
              // チャレンジ目標1 未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・自己評価 ' +
                this.challengeGoalTitle +
                '1の評価が入力されていません。\n';
            }
            if (
              this.chgGoal2Content != config.GOAL_EMPTY_STRING &&
              this.chgGoal2SelfScore == config.GOAL_INIT_VAL
            ) {
              // チャレンジ目標2 未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・自己評価 ' +
                this.challengeGoalTitle +
                '2の評価が入力されていません。\n';
            }
            if (
              this.chgGoal3Content != config.GOAL_EMPTY_STRING &&
              this.chgGoal3SelfScore == config.GOAL_INIT_VAL
            ) {
              // チャレンジ目標3 未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・自己評価 ' +
                this.challengeGoalTitle +
                '3の評価が入力されていません。\n';
            }
            if (
              this.chgGoal4Content != config.GOAL_EMPTY_STRING &&
              this.chgGoal4SelfScore == config.GOAL_INIT_VAL
            ) {
              // チャレンジ目標4 未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・自己評価 ' +
                this.challengeGoalTitle +
                '4の評価が入力されていません。\n';
            }

            // 課題自己入力チェック
            if (this.taskSelf1Content == config.GOAL_EMPTY_STRING) {
              // 課題自己1 未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・自己評価 ' +
                this.commentTitle +
                '自己1が入力されていません。\n';
            }
            if (this.taskSelf2Content == config.GOAL_EMPTY_STRING) {
              // 課題自己2 未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・自己評価 ' +
                this.commentTitle +
                '自己2が入力されていません。\n';
            }
            if (this.taskSelf3Content == config.GOAL_EMPTY_STRING) {
              // 課題自己3 未入力
              hasSelfError = true;
              selfErrorMessage =
                selfErrorMessage +
                '・自己評価 ' +
                this.commentTitle +
                '自己3が入力されていません。\n';
            }

            if (hasSelfError) {
              this.$refs.dialog.open('info', selfErrorMessage);
              return;
            }

            this.confirmMessage =
              '自己評価を確定してよろしいですか？\n' +
              ' ※評価確定は集計を行いますので、少々お時間がかかっています。';
          } else {
            //----- 一次評価
            var evalNum = Number(response.data[0].EVAL_NUM);
            var evalNoCompleteFirst =
              Number(response.data[0].EVAL_NO_COMPLETE_FIRST) + 1;
            if (evalNum == evalNoCompleteFirst) {
              // 最終月の場合
              if (this.selected[0] == null) {
                // 一次評価で評価者未選択
                this.$refs.dialog.open(
                  'info',
                  '二次評価者が選択されていません。\n' +
                    ' 選択後、評価確定ボタンをクリックしてください。'
                );
                return;
              }
            }

            // 一次評価値設定
            this.decideFirstValue(response.data[0], this.evalNoCurrentFirst);
            var hasFirstError = false;
            var firstErrorMessage =
              '一次評価で以下のエラーが発生しています。入力内容の見直しをお願いします。\n\n';

            // 人間力比率が0より大きい場合、行動評価の入力チェック
            if (this.humanPowerRate > 0) {
              if (
                this.actEmt1Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt1Goal1FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素1-1 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '1-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt1Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt1Goal2FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素1-2 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '1-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt2Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt2Goal1FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素2-1 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '2-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt2Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt2Goal2FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素2-2 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '2-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt3Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt3Goal1FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素3-1 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '3-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt3Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt3Goal2FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素3-2 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '3-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt4Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt4Goal1FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素4-1 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '4-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt4Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt4Goal2FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素4-2 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '4-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt5Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt5Goal1FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素5-1 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '5-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt5Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt5Goal2FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素5-2 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '5-2の評価が入力されていません。\n';
              }

              if (
                this.actEmt6Content1 != config.GOAL_EMPTY_STRING &&
                this.actEmt6Goal1FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素6-1 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '6-1の評価が入力されていません。\n';
              }
              if (
                this.actEmt6Content2 != config.GOAL_EMPTY_STRING &&
                this.actEmt6Goal2FirstScore == config.GOAL_INIT_VAL
              ) {
                // 行動要素6-2 未入力
                hasFirstError = true;
                firstErrorMessage =
                  firstErrorMessage +
                  '・一次評価 ' +
                  this.humanPowerTitle +
                  '6-2の評価が入力されていません。\n';
              }
            }

            // チャレンジ目標評価入力チェック

            // チャレンジ目標設定
            this.chgGoal1Content = response.data[0].CHG_GOAL_1_CONTENT;
            this.chgGoal2Content = response.data[0].CHG_GOAL_2_CONTENT;
            this.chgGoal3Content = response.data[0].CHG_GOAL_3_CONTENT;
            this.chgGoal4Content = response.data[0].CHG_GOAL_4_CONTENT;

            if (
              this.chgGoal1Content != config.GOAL_EMPTY_STRING &&
              this.chgGoal1FirstScore == config.GOAL_INIT_VAL
            ) {
              // チャレンジ目標1 未入力
              hasFirstError = true;
              firstErrorMessage =
                firstErrorMessage +
                '・一次評価 ' +
                this.challengeGoalTitle +
                '1の評価が入力されていません。\n';
            }
            if (
              this.chgGoal2Content != config.GOAL_EMPTY_STRING &&
              this.chgGoal2FirstScore == config.GOAL_INIT_VAL
            ) {
              // チャレンジ目標2 未入力
              hasFirstError = true;
              firstErrorMessage =
                firstErrorMessage +
                '・一次評価 ' +
                this.challengeGoalTitle +
                '2の評価が入力されていません。\n';
            }
            if (
              this.chgGoal3Content != config.GOAL_EMPTY_STRING &&
              this.chgGoal3FirstScore == config.GOAL_INIT_VAL
            ) {
              // チャレンジ目標3 未入力
              hasFirstError = true;
              firstErrorMessage =
                firstErrorMessage +
                '・一次評価 ' +
                this.challengeGoalTitle +
                '3の評価が入力されていません。\n';
            }
            if (
              this.chgGoal4Content != config.GOAL_EMPTY_STRING &&
              this.chgGoal4FirstScore == config.GOAL_INIT_VAL
            ) {
              // チャレンジ目標4 未入力
              hasFirstError = true;
              firstErrorMessage =
                firstErrorMessage +
                '・一次評価 ' +
                this.challengeGoalTitle +
                '4の評価が入力されていません。\n';
            }

            // 課題管理者入力チェック
            if (this.taskManage1Content == config.GOAL_EMPTY_STRING) {
              // 課題管理者1 未入力
              hasFirstError = true;
              firstErrorMessage =
                firstErrorMessage +
                '・一次評価 ' +
                this.commentTitle +
                '管理者1が入力されていません。\n';
            }
            if (this.taskManage2Content == config.GOAL_EMPTY_STRING) {
              // 課題管理者2 未入力
              hasFirstError = true;
              firstErrorMessage =
                firstErrorMessage +
                '・一次評価 ' +
                this.commentTitle +
                '管理者2が入力されていません。\n';
            }
            if (this.taskManage3Content == config.GOAL_EMPTY_STRING) {
              // 課題管理者3 未入力
              hasFirstError = true;
              firstErrorMessage =
                firstErrorMessage +
                '・一次評価 ' +
                this.commentTitle +
                '管理者3が入力されていません。\n';
            }

            if (hasFirstError) {
              this.$refs.dialog.open('info', firstErrorMessage);
              return;
            }

            this.confirmMessage =
              '一次評価を確定してよろしいですか？\n' +
              ' ※評価確定は集計を行いますので、少々お時間がかかっています。';
          }

          //----- 状態設定
          if (this.evalKind == config.EVAL_KIND_SELF) {
            // 自己評価
            // 状態：一次評価待ち
            this.evalStatus = config.EVAL_STATUS_FIRST_WAIT;
          } else {
            // 一次評価
            if (this.evalNum == this.evalNoCurrentFirst) {
              // 最終月の場合の状態：二次評価待ち
              this.evalStatus = config.EVAL_STATUS_SECOND_WAIT;
            } else {
              // 最終月の場合の状態：自己評価待ち
              this.evalStatus = config.EVAL_STATUS_SELF_WAIT;
            }
          }

          // ----- 目標編集フラグ
          this.goalEditFlg = config.EDIT_NO;
          if (this.evalKind == config.EVAL_KIND_SELF) {
            if (
              this.evalNoCompleteSelf == 0 &&
              (this.evalStatus == config.EVAL_STATUS_SELF_WAIT ||
                this.evalStatus == config.EVAL_STATUS_SELF_DURING)
            ) {
              // 自己評価完了No.が[0]で、且つ、
              // 状態が[1:自己評価待ち]、[2:自己評価中]の場合にのみ目標編集フラグが[0:編集許可]に更新される。
              this.goalEditFlg = config.EDIT_OK;
            }
          }

          // ----- 評価者
          if (this.evalKind == config.EVAL_KIND_SELF) {
            // 自己評価
            this.firstUserId = this.selected[0].USER_ID;
            this.firstUserName = this.selected[0].USER_NAME;
          } else {
            // 一次評価
            if (this.evalNum == this.evalNoCurrentFirst) {
              // 最終月の場合の場合のみ二次評価設定
              this.secondUserId = this.selected[0].USER_ID;
              this.secondUserName = this.selected[0].USER_NAME;
            }
          }

          //##### TODO #####
          this.todoId = this.goalId + this.userId;
          this.todoSendDate = moment().format('YYYYMMDD');
          this.todoPeriodId = this.periodId;

          // ----- 評価区分 & 評価ユーザID & 評価完了No.
          if (this.evalKind == config.EVAL_KIND_SELF) {
            // 自己評価
            this.todoEvalKbn = config.TODO_EVAL_KBN_FIRST;
            this.todoUserId = this.selected[0].USER_ID;
            this.todoEvalNoComplete = Number(
              response.data[0].EVAL_NO_COMPLETE_SELF
            );
          } else {
            // 一次評価
            this.todoEvalNoComplete =
              Number(response.data[0].EVAL_NO_COMPLETE_FIRST) + 1;
            if (this.evalNum == this.evalNoCurrentFirst) {
              // 最終月の場合の場合のみ二次評価
              this.todoEvalKbn = config.TODO_EVAL_KBN_SECOND;
              this.todoUserId = this.selected[0].USER_ID;
            } else {
              // 上記以外は自己評価
              this.todoEvalKbn = config.TODO_EVAL_KBN_SELF;
              this.todoUserId = this.userId;
            }
          }

          // ----- 依頼文言
          var yearStr = '9999';
          var monthStr = '99';
          if (this.evalKind == config.EVAL_KIND_SELF) {
            // 自己評価
            this.todoRequestComment = config.TODO_REQUEST_COMMENT_FIRST;
            this.todoRequestComment = this.todoRequestComment.replace(
              'PERIOD_NAME',
              this.periodName
            );
            yearStr = this.nowEvalMonth.substring(0, 4);
            monthStr = this.nowEvalMonth.substring(4, 6);
            this.todoRequestComment = this.todoRequestComment.replace(
              'YYYY',
              yearStr
            );
            this.todoRequestComment = this.todoRequestComment.replace(
              'MM',
              monthStr
            );
            this.todoRequestComment = this.todoRequestComment.replace(
              'X',
              this.userName
            );
          } else {
            // 一次評価
            if (this.evalNum == this.evalNoCurrentFirst) {
              // 最終月の場合 二次評価依頼
              this.todoRequestComment = config.TODO_REQUEST_COMMENT_SECOND;
              this.todoRequestComment = this.todoRequestComment.replace(
                'PERIOD_NAME',
                this.periodName
              );
              this.todoRequestComment = this.todoRequestComment.replace(
                'X',
                this.userName
              );
            } else {
              // 上記以外の場合 自己評価依頼
              this.todoRequestComment = config.TODO_REQUEST_COMMENT_SELF;
              this.todoRequestComment = this.todoRequestComment.replace(
                'PERIOD_NAME',
                this.periodName
              );
              yearStr = this.nextEvalMonth.substring(0, 4);
              monthStr = this.nextEvalMonth.substring(4, 6);
              this.todoRequestComment = this.todoRequestComment.replace(
                'YYYY',
                yearStr
              );
              this.todoRequestComment = this.todoRequestComment.replace(
                'MM',
                monthStr
              );
            }
          }
          //##### 評価合計 #####
          //##### 人間力比率が0より大きい場合、行動目標の集計
          if (this.humanPowerRate > 0) {
            // 行動目標1-1
            this.actEmt1Goal1SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_1,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_2,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_3,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_4,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_5,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_6,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_7,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_8,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_9,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_10,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_11,
              response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt1Goal1FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_1,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_2,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_3,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_4,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_5,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_6,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_7,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_8,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_9,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_10,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_11,
              response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt1Goal1SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt1Goal1SelfScoreTotal,
                  this.actEmt1Goal1FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標1-2
            this.actEmt1Goal2SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_1,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_2,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_3,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_4,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_5,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_6,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_7,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_8,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_9,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_10,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_11,
              response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt1Goal2FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_1,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_2,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_3,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_4,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_5,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_6,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_7,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_8,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_9,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_10,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_11,
              response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt1Goal2SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt1Goal2SelfScoreTotal,
                  this.actEmt1Goal2FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標2-1
            this.actEmt2Goal1SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_1,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_2,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_3,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_4,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_5,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_6,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_7,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_8,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_9,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_10,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_11,
              response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt2Goal1FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_1,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_2,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_3,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_4,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_5,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_6,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_7,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_8,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_9,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_10,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_11,
              response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt2Goal1SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt2Goal1SelfScoreTotal,
                  this.actEmt2Goal1FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標2-2
            this.actEmt2Goal2SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_1,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_2,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_3,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_4,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_5,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_6,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_7,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_8,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_9,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_10,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_11,
              response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt2Goal2FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_1,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_2,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_3,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_4,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_5,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_6,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_7,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_8,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_9,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_10,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_11,
              response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt2Goal2SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt2Goal2SelfScoreTotal,
                  this.actEmt2Goal2FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標3-1
            this.actEmt3Goal1SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_1,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_2,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_3,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_4,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_5,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_6,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_7,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_8,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_9,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_10,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_11,
              response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt3Goal1FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_1,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_2,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_3,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_4,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_5,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_6,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_7,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_8,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_9,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_10,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_11,
              response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt3Goal1SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt3Goal1SelfScoreTotal,
                  this.actEmt3Goal1FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標3-2
            this.actEmt3Goal2SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_1,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_2,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_3,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_4,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_5,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_6,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_7,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_8,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_9,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_10,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_11,
              response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt3Goal2FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_1,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_2,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_3,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_4,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_5,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_6,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_7,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_8,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_9,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_10,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_11,
              response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt3Goal2SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt3Goal2SelfScoreTotal,
                  this.actEmt3Goal2FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標4-1
            this.actEmt4Goal1SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_1,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_2,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_3,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_4,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_5,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_6,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_7,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_8,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_9,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_10,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_11,
              response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt4Goal1FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_1,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_2,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_3,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_4,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_5,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_6,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_7,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_8,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_9,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_10,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_11,
              response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt4Goal1SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt4Goal1SelfScoreTotal,
                  this.actEmt4Goal1FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標4-2
            this.actEmt4Goal2SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_1,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_2,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_3,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_4,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_5,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_6,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_7,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_8,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_9,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_10,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_11,
              response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt4Goal2FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_1,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_2,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_3,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_4,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_5,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_6,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_7,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_8,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_9,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_10,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_11,
              response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt4Goal2SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt4Goal2SelfScoreTotal,
                  this.actEmt4Goal2FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標5-1
            this.actEmt5Goal1SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_1,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_2,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_3,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_4,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_5,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_6,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_7,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_8,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_9,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_10,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_11,
              response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt5Goal1FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_1,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_2,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_3,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_4,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_5,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_6,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_7,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_8,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_9,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_10,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_11,
              response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt5Goal1SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt5Goal1SelfScoreTotal,
                  this.actEmt5Goal1FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標5-2
            this.actEmt5Goal2SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_1,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_2,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_3,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_4,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_5,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_6,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_7,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_8,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_9,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_10,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_11,
              response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt5Goal2FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_1,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_2,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_3,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_4,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_5,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_6,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_7,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_8,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_9,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_10,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_11,
              response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt5Goal2SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt5Goal2SelfScoreTotal,
                  this.actEmt5Goal2FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標6-1
            this.actEmt6Goal1SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_1,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_2,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_3,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_4,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_5,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_6,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_7,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_8,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_9,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_10,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_11,
              response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt6Goal1FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_1,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_2,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_3,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_4,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_5,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_6,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_7,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_8,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_9,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_10,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_11,
              response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt6Goal1SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt6Goal1SelfScoreTotal,
                  this.actEmt6Goal1FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }

            // 行動目標6-2
            this.actEmt6Goal2SelfScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_1,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_2,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_3,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_4,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_5,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_6,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_7,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_8,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_9,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_10,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_11,
              response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_12,
              this.evalNum
            );
            this.actEmt6Goal2FirstScoreTotal = makeActTotalScore(
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_1,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_2,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_3,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_4,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_5,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_6,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_7,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_8,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_9,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_10,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_11,
              response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_12,
              this.evalNum
            );
            // 一次評価で最終月の場合、二次評価算出処理
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              if (this.evalNum == this.evalNoCurrentFirst) {
                this.actEmt6Goal2SecondScore = calcAvarageScoreMathFloor(
                  this.actEmt6Goal2SelfScoreTotal,
                  this.actEmt6Goal2FirstScoreTotal,
                  Number(response.data[0].ACT_EMT_GOAL_VAL)
                );
              }
            }
          }
          //##### チャレンジ目標の集計
          // チャレンジ目標1
          this.chgGoal1SelfTotalScore = makeActTotalScore(
            response.data[0].CHG_GOAL_1_SELF_SCORE_1,
            response.data[0].CHG_GOAL_1_SELF_SCORE_2,
            response.data[0].CHG_GOAL_1_SELF_SCORE_3,
            response.data[0].CHG_GOAL_1_SELF_SCORE_4,
            response.data[0].CHG_GOAL_1_SELF_SCORE_5,
            response.data[0].CHG_GOAL_1_SELF_SCORE_6,
            response.data[0].CHG_GOAL_1_SELF_SCORE_7,
            response.data[0].CHG_GOAL_1_SELF_SCORE_8,
            response.data[0].CHG_GOAL_1_SELF_SCORE_9,
            response.data[0].CHG_GOAL_1_SELF_SCORE_10,
            response.data[0].CHG_GOAL_1_SELF_SCORE_11,
            response.data[0].CHG_GOAL_1_SELF_SCORE_12,
            this.evalNum
          );
          this.chgGoal1FirstTotalScore = makeActTotalScore(
            response.data[0].CHG_GOAL_1_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_12,
            this.evalNum
          );
          // 一次評価で最終月の場合、二次評価算出処理
          if (this.evalKind == config.EVAL_KIND_FIRST) {
            if (this.evalNum == this.evalNoCurrentFirst) {
              this.chgGoal1SecondScore = calcAvarageScoreMathFloor(
                this.chgGoal1SelfTotalScore,
                this.chgGoal1FirstTotalScore,
                Number(response.data[0].CHG_GOAL_1_GOAL_VAL)
              );
            }
          }

          // チャレンジ目標2
          this.chgGoal2SelfTotalScore = makeActTotalScore(
            response.data[0].CHG_GOAL_2_SELF_SCORE_1,
            response.data[0].CHG_GOAL_2_SELF_SCORE_2,
            response.data[0].CHG_GOAL_2_SELF_SCORE_3,
            response.data[0].CHG_GOAL_2_SELF_SCORE_4,
            response.data[0].CHG_GOAL_2_SELF_SCORE_5,
            response.data[0].CHG_GOAL_2_SELF_SCORE_6,
            response.data[0].CHG_GOAL_2_SELF_SCORE_7,
            response.data[0].CHG_GOAL_2_SELF_SCORE_8,
            response.data[0].CHG_GOAL_2_SELF_SCORE_9,
            response.data[0].CHG_GOAL_2_SELF_SCORE_10,
            response.data[0].CHG_GOAL_2_SELF_SCORE_11,
            response.data[0].CHG_GOAL_2_SELF_SCORE_12,
            this.evalNum
          );
          this.chgGoal2FirstTotalScore = makeActTotalScore(
            response.data[0].CHG_GOAL_2_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_12,
            this.evalNum
          );
          // 一次評価で最終月の場合、二次評価算出処理
          if (this.evalKind == config.EVAL_KIND_FIRST) {
            if (this.evalNum == this.evalNoCurrentFirst) {
              this.chgGoal2SecondScore = calcAvarageScoreMathFloor(
                this.chgGoal2SelfTotalScore,
                this.chgGoal2FirstTotalScore,
                Number(response.data[0].CHG_GOAL_2_GOAL_VAL)
              );
            }
          }

          // チャレンジ目標3
          this.chgGoal3SelfTotalScore = makeActTotalScore(
            response.data[0].CHG_GOAL_3_SELF_SCORE_1,
            response.data[0].CHG_GOAL_3_SELF_SCORE_2,
            response.data[0].CHG_GOAL_3_SELF_SCORE_3,
            response.data[0].CHG_GOAL_3_SELF_SCORE_4,
            response.data[0].CHG_GOAL_3_SELF_SCORE_5,
            response.data[0].CHG_GOAL_3_SELF_SCORE_6,
            response.data[0].CHG_GOAL_3_SELF_SCORE_7,
            response.data[0].CHG_GOAL_3_SELF_SCORE_8,
            response.data[0].CHG_GOAL_3_SELF_SCORE_9,
            response.data[0].CHG_GOAL_3_SELF_SCORE_10,
            response.data[0].CHG_GOAL_3_SELF_SCORE_11,
            response.data[0].CHG_GOAL_3_SELF_SCORE_12,
            this.evalNum
          );
          this.chgGoal3FirstTotalScore = makeActTotalScore(
            response.data[0].CHG_GOAL_3_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_12,
            this.evalNum
          );
          // 一次評価で最終月の場合、二次評価算出処理
          if (this.evalKind == config.EVAL_KIND_FIRST) {
            if (this.evalNum == this.evalNoCurrentFirst) {
              this.chgGoal3SecondScore = calcAvarageScoreMathFloor(
                this.chgGoal3SelfTotalScore,
                this.chgGoal3FirstTotalScore,
                Number(response.data[0].CHG_GOAL_3_GOAL_VAL)
              );
            }
          }

          // チャレンジ目標4
          this.chgGoal4SelfTotalScore = makeActTotalScore(
            response.data[0].CHG_GOAL_4_SELF_SCORE_1,
            response.data[0].CHG_GOAL_4_SELF_SCORE_2,
            response.data[0].CHG_GOAL_4_SELF_SCORE_3,
            response.data[0].CHG_GOAL_4_SELF_SCORE_4,
            response.data[0].CHG_GOAL_4_SELF_SCORE_5,
            response.data[0].CHG_GOAL_4_SELF_SCORE_6,
            response.data[0].CHG_GOAL_4_SELF_SCORE_7,
            response.data[0].CHG_GOAL_4_SELF_SCORE_8,
            response.data[0].CHG_GOAL_4_SELF_SCORE_9,
            response.data[0].CHG_GOAL_4_SELF_SCORE_10,
            response.data[0].CHG_GOAL_4_SELF_SCORE_11,
            response.data[0].CHG_GOAL_4_SELF_SCORE_12,
            this.evalNum
          );
          this.chgGoal4FirstTotalScore = makeActTotalScore(
            response.data[0].CHG_GOAL_4_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_12,
            this.evalNum
          );
          // 一次評価で最終月の場合、二次評価算出処理
          if (this.evalKind == config.EVAL_KIND_FIRST) {
            if (this.evalNum == this.evalNoCurrentFirst) {
              this.chgGoal4SecondScore = calcAvarageScoreMathFloor(
                this.chgGoal4SelfTotalScore,
                this.chgGoal4FirstTotalScore,
                Number(response.data[0].CHG_GOAL_4_GOAL_VAL)
              );
            }
          }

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
    totalActEmt1Goal1(item) {
      this.actEmt1Goal1SelfScoreTotal = 0;
      this.actEmt1Goal1FirstScoreTotal = 0;

      // 行動目標1の集計
      this.actEmt1Goal1SelfScoreTotal =
        this.actEmt1Goal1SelfScoreTotal +
        convertInitScoreVal(item.ACT_EMT_1_GOAL1_SELF_SCORE_1);
      this.actEmt1Goal1SelfScoreTotal =
        this.actEmt1Goal1SelfScoreTotal +
        convertInitScoreVal(item.ACT_EMT_1_GOAL1_SELF_SCORE_2);
      this.actEmt1Goal1SelfScoreTotal =
        this.actEmt1Goal1SelfScoreTotal +
        convertInitScoreVal(item.ACT_EMT_1_GOAL1_SELF_SCORE_3);
      this.actEmt1Goal1SelfScoreTotal =
        this.actEmt1Goal1SelfScoreTotal +
        convertInitScoreVal(item.ACT_EMT_1_GOAL1_SELF_SCORE_4);
      this.actEmt1Goal1SelfScoreTotal =
        this.actEmt1Goal1SelfScoreTotal +
        convertInitScoreVal(item.ACT_EMT_1_GOAL1_SELF_SCORE_5);
      this.actEmt1Goal1SelfScoreTotal =
        this.actEmt1Goal1SelfScoreTotal +
        convertInitScoreVal(item.ACT_EMT_1_GOAL1_SELF_SCORE_6);
      this.actEmt1Goal1SelfScoreTotal =
        this.actEmt1Goal1SelfScoreTotal +
        convertInitScoreVal(item.ACT_EMT_1_GOAL1_SELF_SCORE_7);
    },
    decideSelfValue(item, evalNo) {
      // 総合目標
      this.totalGo1l1Content = item.TOTAL_GOAL_1_CONTENT;
      this.totalGo1l2Content = item.TOTAL_GOAL_2_CONTENT;
      this.totalGo1l3Content = item.TOTAL_GOAL_3_CONTENT;

      // チャレンジ目標合計
      this.chgGoal1SelfScoreTotal = item.CHG_GOAL_1_SELF_SCORE_TOTAL;
      this.chgGoal2SelfScoreTotal = item.CHG_GOAL_2_SELF_SCORE_TOTAL;
      this.chgGoal3SelfScoreTotal = item.CHG_GOAL_3_SELF_SCORE_TOTAL;
      this.chgGoal4SelfScoreTotal = item.CHG_GOAL_4_SELF_SCORE_TOTAL;

      if (evalNo == 1) {
        //----- 1回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_1;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_2;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_1;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_1;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_1;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_1;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_1;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_1;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_1;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_1;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_1;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_1;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_1;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_1;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_1;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_1;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_1;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_1;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_1;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_1;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_1;
      } else if (evalNo == 2) {
        //----- 2回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_2;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_3;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_2;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_2;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_2;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_2;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_2;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_2;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_2;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_2;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_2;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_2;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_2;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_2;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_2;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_2;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_2;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_2;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_2;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_2;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_2;
      } else if (evalNo == 3) {
        //----- 3回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_3;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_4;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_3;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_3;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_3;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_3;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_3;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_3;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_3;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_3;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_3;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_3;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_3;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_3;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_3;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_3;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_3;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_3;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_3;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_3;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_3;
      } else if (evalNo == 4) {
        //----- 4回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_4;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_5;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_4;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_4;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_4;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_4;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_4;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_4;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_4;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_4;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_4;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_4;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_4;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_4;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_4;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_4;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_4;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_4;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_4;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_4;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_4;
      } else if (evalNo == 5) {
        //----- 5回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_5;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_6;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_5;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_5;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_5;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_5;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_5;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_5;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_5;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_5;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_5;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_5;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_5;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_5;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_5;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_5;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_5;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_5;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_5;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_5;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_5;
      } else if (evalNo == 6) {
        //----- 6回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_6;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_7;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_6;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_6;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_6;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_6;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_6;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_6;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_6;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_6;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_6;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_6;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_6;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_6;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_6;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_6;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_6;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_6;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_6;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_6;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_6;
      } else if (evalNo == 7) {
        //----- 7回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_7;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_8;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_7;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_7;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_7;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_7;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_7;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_7;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_7;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_7;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_7;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_7;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_7;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_7;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_7;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_7;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_7;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_7;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_7;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_7;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_7;
      } else if (evalNo == 8) {
        //----- 8回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_8;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_9;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_8;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_8;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_8;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_8;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_8;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_8;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_8;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_8;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_8;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_8;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_8;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_8;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_8;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_8;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_8;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_8;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_8;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_8;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_8;
      } else if (evalNo == 9) {
        //----- 9回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_9;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_10;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_9;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_9;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_9;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_9;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_9;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_9;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_9;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_9;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_9;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_9;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_9;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_9;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_9;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_9;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_9;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_9;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_9;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_9;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_9;
      } else if (evalNo == 10) {
        //----- 10回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_10;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_11;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_10;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_10;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_10;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_10;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_10;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_10;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_10;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_10;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_10;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_10;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_10;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_10;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_10;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_10;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_10;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_10;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_10;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_10;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_10;
      } else if (evalNo == 11) {
        //----- 11回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_11;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_12;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_11;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_11;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_11;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_11;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_11;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_11;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_11;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_11;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_11;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_11;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_11;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_11;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_11;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_11;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_11;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_11;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_11;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_11;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_11;
      } else if (evalNo == 12) {
        //----- 12回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_12;
        // 次月の評価年月
        this.nextEvalMonth = config.EVAL_MONTH_INIT_VAL;

        // 行動目標評価
        this.actEmt1Goal1SelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_12;
        this.actEmt1Goal2SelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_12;
        this.actEmt2Goal1SelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_12;
        this.actEmt2Goal2SelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_12;
        this.actEmt3Goal1SelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_12;
        this.actEmt3Goal2SelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_12;
        this.actEmt4Goal1SelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_12;
        this.actEmt4Goal2SelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_12;
        this.actEmt5Goal1SelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_12;
        this.actEmt5Goal2SelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_12;
        this.actEmt6Goal1SelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_12;
        this.actEmt6Goal2SelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_12;
        // チャレンジ目標
        this.chgGoal1SelfScore = item.CHG_GOAL_1_SELF_SCORE_12;
        this.chgGoal2SelfScore = item.CHG_GOAL_2_SELF_SCORE_12;
        this.chgGoal3SelfScore = item.CHG_GOAL_3_SELF_SCORE_12;
        this.chgGoal4SelfScore = item.CHG_GOAL_4_SELF_SCORE_12;
        // 課題自己
        this.taskSelf1Content = item.TASK_SELF_1_CONTENT_12;
        this.taskSelf2Content = item.TASK_SELF_2_CONTENT_12;
        this.taskSelf3Content = item.TASK_SELF_3_CONTENT_12;
      }
    },
    decideFirstValue(item, evalNo) {
      // チャレンジ目標合計
      this.chgGoal1FirstScoreTotal = item.CHG_GOAL_1_FIRST_SCORE_TOTAL;
      this.chgGoal2FirstScoreTotal = item.CHG_GOAL_2_FIRST_SCORE_TOTAL;
      this.chgGoal3FirstScoreTotal = item.CHG_GOAL_3_FIRST_SCORE_TOTAL;
      this.chgGoal4FirstScoreTotal = item.CHG_GOAL_4_FIRST_SCORE_TOTAL;

      if (evalNo == 1) {
        //----- 1回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_1;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_2;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_1;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_1;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_1;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_1;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_1;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_1;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_1;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_1;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_1;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_1;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_1;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_1;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_1;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_1;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_1;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_1;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_1;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_1;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_1;
      } else if (evalNo == 2) {
        //----- 2回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_2;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_3;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_2;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_2;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_2;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_2;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_2;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_2;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_2;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_2;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_2;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_2;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_2;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_2;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_2;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_2;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_2;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_2;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_2;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_2;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_2;
      } else if (evalNo == 3) {
        //----- 3回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_3;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_4;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_3;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_3;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_3;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_3;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_3;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_3;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_3;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_3;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_3;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_3;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_3;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_3;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_3;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_3;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_3;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_3;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_3;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_3;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_3;
      } else if (evalNo == 4) {
        //----- 4回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_4;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_5;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_4;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_4;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_4;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_4;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_4;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_4;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_4;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_4;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_4;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_4;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_4;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_4;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_4;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_4;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_4;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_4;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_4;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_4;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_4;
      } else if (evalNo == 5) {
        //----- 5回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_5;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_6;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_5;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_5;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_5;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_5;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_5;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_5;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_5;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_5;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_5;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_5;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_5;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_5;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_5;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_5;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_5;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_5;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_5;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_5;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_5;
      } else if (evalNo == 6) {
        //----- 6回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_6;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_7;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_6;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_6;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_6;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_6;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_6;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_6;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_6;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_6;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_6;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_6;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_6;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_6;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_6;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_6;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_6;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_6;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_6;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_6;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_6;
      } else if (evalNo == 7) {
        //----- 7回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_7;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_8;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_7;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_7;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_7;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_7;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_7;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_7;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_7;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_7;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_7;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_7;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_7;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_7;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_7;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_7;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_7;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_7;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_7;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_7;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_7;
      } else if (evalNo == 8) {
        //----- 8回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_8;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_9;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_8;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_8;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_8;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_8;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_8;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_8;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_8;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_8;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_8;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_8;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_8;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_8;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_8;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_8;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_8;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_8;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_8;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_8;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_8;
      } else if (evalNo == 9) {
        //----- 9回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_9;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_10;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_9;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_9;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_9;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_9;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_9;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_9;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_9;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_9;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_9;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_9;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_9;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_9;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_9;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_9;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_9;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_9;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_9;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_9;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_9;
      } else if (evalNo == 10) {
        //----- 10回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_10;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_11;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_10;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_10;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_10;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_10;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_10;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_10;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_10;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_10;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_10;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_10;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_10;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_10;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_10;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_10;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_10;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_10;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_10;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_10;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_10;
      } else if (evalNo == 11) {
        //----- 11回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_11;
        // 次月の評価年月
        this.nextEvalMonth = item.EVAL_MONTH_12;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_11;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_11;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_11;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_11;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_11;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_11;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_11;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_11;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_11;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_11;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_11;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_11;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_11;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_11;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_11;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_11;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_11;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_11;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_11;
      } else if (evalNo == 12) {
        //----- 12回目
        // 現在の評価年月
        this.nowEvalMonth = item.EVAL_MONTH_12;
        // 次月の評価年月
        this.nextEvalMonth = config.EVAL_MONTH_INIT_VAL;
        // 行動目標評価
        this.actEmt1Goal1FirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_12;
        this.actEmt1Goal2FirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_12;
        this.actEmt2Goal1FirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_12;
        this.actEmt2Goal2FirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_12;
        this.actEmt3Goal1FirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_12;
        this.actEmt3Goal2FirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_12;
        this.actEmt4Goal1FirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_12;
        this.actEmt4Goal2FirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_12;
        this.actEmt5Goal1FirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_12;
        this.actEmt5Goal2FirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_12;
        this.actEmt6Goal1FirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_12;
        this.actEmt6Goal2FirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_12;
        // チャレンジ目標
        this.chgGoal1FirstScore = item.CHG_GOAL_1_FIRST_SCORE_12;
        this.chgGoal2FirstScore = item.CHG_GOAL_2_FIRST_SCORE_12;
        this.chgGoal3FirstScore = item.CHG_GOAL_3_FIRST_SCORE_12;
        this.chgGoal4FirstScore = item.CHG_GOAL_4_FIRST_SCORE_12;
        // 課題自己
        this.taskManage1Content = item.TASK_MANAGE_1_CONTENT_12;
        this.taskManage2Content = item.TASK_MANAGE_2_CONTENT_12;
        this.taskManage3Content = item.TASK_MANAGE_3_CONTENT_12;
      }
    },
    get_member_init() {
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

      let vm = this;

      // ログインユーザランク
      var loginUserRank = userInfo.USER_RANK;

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/self/evaluation/confirm/members/init/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY +
            '/' +
            this.firstUserId +
            '/' +
            loginUserRank
        )
        .then((response) => {
          // スタッフデータ取得
          vm.items = response.data;
          // スタッフデータ編集
          for (var i = 0; i < vm.items.length; i++) {
            // アバター接続URL作成
            vm.items[i].USER_AVATER =
              config.S3_END_POINT +
              config.AVATER_DIRECTORY +
              vm.items[i].USER_AVATER +
              '?' +
              moment().format('YYYYMMDDHHmmss');
            // 評価者選択設定
            this.selected[0] = vm.items[i];
            this.selectUserId = vm.items[i].USER_ID;
            this.selectUserName = vm.items[i].USER_NAME;
          }

          // 検索文字調整
          if (this.userNameSearch == config.EMPTY_STRING) {
            this.userNameSearch = '';
          }
          if (this.departmentSearch == config.EMPTY_STRING) {
            this.departmentSearch = '';
            this.departmentItem.values = '';
          }
          if (this.userRankSearch == config.EMPTY_STRING) {
            this.userRankSearch = '';
            this.userRankItems.values = '';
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
    get_member_select() {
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

      let vm = this;

      // ログインユーザランク
      var loginUserRank = userInfo.USER_RANK;

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/self/evaluation/confirm/members/init/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY +
            '/' +
            this.selectUserId +
            '/' +
            loginUserRank
        )
        .then((response) => {
          // スタッフデータ取得
          vm.items = response.data;
          // スタッフデータ編集
          for (var i = 0; i < vm.items.length; i++) {
            // アバター接続URL作成
            vm.items[i].USER_AVATER =
              config.S3_END_POINT +
              config.AVATER_DIRECTORY +
              vm.items[i].USER_AVATER +
              '?' +
              moment().format('YYYYMMDDHHmmss');
            // 評価者選択設定
            this.selected[0] = vm.items[i];
          }

          // 検索文字調整
          if (this.userNameSearch == config.EMPTY_STRING) {
            this.userNameSearch = '';
          }
          if (this.departmentSearch == config.EMPTY_STRING) {
            this.departmentSearch = '';
            this.departmentItem.values = '';
          }
          if (this.userRankSearch == config.EMPTY_STRING) {
            this.userRankSearch = '';
            this.userRankItems.values = '';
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
    get_member() {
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

      let vm = this;

      // 初期設定
      this.selectUserId = '';
      this.selectUserName = '';
      this.selected = [];

      //----- 部署
      var departmentKey = this.departmentSearch.value;
      if (!departmentKey) {
        departmentKey = config.EMPTY_STRING;
      }

      //----- 優先順位
      var userRank = this.userRankSearch.value;
      if (!userRank) {
        userRank = config.EMPTY_STRING;
      }

      //----- 氏名
      var userName = this.userNameSearch;
      if (!userName) {
        userName = config.EMPTY_STRING;
      }

      // ログインユーザランク
      var loginUserRank = userInfo.USER_RANK;

      // 一次評価最終月フラグ
      var firstLastEdit = config.VALID_FLAG_OFF;
      if (this.isFirstLastEdit) {
        // 一次評価の最終月の場合
        firstLastEdit = config.VALID_FLAG_ON;
      }

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/self/evaluation/confirm/members/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY +
            '/' +
            departmentKey +
            '/' +
            userRank +
            '/' +
            userName +
            '/' +
            loginUserRank +
            '/' +
            firstLastEdit
        )
        .then((response) => {
          // スタッフデータ取得
          vm.items = response.data;
          // スタッフデータ編集
          for (var i = 0; i < vm.items.length; i++) {
            // アバター接続URL作成
            vm.items[i].USER_AVATER =
              config.S3_END_POINT +
              config.AVATER_DIRECTORY +
              vm.items[i].USER_AVATER +
              '?' +
              moment().format('YYYYMMDDHHmmss');
          }
          // 検索文字調整
          if (this.userNameSearch == config.EMPTY_STRING) {
            this.userNameSearch = '';
          }
          if (this.departmentSearch == config.EMPTY_STRING) {
            this.departmentSearch = '';
            this.departmentItem.values = '';
          }
          if (this.userRankSearch == config.EMPTY_STRING) {
            this.userRankSearch = '';
            this.userRankItems.values = '';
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
    async get_department() {
      // 部署情報取得
      this.loading = true;
      let vm = this;

      await axios
        .get(
          config.CONNECT_URL +
            '/Encouragements/manage/department/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          // 部署データ取得
          this.departmentItems = [];
          var emptyItem = { label: '', value: '' };
          this.departmentItems.push(emptyItem);
          vm.tmpItems = response.data;
          for (let i = 0; i < vm.tmpItems.length; i++) {
            var item = {
              label: vm.tmpItems[i].DEPARTMENT_NAME,
              value: vm.tmpItems[i].DEPARTMENT_KEY,
            };
            this.departmentItems.push(item);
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
    async get_userRank() {
      // ローディング画像表示
      this.loading = true;

      var emptyItem = { label: '', value: '' };
      this.userRankItems.push(emptyItem);

      if (this.userRank == config.USER_RANK_M) {
        //----- Mランク
        // TOP
        var itemM_T = {
          label: this.userInfo.USER_RANK_NAME_1,
          value: config.USER_RANK_TOP,
        };
        this.userRankItems.push(itemM_T);
      } else if (this.userRank == config.USER_RANK_S) {
        //----- Sランク
        // TOP
        var itemS_T = {
          label: this.userInfo.USER_RANK_NAME_1,
          value: config.USER_RANK_TOP,
        };
        this.userRankItems.push(itemS_T);
        // M
        var itemS_M = {
          label: this.userInfo.USER_RANK_NAME_2,
          value: config.USER_RANK_M,
        };
        this.userRankItems.push(itemS_M);
      } else if (this.userRank == config.USER_RANK_J) {
        //----- Jランク
        if (this.isFirstLastEdit) {
          // 一次評価が最終月の場合（二次評価依頼）
          // TOP
          var itemJ_T_LAST = {
            label: this.userInfo.USER_RANK_NAME_1,
            value: config.USER_RANK_TOP,
          };
          this.userRankItems.push(itemJ_T_LAST);
          // M
          var itemJ_M_LAST = {
            label: this.userInfo.USER_RANK_NAME_2,
            value: config.USER_RANK_M,
          };
          this.userRankItems.push(itemJ_M_LAST);
        } else {
          // TOP
          var itemJ_T = {
            label: this.userInfo.USER_RANK_NAME_1,
            value: config.USER_RANK_TOP,
          };
          this.userRankItems.push(itemJ_T);
          // M
          var itemJ_M = {
            label: this.userInfo.USER_RANK_NAME_2,
            value: config.USER_RANK_M,
          };
          this.userRankItems.push(itemJ_M);
          // S
          var itemJ_S = {
            label: this.userInfo.USER_RANK_NAME_3,
            value: config.USER_RANK_S,
          };
          this.userRankItems.push(itemJ_S);
        }
      } else if (this.userRank == config.USER_RANK_E) {
        //----- Eランク
        if (this.isFirstLastEdit) {
          // 一次評価が最終月の場合（二次評価依頼）
          // TOP
          var itemE_T_LAST = {
            label: this.userInfo.USER_RANK_NAME_1,
            value: config.USER_RANK_TOP,
          };
          this.userRankItems.push(itemE_T_LAST);
          // M
          var itemE_M_LAST = {
            label: this.userInfo.USER_RANK_NAME_2,
            value: config.USER_RANK_M,
          };
          this.userRankItems.push(itemE_M_LAST);
        } else {
          // TOP
          var itemE_T = {
            label: this.userInfo.USER_RANK_NAME_1,
            value: config.USER_RANK_TOP,
          };
          this.userRankItems.push(itemE_T);
          // M
          var itemE_M = {
            label: this.userInfo.USER_RANK_NAME_2,
            value: config.USER_RANK_M,
          };
          this.userRankItems.push(itemE_M);
          // S
          var itemE_S = {
            label: this.userInfo.USER_RANK_NAME_3,
            value: config.USER_RANK_S,
          };
          this.userRankItems.push(itemE_S);
          // J
          var itemE_J = {
            label: this.userInfo.USER_RANK_NAME_4,
            value: config.USER_RANK_J,
          };
          this.userRankItems.push(itemE_J);
        }
      }
      // ローディング画像終了
      this.loading = false;
    },
  },
};
</script>
