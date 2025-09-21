<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ humanPowerTitle }}</template>
    </PageHeader>

    <v-row>
      <v-col cols="12" class="pt-0 pb-0 pl-5 pr-0">
        <p>
          <small>{{ actExample }}</small>
        </p>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0">
        <v-data-table
          :headers="headers"
          :items="items"
          :items-per-page="-1"
          hide-default-footer
          group-by="ACT_EMT_NAME"
          group-desc:true
          @click:row="edit"
          :loading="loading"
          loading-text="読み込み中..."
          no-data-text="行動内容は見つかりませんでした。行動内容を設定してください。"
        >
          <template v-slot:[`item.ACT_EMT_CONTENT`]="{ item }">
            <p
              style="padding: 16px 5px 0px 0px"
              v-html="item.ACT_EMT_CONTENT"
            ></p>
          </template>
          <template #[`group.header`]="{ group, headers, toggle, isOpen }">
            <td colspan="2">
              <v-btn @click="toggle" x-small icon :ref="group">
                <v-icon v-if="isOpen">mdi-minus</v-icon>
                <v-icon v-else>mdi-plus</v-icon>
              </v-btn>
              {{ group }}
            </td>
            <td :colspan="headers.length"></td>
          </template>
        </v-data-table>
      </v-col>
    </v-row>
    <v-row class="text-right pt-0 pb-0 pl-0 pr-10">
      <v-col>
        <p>
          <small
            ><span style="margin-right: 10px">(合計)</span> 自己評価：</small
          ><span style="margin-right: 10px"
            >{{ currentSelfScore }}<small>点</small></span
          ><small>一次評価：</small
          ><span style="margin-right: 10px"
            >{{ currentFirstScore }}<small>点</small></span
          >
        </p>
      </v-col>
    </v-row>
    <Loader :loading="loading" />
    <v-row class="text-center px-3">
      <v-col cols="6" md="4" lg="2">
        <Button @click="change_confirm()" color="primary">保存して次へ</Button>
      </v-col>
    </v-row>

    <ConfirmDialog
      ref="confirm"
      :title="humanPowerTitleMsg"
      :message="confirmMessage"
      buttonMessage="OK"
      @confirm="saveEvaluationInfo"
    >
    </ConfirmDialog>
    <DialogMessageAsync ref="asyncdialog" @confirm="asyncDialogBack">
    </DialogMessageAsync>
    <ActionDetailEdit ref="edit" @edit="receiveActGoalScore" />
    <DialogMessage ref="dialog" />
  </div>
</template>

<script>
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import DialogMessageAsync from '@/components/Common/DialogMessageAsync.vue';
import ActionDetailEdit from './ActionTargetEdit.vue';
import message from '../../../message.js';
import axios from 'axios';
import config from '../../../const.js';
import moment from 'moment';
import {
  getSessionStorageItem,
  convertStr,
  convertInitScoreVal,
} from '../../../common.js';
export default {
  components: { ActionDetailEdit, ConfirmDialog, DialogMessageAsync },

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
    periodId: {
      type: [String, String],
      required: true,
    },
    currentTabName: {
      type: [String, String],
      required: true,
    },
  },

  data() {
    return {
      loading: false,
      confirm: false,
      confirmMessage: null,
      totalWeight: 0,
      currentWeight: 0,
      currentSelfScore: 0,
      currentFirstScore: 0,
      humanPowerTitle: null,
      humanPowerTitleMsg: '',
      evalStatus: '',
      evalNoCurrentSelf: 0,
      evalNoCurrentFirst: 0,

      isEdit: false,
      userInfo: {},
      items: [],
      EvaluationSymbolLabels: [],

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

      actEmt1Id: '',
      actEmt2Id: '',
      actEmt3Id: '',
      actEmt4Id: '',
      actEmt5Id: '',
      actEmt6Id: '',

      actEmt1Name: '',
      actEmt2Name: '',
      actEmt3Name: '',
      actEmt4Name: '',
      actEmt5Name: '',
      actEmt6Name: '',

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

      actExample: '',

      // 最終月判定に使用
      isFirstLastEdit: false,

      // タブ切替イベントで使用
      hasTabSwichEvent: false,
      isDataRead: false, // データ表示済みフラグ

      // 不正な状態か否か
      hasWrong: false,

      headers: [
        {
          text: '表示順',
          align: 'left',
          value: 'ORDER',
          groupable: false,
          width: '10%',
        },
        {
          text: '行動内容',
          align: 'left',
          value: 'ACT_EMT_CONTENT',
          groupable: false,
          width: '70%',
        },
        {
          text: '自己評価',
          align: 'center',
          value: 'SELF_SCORE_SYMBOL',
          groupable: false,
          width: '10%',
        },
        {
          text: '一次評価',
          align: 'center',
          value: 'FIRST_SCORE_SYMBOL',
          groupable: false,
          width: '10%',
        },
        {
          text: '行動要素',
          align: 'right',
          value: 'ACT_EMT_NAME',
          isOpen: true,
        },
      ],
    };
  },
  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    // 初期設定
    this.isEdit = true;
    this.evalNoCurrentSelf = Number(this.completeNo);
    this.evalNoCurrentFirst = Number(this.completeNo);
    this.hasWrong = false;

    // データ表示済みフラグを初期化
    this.isDataRead = false;

    // データ取得処理
    this.get_symbol();

    // 2025.3.15 初期処理で状態を更新するのを中止
    /*
    if (this.entryKind == config.ENTRY_KIND_ENTRY) {
      // 新規登録の場合、評価状態更新
      this.updateEvalStatusInfo();
    }
    */
  },

  methods: {
    next() {
      this.$emit('next');
    },
    asyncDialogBack() {
      // 次画面へ遷移
      if (!this.hasTabSwichEvent) {
        if (this.hasWrong) {
          // 状態不正の場合、ログアウト
          this.$router.push({ name: 'Login' });
        } else {
          this.$emit('next');
        }
      }
    },
    tabSwitchEvent() {
      if (this.isDataRead && this.evalKind == config.EVAL_KIND_SELF) {
        // タブ遷移切替は、データ表示済みで、且つ、自己評価のみ
        this.hasTabSwichEvent = true;
        // 確認ダイアログ表示
        this.confirmMessage = this.humanPowerTitle + '情報を変更しますか？';
        this.$swal({
          icon: 'warning',
          title: config.SYSTEM_NAME,
          text: this.confirmMessage,
          buttons: true,
        }).then((isOkButton) => {
          if (isOkButton) {
            // 入力チェック
            var retMessage = this.checkActEmtScore();
            if (!retMessage) {
              // 正常の場合、保存処理開始
              this.saveEvaluationInfoRequest();
            } else {
              // エラーの場合、エラーメッセージ表示
              retMessage =
                this.currentTabName +
                'の保存ができませんでした。 \n\n 理由:\n ' +
                retMessage;
              this.$swal({
                icon: 'info',
                title: config.SYSTEM_NAME,
                text: retMessage,
              });
            }
          }
        });
      }
    },
    change_confirm() {
      this.hasTabSwichEvent = false;
      // 入力チェック
      var retMessage = this.checkActEmtScore();
      if (retMessage) {
        this.$refs.dialog.open('info', retMessage);
        return;
      }
      // 確認ダイアログ表示
      this.confirmMessage = this.humanPowerTitle + '情報を変更しますか？';
      this.$refs.confirm.open();
    },
    checkActEmtScore() {
      var retMessage = '';
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // ----- 自己評価の場合
        // 行動目標1
        if (
          this.actEmt1Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt1Goal1SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt1Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt1Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt1Goal2SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt1Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        // 行動目標2
        if (
          this.actEmt2Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt2Goal1SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt2Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt2Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt2Goal2SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt2Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        // 行動目標3
        if (
          this.actEmt3Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt3Goal1SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt3Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt3Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt3Goal2SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt3Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        // 行動目標4
        if (
          this.actEmt4Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt4Goal1SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt4Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt4Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt4Goal2SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt4Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        // 行動目標5
        if (
          this.actEmt5Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt5Goal1SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt5Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt5Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt5Goal2SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt5Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        // 行動目標6
        if (
          this.actEmt6Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt6Goal1SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt6Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt6Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt6Goal2SelfScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt6Name + message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY;
        }
      } else {
        // ----- 一次評価の場合
        // 行動目標1
        if (
          this.actEmt1Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt1Goal1FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt1Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt1Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt1Goal2FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt1Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        // 行動目標2
        if (
          this.actEmt2Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt2Goal1FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt2Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt2Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt2Goal2FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt2Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        // 行動目標3
        if (
          this.actEmt3Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt3Goal1FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt3Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt3Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt3Goal2FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt3Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        // 行動目標4
        if (
          this.actEmt4Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt4Goal1FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt4Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt4Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt4Goal2FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt4Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        // 行動目標5
        if (
          this.actEmt5Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt5Goal1FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt5Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt5Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt5Goal2FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt5Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        // 行動目標6
        if (
          this.actEmt6Content1 != config.GOAL_EMPTY_STRING &&
          this.actEmt6Goal1FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt6Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
        if (
          this.actEmt6Content2 != config.GOAL_EMPTY_STRING &&
          this.actEmt6Goal2FirstScore == config.GOAL_INIT_VAL
        ) {
          return this.actEmt6Name + message.MSG_ACT_EMT_FIRST_SCORE_NO_ENTRY;
        }
      }
      return retMessage;
    },
    saveEvaluationInfo() {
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
      // 人間力情報更新
      this.saveEvaluationInfoRequest();
    },
    saveEvaluationInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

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
          // 評価データ取得
          const items = response.data[0];
          if (items == null) {
            this.$refs.dialog.open('info', message.MSG_INFO_EVALUATION_NO_DATA);
            return;
          }

          this.hasWrong = false; // 状態不正 初期化(なし)
          let evalName = '';

          // 評価状態チェック(登録の場合のみ)
          if (this.entryKind == config.ENTRY_KIND_ENTRY) {
            if (this.evalKind == config.EVAL_KIND_SELF) {
              // 自己評価の場合
              if (
                response.data[0].EVAL_STATUS != config.EVAL_STATUS_SELF_WAIT &&
                response.data[0].EVAL_STATUS != config.EVAL_STATUS_SELF_DURING
              ) {
                this.hasWrong = true; // 状態不正あり
                evalName = '自己評価';
              }
            } else {
              // 一次評価の場合
              if (
                response.data[0].EVAL_STATUS != config.EVAL_STATUS_FIRST_WAIT &&
                response.data[0].EVAL_STATUS != config.EVAL_STATUS_FIRST_DURING
              ) {
                this.hasWrong = true; // 状態不正あり
                evalName = '一次評価';
              }
            }
          }

          if (this.hasWrong) {
            // 状態不正の場合、メッセージを表示してログアウト
            if (!this.hasTabSwichEvent) {
              var msgStr =
                '現在、評価の状態は「' +
                evalName +
                '」ではありません。\n' +
                ' 操作で不具合が発生する可能性があるため、Hitonobiをログアウトします。';
              this.$refs.asyncdialog.open('info', msgStr);
            } else {
              // タブ切替遷移時
              var msgStrTab =
                '現在、評価の状態は「' +
                evalName +
                '」ではありません。\n' +
                '操作で不具合が発生する可能性があるため、Hitonobiをログアウトします。';

              this.$swal({
                icon: 'warning',
                title: config.SYSTEM_NAME,
                text: msgStrTab,
              }).then((isOkButton) => {
                if (isOkButton) {
                  this.$router.push({ name: 'Login' });
                }
              });
            }
            return;
          } else {
            // 評価番号設定
            var evalNo = 0;
            if (this.evalKind == config.EVAL_KIND_SELF) {
              // 自己評価の場合
              evalNo = this.evalNoCurrentSelf;
            } else {
              // 上記以外は一次評価
              evalNo = this.evalNoCurrentFirst;
            }

            // 評価設定
            if (this.evalKind == config.EVAL_KIND_SELF) {
              // 自己評価で、且つ、新規登録の場合、一次評価に自己評価の値を設定
              if (this.entryKind == config.ENTRY_KIND_ENTRY) {
                this.actEmt1Goal1FirstScore = this.actEmt1Goal1SelfScore;
                this.actEmt1Goal2FirstScore = this.actEmt1Goal2SelfScore;
                this.actEmt2Goal1FirstScore = this.actEmt2Goal1SelfScore;
                this.actEmt2Goal2FirstScore = this.actEmt2Goal2SelfScore;
                this.actEmt3Goal1FirstScore = this.actEmt3Goal1SelfScore;
                this.actEmt3Goal2FirstScore = this.actEmt3Goal2SelfScore;
                this.actEmt4Goal1FirstScore = this.actEmt4Goal1SelfScore;
                this.actEmt4Goal2FirstScore = this.actEmt4Goal2SelfScore;
                this.actEmt5Goal1FirstScore = this.actEmt5Goal1SelfScore;
                this.actEmt5Goal2FirstScore = this.actEmt5Goal2SelfScore;
                this.actEmt6Goal1FirstScore = this.actEmt6Goal1SelfScore;
                this.actEmt6Goal2FirstScore = this.actEmt6Goal2SelfScore;
              }
            }

            // 評価状態
            var evalStatus = this.evalStatus;
            if (this.entryKind == config.ENTRY_KIND_ENTRY) {
              // 新規登録の場合、評価状態を更新
              evalStatus = config.EVAL_STATUS_SELF_DURING;
              if (this.evalKind == config.EVAL_KIND_FIRST) {
                evalStatus = config.EVAL_STATUS_FIRST_DURING;
              }
            }

            // 評価区分
            var evalKindStr = config.EVAL_KIND_SELF_STR;
            if (this.evalKind == config.EVAL_KIND_FIRST) {
              evalKindStr = config.EVAL_KIND_FIRST_STR;
            }

            // 共通
            this.updateAt = moment().format('YYYYMMDDHHmmss');

            //----- 行動要素情報更新リクエストPOST
            axios
              .post(
                config.CONNECT_EVALUATIONS_URL +
                  '/Evaluations/manages/evaluation/actemt/update/' +
                  evalKindStr,
                {
                  SESSION_ID: userInfo.SESSION_ID,
                  SESSION_USER_ID: userInfo.USER_ID,
                  EVAL_NO: evalNo,

                  GOAL_ID: this.goalId,
                  USER_ID: this.userId,
                  PERIOD_ID: this.periodId,
                  ACT_EMT_1_GOAL1_SELF_SCORE: this.actEmt1Goal1SelfScore,
                  ACT_EMT_1_GOAL2_SELF_SCORE: this.actEmt1Goal2SelfScore,
                  ACT_EMT_2_GOAL1_SELF_SCORE: this.actEmt2Goal1SelfScore,
                  ACT_EMT_2_GOAL2_SELF_SCORE: this.actEmt2Goal2SelfScore,
                  ACT_EMT_3_GOAL1_SELF_SCORE: this.actEmt3Goal1SelfScore,
                  ACT_EMT_3_GOAL2_SELF_SCORE: this.actEmt3Goal2SelfScore,
                  ACT_EMT_4_GOAL1_SELF_SCORE: this.actEmt4Goal1SelfScore,
                  ACT_EMT_4_GOAL2_SELF_SCORE: this.actEmt4Goal2SelfScore,
                  ACT_EMT_5_GOAL1_SELF_SCORE: this.actEmt5Goal1SelfScore,
                  ACT_EMT_5_GOAL2_SELF_SCORE: this.actEmt5Goal2SelfScore,
                  ACT_EMT_6_GOAL1_SELF_SCORE: this.actEmt6Goal1SelfScore,
                  ACT_EMT_6_GOAL2_SELF_SCORE: this.actEmt6Goal2SelfScore,
                  ACT_EMT_1_GOAL1_FIRST_SCORE: this.actEmt1Goal1FirstScore,
                  ACT_EMT_1_GOAL2_FIRST_SCORE: this.actEmt1Goal2FirstScore,
                  ACT_EMT_2_GOAL1_FIRST_SCORE: this.actEmt2Goal1FirstScore,
                  ACT_EMT_2_GOAL2_FIRST_SCORE: this.actEmt2Goal2FirstScore,
                  ACT_EMT_3_GOAL1_FIRST_SCORE: this.actEmt3Goal1FirstScore,
                  ACT_EMT_3_GOAL2_FIRST_SCORE: this.actEmt3Goal2FirstScore,
                  ACT_EMT_4_GOAL1_FIRST_SCORE: this.actEmt4Goal1FirstScore,
                  ACT_EMT_4_GOAL2_FIRST_SCORE: this.actEmt4Goal2FirstScore,
                  ACT_EMT_5_GOAL1_FIRST_SCORE: this.actEmt5Goal1FirstScore,
                  ACT_EMT_5_GOAL2_FIRST_SCORE: this.actEmt5Goal2FirstScore,
                  ACT_EMT_6_GOAL1_FIRST_SCORE: this.actEmt6Goal1FirstScore,
                  ACT_EMT_6_GOAL2_FIRST_SCORE: this.actEmt6Goal2FirstScore,
                  EVAL_STATUS: evalStatus,
                  UPDATED_AT: this.updateAt,
                }
              )
              .then((response) => {
                // ローディング画像終了
                this.loading = false;
                let msgStr = '';
                if (response.status == 200) {
                  if (this.evalKind == config.EVAL_KIND_SELF) {
                    // 自己評価
                    msgStr = '自己評価の更新が成功しました。';
                  } else {
                    // 一次評価
                    msgStr = '一次評価の更新が成功しました。';
                  }
                  if (!this.hasTabSwichEvent) {
                    this.$refs.asyncdialog.open('info', msgStr);
                  } else {
                    // タブ切替遷移時
                    this.$swal({
                      icon: 'success',
                      title: config.SYSTEM_NAME,
                      text: this.currentTabName + ' ' + msgStr,
                    });
                  }
                }
              })
              .catch((error) => {
                // ローディング画像終了
                this.loading = false;

                let errStr = '';
                if (error.status == 400) {
                  errStr = message.MSG_ERROR_SESSION_ERROR + error;
                  if (!this.hasTabSwichEvent) {
                    this.$refs.dialog.open('error', errStr);
                  } else {
                    // タブ切替遷移時
                    this.$swal({
                      icon: 'error',
                      title: config.SYSTEM_NAME,
                      text: errStr,
                    });
                  }
                } else {
                  errStr = message.MSG_ERROR_SYTEM_ERROR + error;
                  if (!this.hasTabSwichEvent) {
                    this.$refs.dialog.open('error', errStr);
                  } else {
                    // タブ切替遷移時
                    this.$swal({
                      icon: 'error',
                      title: config.SYSTEM_NAME,
                      text: errStr,
                    });
                  }
                }
                this.resolve(true);
                this.dialog = false;
              });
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

    receiveActGoalScore(
      groupId,
      actSelfScore1,
      actSelfScore2,
      actFirstScore1,
      actFirstScore2
    ) {
      // ダイアログから受信したデータを設定
      if (groupId == 1) {
        // 行動要素1
        this.actEmt1Goal1SelfScore = actSelfScore1;
        this.actEmt1Goal2SelfScore = actSelfScore2;
        this.actEmt1Goal1FirstScore = actFirstScore1;
        this.actEmt1Goal2FirstScore = actFirstScore2;
      } else if (groupId == 2) {
        // 行動要素2
        this.actEmt2Goal1SelfScore = actSelfScore1;
        this.actEmt2Goal2SelfScore = actSelfScore2;
        this.actEmt2Goal1FirstScore = actFirstScore1;
        this.actEmt2Goal2FirstScore = actFirstScore2;
      } else if (groupId == 3) {
        // 行動要素3
        this.actEmt3Goal1SelfScore = actSelfScore1;
        this.actEmt3Goal2SelfScore = actSelfScore2;
        this.actEmt3Goal1FirstScore = actFirstScore1;
        this.actEmt3Goal2FirstScore = actFirstScore2;
      } else if (groupId == 4) {
        // 行動要素4
        this.actEmt4Goal1SelfScore = actSelfScore1;
        this.actEmt4Goal2SelfScore = actSelfScore2;
        this.actEmt4Goal1FirstScore = actFirstScore1;
        this.actEmt4Goal2FirstScore = actFirstScore2;
      } else if (groupId == 5) {
        // 行動要素5
        this.actEmt5Goal1SelfScore = actSelfScore1;
        this.actEmt5Goal2SelfScore = actSelfScore2;
        this.actEmt5Goal1FirstScore = actFirstScore1;
        this.actEmt5Goal2FirstScore = actFirstScore2;
      } else if (groupId == 6) {
        // 行動要素6
        this.actEmt6Goal1SelfScore = actSelfScore1;
        this.actEmt6Goal2SelfScore = actSelfScore2;
        this.actEmt6Goal1FirstScore = actFirstScore1;
        this.actEmt6Goal2FirstScore = actFirstScore2;
      }

      // 一覧に値設定
      this.settingActGoalScore();
    },
    edit(item) {
      // 編集OKの場合のみ処理を行う
      if (!this.isEdit || item == null) {
        return;
      }

      var groupId = 0;
      var actEmtId = '';
      var actEmtName = '';
      var actEmtContent1 = '';
      var actEmtContent2 = '';
      var actSelfScore1 = 0;
      var actSelfScore2 = 0;
      var actFirstScore1 = 0;
      var actFirstScore2 = 0;

      groupId = item.GROUP_ID;
      actEmtId = item.ACT_EMT_ID;
      actEmtName = item.ACT_EMT_NAME.replace(
        groupId + config.ACT_EMT_NAME_ADD_STR,
        ''
      );
      for (var i = 0; i < this.items.length; i++) {
        if (this.items[i].GROUP_ID == groupId) {
          if (this.items[i].ORDER == 1) {
            actEmtContent1 = this.items[i].ACT_EMT_CONTENT;
            actSelfScore1 = Number(this.items[i].SELF_SCORE_VAL);
            actFirstScore1 = Number(this.items[i].FIRST_SCORE_VAL);
          } else {
            actEmtContent2 = this.items[i].ACT_EMT_CONTENT;
            actSelfScore2 = Number(this.items[i].SELF_SCORE_VAL);
            actFirstScore2 = Number(this.items[i].FIRST_SCORE_VAL);
          }
        }
      }

      this.$refs.edit.open(
        this.goalId,
        this.userId,
        this.periodId,
        this.evalKind,
        groupId,
        actEmtId,
        actEmtName,
        actEmtContent1,
        actEmtContent2,
        actSelfScore1,
        actSelfScore2,
        actFirstScore1,
        actFirstScore2,
        this.evalNoCurrentSelf,
        this.evalNoCurrentFirst,
        this.evalStatus,

        this.symbolMark1,
        this.symbolMark2,
        this.symbolMark3,
        this.symbolMark4,
        this.symbolMark5,
        this.symbolPoint1,
        this.symbolPoint2,
        this.symbolPoint3,
        this.symbolPoint4,
        this.symbolPoint5,
        this.symbolExample1,
        this.symbolExample2,
        this.symbolExample3,
        this.symbolExample4,
        this.symbolExample5,
        this.symbolExpiration1,
        this.symbolExpiration2,
        this.symbolExpiration3,
        this.symbolExpiration4,
        this.symbolExpiration5,
        this.humanPowerTitle
      );
    },
    async updateEvalStatusInfo() {
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 評価状態
      var evalStatus = config.EVAL_STATUS_SELF_DURING;
      if (this.evalKind == config.EVAL_KIND_FIRST) {
        evalStatus = config.EVAL_STATUS_FIRST_DURING;
      }

      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 評価状態更新リクエストPOST
      await axios
        .post(
          config.CONNECT_EVALUATIONS_URL + '/Evaluations/evalstatus/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            USER_ID: this.userId,
            EVAL_STATUS: evalStatus,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          let msgStr = '';
          if (response.status != 200) {
            msgStr = '評価状態の更新が失敗しました。';
            this.$refs.dialog.open('info', msgStr);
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
          this.resolve(true);
          this.dialog = false;
        });
    },
    async get_symbol() {
      this.loading = true;

      if (this.userInfo == null) {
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
            '/Evaluations/manages/period/primary/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.periodId
        )
        .then((response) => {
          // 評価記号データ取得
          const items = response.data[0];
          this.symbolMark1 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_1
          );
          this.symbolMark2 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_2
          );
          this.symbolMark3 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_3
          );
          this.symbolMark4 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_4
          );
          this.symbolMark5 = this.symbolMark4 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_5
          );

          this.symbolPoint1 = Number(items.SYMBOL_POINT_1);
          this.symbolPoint2 = Number(items.SYMBOL_POINT_2);
          this.symbolPoint3 = Number(items.SYMBOL_POINT_3);
          this.symbolPoint4 = Number(items.SYMBOL_POINT_4);
          this.symbolPoint5 = Number(items.SYMBOL_POINT_5);

          this.symbolExample1 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_1
          );
          this.symbolExample2 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_2
          );
          this.symbolExample3 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_3
          );
          this.symbolExample4 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_4
          );
          this.symbolExample5 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_5
          );

          this.symbolExpiration1 = items.SYMBOL_EXPIRATION_1;
          this.symbolExpiration2 = items.SYMBOL_EXPIRATION_2;
          this.symbolExpiration3 = items.SYMBOL_EXPIRATION_3;
          this.symbolExpiration4 = items.SYMBOL_EXPIRATION_4;
          this.symbolExpiration5 = items.SYMBOL_EXPIRATION_5;

          // 凡例作成
          this.actExample = '';
          if (this.symbolExpiration1 == config.USE_IN) {
            this.actExample =
              this.actExample +
              this.symbolMark1 +
              ' (' +
              this.symbolExample1 +
              ') = ' +
              this.symbolPoint1 +
              '点 ';
          }
          if (this.symbolExpiration2 == config.USE_IN) {
            if (this.actExample) {
              this.actExample = this.actExample + '、';
            }
            this.actExample =
              this.actExample +
              this.symbolMark2 +
              ' (' +
              this.symbolExample2 +
              ') = ' +
              this.symbolPoint2 +
              '点 ';
          }
          if (this.symbolExpiration3 == config.USE_IN) {
            if (this.actExample) {
              this.actExample = this.actExample + '、';
            }
            this.actExample =
              this.actExample +
              this.symbolMark3 +
              ' (' +
              this.symbolExample3 +
              ') = ' +
              this.symbolPoint3 +
              '点 ';
          }
          if (this.symbolExpiration4 == config.USE_IN) {
            if (this.actExample) {
              this.actExample = this.actExample + '、';
            }
            this.actExample =
              this.actExample +
              this.symbolMark4 +
              ' (' +
              this.symbolExample4 +
              ') = ' +
              this.symbolPoint4 +
              '点 ';
          }
          if (this.symbolExpiration5 == config.USE_IN) {
            if (this.actExample) {
              this.actExample = this.actExample + '、';
            }
            this.actExample =
              this.actExample +
              this.symbolMark5 +
              ' (' +
              this.symbolExample5 +
              ') = ' +
              this.symbolPoint5 +
              '点 ';
          }

          // 評価情報取得
          this.getEvaluationItems();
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
    async getEvaluationItems() {
      this.loading = true;
      await axios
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

          // 人間力タイトル
          this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
          this.humanPowerTitleMsg = this.humanPowerTitle + config.MESSAGE_EDIT;
          this.currentWeight = Number(response.data[0].HUMAN_POWER_RATE);
          this.totalWeight = 0;

          // 状態
          this.evalStatus = response.data[0].EVAL_STATUS;

          // ----- 一次評価の最終月判定
          if (this.evalKind == config.EVAL_KIND_FIRST) {
            // 一次評価の場合
            var evalNum = Number(response.data[0].EVAL_NUM);
            var evalNoCompleteFirst =
              Number(response.data[0].EVAL_NO_COMPLETE_FIRST) + 1;
            if (evalNum == evalNoCompleteFirst) {
              // 最終月の場合
              this.isFirstLastEdit = true;
            } else {
              // 最終月以外の場合
              this.isFirstLastEdit = false;
            }
          } else {
            // 上記以外
            this.isFirstLastEdit = false;
          }

          // ----- 緒言設定
          // 行動要素1
          this.actEmt1Id = response.data[0].ACT_EMT_1_ID;
          this.actEmt1Name = response.data[0].ACT_EMT_1_NAME;
          this.actEmt1Content1 = response.data[0].ACT_EMT_1_CONTENT1;
          this.actEmt1Content2 = response.data[0].ACT_EMT_1_CONTENT2;
          this.actEmt1Weight1 = Number(response.data[0].ACT_EMT_1_WEIGHT1);
          this.actEmt1Weight2 = Number(response.data[0].ACT_EMT_1_WEIGHT2);

          // 行動要素2
          this.actEmt2Id = response.data[0].ACT_EMT_2_ID;
          this.actEmt2Name = response.data[0].ACT_EMT_2_NAME;
          this.actEmt2Content1 = response.data[0].ACT_EMT_2_CONTENT1;
          this.actEmt2Content2 = response.data[0].ACT_EMT_2_CONTENT2;
          this.actEmt2Weight1 = Number(response.data[0].ACT_EMT_2_WEIGHT1);
          this.actEmt2Weight2 = Number(response.data[0].ACT_EMT_2_WEIGHT2);

          // 行動要素3
          this.actEmt3Id = response.data[0].ACT_EMT_3_ID;
          this.actEmt3Name = response.data[0].ACT_EMT_3_NAME;
          this.actEmt3Content1 = response.data[0].ACT_EMT_3_CONTENT1;
          this.actEmt3Content2 = response.data[0].ACT_EMT_3_CONTENT2;
          this.actEmt3Weight1 = Number(response.data[0].ACT_EMT_3_WEIGHT1);
          this.actEmt3Weight2 = Number(response.data[0].ACT_EMT_3_WEIGHT2);

          // 行動要素4
          this.actEmt4Id = response.data[0].ACT_EMT_4_ID;
          this.actEmt4Name = response.data[0].ACT_EMT_4_NAME;
          this.actEmt4Content1 = response.data[0].ACT_EMT_4_CONTENT1;
          this.actEmt4Content2 = response.data[0].ACT_EMT_4_CONTENT2;
          this.actEmt4Weight1 = Number(response.data[0].ACT_EMT_4_WEIGHT1);
          this.actEmt4Weight2 = Number(response.data[0].ACT_EMT_4_WEIGHT2);

          // 行動要素5
          this.actEmt5Id = response.data[0].ACT_EMT_5_ID;
          this.actEmt5Name = response.data[0].ACT_EMT_5_NAME;
          this.actEmt5Content1 = response.data[0].ACT_EMT_5_CONTENT1;
          this.actEmt5Content2 = response.data[0].ACT_EMT_5_CONTENT2;
          this.actEmt5Weight1 = Number(response.data[0].ACT_EMT_5_WEIGHT1);
          this.actEmt5Weight2 = Number(response.data[0].ACT_EMT_5_WEIGHT2);

          // 行動要素6
          this.actEmt6Id = response.data[0].ACT_EMT_6_ID;
          this.actEmt6Name = response.data[0].ACT_EMT_6_NAME;
          this.actEmt6Content1 = response.data[0].ACT_EMT_6_CONTENT1;
          this.actEmt6Content2 = response.data[0].ACT_EMT_6_CONTENT2;
          this.actEmt6Weight1 = Number(response.data[0].ACT_EMT_6_WEIGHT1);
          this.actEmt6Weight2 = Number(response.data[0].ACT_EMT_6_WEIGHT2);

          // ----- 自己評価点数設定
          for (var iSelf = 1; iSelf <= 6; iSelf++) {
            for (var jSelf = 1; jSelf <= 2; jSelf++) {
              this.decideSelfScoreVal(
                response.data[0],
                iSelf,
                jSelf,
                this.evalNoCurrentSelf
              );
            }
          }

          // ----- 一次評価点数設定
          for (var iFirst = 1; iFirst <= 6; iFirst++) {
            for (var jFirst = 1; jFirst <= 2; jFirst++) {
              this.decideFirstScoreVal(
                response.data[0],
                iFirst,
                jFirst,
                this.evalNoCurrentFirst
              );
            }
          }

          // 行動目標一覧表へのデータ設定
          this.settingActGoalScore();

          // データ表示済み
          this.isDataRead = true;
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
    settingActGoalScore() {
      this.items = [];

      // 合計点数初期化
      this.currentSelfScore = 0;
      this.currentFirstScore = 0;
      var groupId = 0;

      // 目標データ取得
      if (this.actEmt1Id != config.GOAL_EMPTY_STRING) {
        groupId = groupId + 1;
        // 行動要素1-1
        if (this.actEmt1Content1 != config.GOAL_EMPTY_STRING) {
          var actEmt1_1 = {
            GROUP_ID: groupId,
            ORDER: 1,
            ACT_EMT_ID: this.actEmt1Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt1Name,
            ACT_EMT_CONTENT: this.actEmt1Content1,
            ACT_EMT_WEIGHT: this.actEmt1Weight1,
            SELF_SCORE_VAL: this.actEmt1Goal1SelfScore,
            FIRST_SCORE_VAL: this.actEmt1Goal1FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt1Goal1SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt1Goal1FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt1Goal1SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt1Goal1FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt1Goal1SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt1Goal1FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt1Weight1;
          this.items.push(actEmt1_1);
        }
        // 行動要素1-2
        if (this.actEmt1Content2 != config.GOAL_EMPTY_STRING) {
          var actEmt1_2 = {
            GROUP_ID: groupId,
            ORDER: 2,
            ACT_EMT_ID: this.actEmt1Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt1Name,
            ACT_EMT_CONTENT: this.actEmt1Content2,
            ACT_EMT_WEIGHT: this.actEmt1Weight2,
            SELF_SCORE_VAL: this.actEmt1Goal2SelfScore,
            FIRST_SCORE_VAL: this.actEmt1Goal2FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt1Goal2SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt1Goal2FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt1Goal2SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt1Goal2FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt1Goal2SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt1Goal2FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt1Weight2;
          this.items.push(actEmt1_2);
        }
      }

      if (this.actEmt2Id != config.GOAL_EMPTY_STRING) {
        groupId = groupId + 1;
        // 行動要素2-1
        if (this.actEmt2Content1 != config.GOAL_EMPTY_STRING) {
          var actEmt2_1 = {
            GROUP_ID: groupId,
            ORDER: 1,
            ACT_EMT_ID: this.actEmt2Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt2Name,
            ACT_EMT_CONTENT: this.actEmt2Content1,
            ACT_EMT_WEIGHT: this.actEmt2Weight1,
            SELF_SCORE_VAL: this.actEmt2Goal1SelfScore,
            FIRST_SCORE_VAL: this.actEmt2Goal1FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt2Goal1SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt2Goal1FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt2Goal1SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt2Goal1FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt2Goal1SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt2Goal1FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt2Weight1;
          this.items.push(actEmt2_1);
        }
        // 行動要素2-2
        if (this.actEmt2Content2 != config.GOAL_EMPTY_STRING) {
          var actEmt2_2 = {
            GROUP_ID: groupId,
            ORDER: 2,
            ACT_EMT_ID: this.actEmt2Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt2Name,
            ACT_EMT_CONTENT: this.actEmt2Content2,
            ACT_EMT_WEIGHT: this.actEmt2Weight2,
            SELF_SCORE_VAL: this.actEmt2Goal2SelfScore,
            FIRST_SCORE_VAL: this.actEmt2Goal2FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt2Goal2SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt2Goal2FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt2Goal2SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt2Goal2FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt2Goal2SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt2Goal2FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt2Weight2;
          this.items.push(actEmt2_2);
        }
      }

      if (this.actEmt3Id != config.GOAL_EMPTY_STRING) {
        groupId = groupId + 1;
        // 行動要素3-1
        if (this.actEmt3Content1 != config.GOAL_EMPTY_STRING) {
          var actEmt3_1 = {
            GROUP_ID: groupId,
            ORDER: 1,
            ACT_EMT_ID: this.actEmt3Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt3Name,
            ACT_EMT_CONTENT: this.actEmt3Content1,
            ACT_EMT_WEIGHT: this.actEmt3Weight1,
            SELF_SCORE_VAL: this.actEmt3Goal1SelfScore,
            FIRST_SCORE_VAL: this.actEmt3Goal1FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt3Goal1SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt3Goal1FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt3Goal1SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt3Goal1FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt3Goal1SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt3Goal1FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt3Weight1;
          this.items.push(actEmt3_1);
        }
        // 行動要素3-2
        if (this.actEmt3Content2 != config.GOAL_EMPTY_STRING) {
          var actEmt3_2 = {
            GROUP_ID: groupId,
            ORDER: 2,
            ACT_EMT_ID: this.actEmt3Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt3Name,
            ACT_EMT_CONTENT: this.actEmt3Content2,
            ACT_EMT_WEIGHT: this.actEmt3Weight2,
            SELF_SCORE_VAL: this.actEmt3Goal2SelfScore,
            FIRST_SCORE_VAL: this.actEmt3Goal2FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt3Goal2SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt3Goal2FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt3Goal2SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt3Goal2FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt3Goal2SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt3Goal2FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt3Weight2;
          this.items.push(actEmt3_2);
        }
      }

      if (this.actEmt4Id != config.GOAL_EMPTY_STRING) {
        groupId = groupId + 1;
        // 行動要素4-1
        if (this.actEmt4Content1 != config.GOAL_EMPTY_STRING) {
          var actEmt4_1 = {
            GROUP_ID: groupId,
            ORDER: 1,
            ACT_EMT_ID: this.actEmt4Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt4Name,
            ACT_EMT_CONTENT: this.actEmt4Content1,
            ACT_EMT_WEIGHT: this.actEmt4Weight1,
            SELF_SCORE_VAL: this.actEmt4Goal1SelfScore,
            FIRST_SCORE_VAL: this.actEmt4Goal1FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt4Goal1SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt4Goal1FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt4Goal1SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt4Goal1FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt4Goal1SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt4Goal1FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt4Weight1;
          this.items.push(actEmt4_1);
        }
        // 行動要素4-2
        if (this.actEmt4Content2 != config.GOAL_EMPTY_STRING) {
          var actEmt4_2 = {
            GROUP_ID: groupId,
            ORDER: 2,
            ACT_EMT_ID: this.actEmt4Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt4Name,
            ACT_EMT_CONTENT: this.actEmt4Content2,
            ACT_EMT_WEIGHT: this.actEmt4Weight2,
            SELF_SCORE_VAL: this.actEmt4Goal2SelfScore,
            FIRST_SCORE_VAL: this.actEmt4Goal2FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt4Goal2SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt4Goal2FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt4Goal2SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt4Goal2FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt4Goal2SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt4Goal2FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt4Weight2;
          this.items.push(actEmt4_2);
        }
      }

      if (this.actEmt5Id != config.GOAL_EMPTY_STRING) {
        groupId = groupId + 1;
        // 行動要素5-1
        if (this.actEmt5Content1 != config.GOAL_EMPTY_STRING) {
          var actEmt5_1 = {
            GROUP_ID: groupId,
            ORDER: 1,
            ACT_EMT_ID: this.actEmt5Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt5Name,
            ACT_EMT_CONTENT: this.actEmt5Content1,
            ACT_EMT_WEIGHT: this.actEmt5Weight1,
            SELF_SCORE_VAL: this.actEmt5Goal1SelfScore,
            FIRST_SCORE_VAL: this.actEmt5Goal1FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt5Goal1SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt5Goal1FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt5Goal1SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt5Goal1FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt5Goal1SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt5Goal1FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt5Weight1;
          this.items.push(actEmt5_1);
        }
        // 行動要素5-2
        if (this.actEmt5Content2 != config.GOAL_EMPTY_STRING) {
          var actEmt5_2 = {
            GROUP_ID: groupId,
            ORDER: 2,
            ACT_EMT_ID: this.actEmt5Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt5Name,
            ACT_EMT_CONTENT: this.actEmt5Content2,
            ACT_EMT_WEIGHT: this.actEmt5Weight2,
            SELF_SCORE_VAL: this.actEmt5Goal2SelfScore,
            FIRST_SCORE_VAL: this.actEmt5Goal2FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt5Goal2SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt5Goal2FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt5Goal2SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt5Goal2FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt5Goal2SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt5Goal2FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt5Weight2;
          this.items.push(actEmt5_2);
        }
      }

      if (this.actEmt6Id != config.GOAL_EMPTY_STRING) {
        groupId = groupId + 1;
        // 行動要素6-1
        if (this.actEmt6Content1 != config.GOAL_EMPTY_STRING) {
          var actEmt6_1 = {
            GROUP_ID: groupId,
            ORDER: 1,
            ACT_EMT_ID: this.actEmt6Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt6Name,
            ACT_EMT_CONTENT: this.actEmt6Content1,
            ACT_EMT_WEIGHT: this.actEmt6Weight1,
            SELF_SCORE_VAL: this.actEmt6Goal1SelfScore,
            FIRST_SCORE_VAL: this.actEmt6Goal1FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt6Goal1SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt6Goal1FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt6Goal1SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt6Goal1FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt6Goal1SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt6Goal1FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt6Weight1;
          this.items.push(actEmt6_1);
        }
        // 行動要素6-2
        if (this.actEmt6Content2 != config.GOAL_EMPTY_STRING) {
          var actEmt6_2 = {
            GROUP_ID: groupId,
            ORDER: 2,
            ACT_EMT_ID: this.actEmt6Id,
            ACT_EMT_NAME:
              groupId + config.ACT_EMT_NAME_ADD_STR + this.actEmt6Name,
            ACT_EMT_CONTENT: this.actEmt6Content2,
            ACT_EMT_WEIGHT: this.actEmt6Weight2,
            SELF_SCORE_VAL: this.actEmt6Goal2SelfScore,
            FIRST_SCORE_VAL: this.actEmt6Goal2FirstScore,
            SELF_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt6Goal2SelfScore
            ),
            FIRST_SCORE_VAL_SHOW: convertInitScoreVal(
              this.actEmt6Goal2FirstScore
            ),
            SELF_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt6Goal2SelfScore
            ),
            FIRST_SCORE_SYMBOL: this.decideScoreSymbol(
              this.actEmt6Goal2FirstScore
            ),
          };
          this.currentSelfScore =
            this.currentSelfScore +
            convertInitScoreVal(this.actEmt6Goal2SelfScore);
          this.currentFirstScore =
            this.currentFirstScore +
            convertInitScoreVal(this.actEmt6Goal2FirstScore);
          this.totalWeight = this.totalWeight + this.actEmt6Weight2;
          this.items.push(actEmt6_2);
        }
      }
    },
    getTotalSelf(items) {
      let total = 0;
      total = items.reduce((prev, current) => {
        return prev + current.SELF_SCORE_VAL_SHOW;
      }, 0);
      return total;
    },
    getTotalFirst(items) {
      let total = 0;
      total = items.reduce((prev, current) => {
        return prev + current.FIRST_SCORE_VAL_SHOW;
      }, 0);
      return total;
    },
    decideSelfScoreVal(item, groupId, orderId, evalNo) {
      var retSelfScore = 0;
      if (groupId == 1) {
        if (orderId == 1) {
          // 行動要素1-1
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_1_GOAL1_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt1Goal1SelfScore = retSelfScore;
        } else if (orderId == 2) {
          // 行動要素1-2
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_1_GOAL2_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt1Goal2SelfScore = retSelfScore;
        }
      } else if (groupId == 2) {
        if (orderId == 1) {
          // 行動要素2-1
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_2_GOAL1_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt2Goal1SelfScore = retSelfScore;
        } else if (orderId == 2) {
          // 行動要素2-2
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_2_GOAL2_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt2Goal2SelfScore = retSelfScore;
        }
      } else if (groupId == 3) {
        if (orderId == 1) {
          // 行動要素3-1
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_3_GOAL1_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt3Goal1SelfScore = retSelfScore;
        } else if (orderId == 2) {
          // 行動要素3-2
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_3_GOAL2_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt3Goal2SelfScore = retSelfScore;
        }
      } else if (groupId == 4) {
        if (orderId == 1) {
          // 行動要素4-1
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_4_GOAL1_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt4Goal1SelfScore = retSelfScore;
        } else if (orderId == 2) {
          // 行動要素4-2
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_4_GOAL2_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt4Goal2SelfScore = retSelfScore;
        }
      } else if (groupId == 5) {
        if (orderId == 1) {
          // 行動要素5-1
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_5_GOAL1_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt5Goal1SelfScore = retSelfScore;
        } else if (orderId == 2) {
          // 行動要素5-2
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_5_GOAL2_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt5Goal2SelfScore = retSelfScore;
        }
      } else if (groupId == 6) {
        if (orderId == 1) {
          // 行動要素6-1
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_6_GOAL1_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt6Goal1SelfScore = retSelfScore;
        } else if (orderId == 2) {
          // 行動要素6-2
          if (evalNo == 1) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_1;
          } else if (evalNo == 2) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_2;
          } else if (evalNo == 3) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_3;
          } else if (evalNo == 4) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_4;
          } else if (evalNo == 5) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_5;
          } else if (evalNo == 6) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_6;
          } else if (evalNo == 7) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_7;
          } else if (evalNo == 8) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_8;
          } else if (evalNo == 9) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_9;
          } else if (evalNo == 10) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_10;
          } else if (evalNo == 11) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_11;
          } else if (evalNo == 12) {
            retSelfScore = item.ACT_EMT_6_GOAL2_SELF_SCORE_12;
          }
          // 変数に値設定
          this.actEmt6Goal2SelfScore = retSelfScore;
        }
      }
      return retSelfScore;
    },
    decideFirstScoreVal(item, groupId, orderId, evalNo) {
      var retFirstScore = 0;
      if (groupId == 1) {
        if (orderId == 1) {
          // 行動要素1-1
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_1_GOAL1_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt1Goal1FirstScore = retFirstScore;
        } else if (orderId == 2) {
          // 行動要素1-2
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_1_GOAL2_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt1Goal2FirstScore = retFirstScore;
        }
      } else if (groupId == 2) {
        if (orderId == 1) {
          // 行動要素2-1
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_2_GOAL1_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt2Goal1FirstScore = retFirstScore;
        } else if (orderId == 2) {
          // 行動要素2-2
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_2_GOAL2_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt2Goal2FirstScore = retFirstScore;
        }
      } else if (groupId == 3) {
        if (orderId == 1) {
          // 行動要素3-1
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_3_GOAL1_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt3Goal1FirstScore = retFirstScore;
        } else if (orderId == 2) {
          // 行動要素3-2
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_3_GOAL2_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt3Goal2FirstScore = retFirstScore;
        }
      } else if (groupId == 4) {
        if (orderId == 1) {
          // 行動要素4-1
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_4_GOAL1_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt4Goal1FirstScore = retFirstScore;
        } else if (orderId == 2) {
          // 行動要素4-2
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_4_GOAL2_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt4Goal2FirstScore = retFirstScore;
        }
      } else if (groupId == 5) {
        if (orderId == 1) {
          // 行動要素5-1
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_5_GOAL1_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt5Goal1FirstScore = retFirstScore;
        } else if (orderId == 2) {
          // 行動要素5-2
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_5_GOAL2_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt5Goal2FirstScore = retFirstScore;
        }
      } else if (groupId == 6) {
        if (orderId == 1) {
          // 行動要素6-1
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_6_GOAL1_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt6Goal1FirstScore = retFirstScore;
        } else if (orderId == 2) {
          // 行動要素6-2
          if (evalNo == 1) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_1;
          } else if (evalNo == 2) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_2;
          } else if (evalNo == 3) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_3;
          } else if (evalNo == 4) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_4;
          } else if (evalNo == 5) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_5;
          } else if (evalNo == 6) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_6;
          } else if (evalNo == 7) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_7;
          } else if (evalNo == 8) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_8;
          } else if (evalNo == 9) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_9;
          } else if (evalNo == 10) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_10;
          } else if (evalNo == 11) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_11;
          } else if (evalNo == 12) {
            retFirstScore = item.ACT_EMT_6_GOAL2_FIRST_SCORE_12;
          }
          // 変数に値設定
          this.actEmt6Goal2FirstScore = retFirstScore;
        }
      }
      return retFirstScore;
    },
    decideScoreSymbol(scoreVal) {
      var retScoreSymbol = '';
      if (scoreVal == this.symbolPoint1) {
        if (this.symbolExpiration1 != config.USE_STOP) {
          retScoreSymbol = this.symbolMark1;
        }
      } else if (scoreVal == this.symbolPoint2) {
        if (this.symbolExpiration2 != config.USE_STOP) {
          retScoreSymbol = this.symbolMark2;
        }
      } else if (scoreVal == this.symbolPoint3) {
        if (this.symbolExpiration3 != config.USE_STOP) {
          retScoreSymbol = this.symbolMark3;
        }
      } else if (scoreVal == this.symbolPoint4) {
        if (this.symbolExpiration4 != config.USE_STOP) {
          retScoreSymbol = this.symbolMark4;
        }
      } else if (scoreVal == this.symbolPoint5) {
        if (this.symbolExpiration5 != config.USE_STOP) {
          retScoreSymbol = this.symbolMark5;
        }
      }
      return retScoreSymbol;
    },
  },
};
</script>
