<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ challengeGoalTitle }}</template>
    </PageHeader>

    <v-row>
      <v-col cols="12" class="pt-0 pb-0 pl-5 pr-0">
        <p>
          <small v-html="challengeGoalGuide"></small>
        </p>
      </v-col>
    </v-row>
    <v-row>
      <v-col>
        <v-data-table
          :headers="headers"
          :items="items"
          hide-default-footer
          @click:row="edit"
          :loading="loading"
          loading-text="読み込み中..."
          no-data-text="チャレンジ目標は見つかりませんでした。チャレンジ目標を設定してください。"
        >
          <template v-slot:[`item.CHG_GOAL_CONTENT`]="{ item }">
            <p
              style="padding: 16px 5px 0px 0px"
              v-html="item.CHG_GOAL_CONTENT"
            ></p>
          </template>
        </v-data-table>
      </v-col>
    </v-row>
    <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
      <v-col>
        <p>
          <small
            ><span style="margin-right: 10px">(合計)</span> 自己評価：</small
          ><span style="margin-right: 10px">{{ currentSelfScore }}</span
          ><small>一次評価：</small
          ><span style="margin-right: 10px">{{ currentFirstScore }}</span>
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
      :title="challengeGoalTitleMsg"
      :message="confirmMessage"
      buttonMessage="OK"
      @confirm="saveEvaluationInfo"
    />
    <DialogMessageAsync ref="asyncdialog" @confirm="asyncDialogBack">
    </DialogMessageAsync>
    <ChallengeTargetEdit ref="edit" @edit="receiveChgGoalScore" />
    <DialogMessage ref="dialog" />
  </div>
</template>

<script>
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import DialogMessageAsync from '@/components/Common/DialogMessageAsync.vue';
import ChallengeTargetEdit from './ChallengeTargetEdit.vue';
import message from '../../../message.js';
import axios from 'axios';
import config from '../../../const.js';
import moment from 'moment';
import { getSessionStorageItem, convertInitScoreVal } from '../../../common.js';
export default {
  components: { ChallengeTargetEdit, ConfirmDialog, DialogMessageAsync },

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
      challengeGoalTitle: '',
      challengeGoalTitleMsg: '',
      challengeGoalGuide: '',
      currentSelfScore: 0,
      currentFirstScore: 0,
      evalStatus: '',
      evalNoCurrentSelf: 0,
      evalNoCurrentFirst: 0,

      period_id: '',

      chgGoal1Content: '',
      chgGoal2Content: '',
      chgGoal3Content: '',
      chgGoal4Content: '',

      chgGoal1GoalVal: 0,
      chgGoal2GoalVal: 0,
      chgGoal3GoalVal: 0,
      chgGoal4GoalVal: 0,

      chgGoal1SelfScore: 0,
      chgGoal2SelfScore: 0,
      chgGoal3SelfScore: 0,
      chgGoal4SelfScore: 0,

      chgGoal1FirstScore: 0,
      chgGoal2FirstScore: 0,
      chgGoal3FirstScore: 0,
      chgGoal4FirstScore: 0,

      chgGoal1SecondScore: config.GOAL_INIT_VAL,
      chgGoal2SecondScore: config.GOAL_INIT_VAL,
      chgGoal3SecondScore: config.GOAL_INIT_VAL,
      chgGoal4SecondScore: config.GOAL_INIT_VAL,

      chgGoal1SelfScoreTotal: 0,
      chgGoal2SelfScoreTotal: 0,
      chgGoal3SelfScoreTotal: 0,
      chgGoal4SelfScoreTotal: 0,

      chgGoal1FirstScoreTotal: 0,
      chgGoal2FirstScoreTotal: 0,
      chgGoal3FirstScoreTotal: 0,
      chgGoal4FirstScoreTotal: 0,

      // 最終月判定に仕様
      isFirstLastEdit: false,

      // タブ切替イベントで使用
      hasTabSwichEvent: false,
      isDataRead: false, // データ表示済みフラグ

      // 不正な状態か否か
      hasWrong: false,

      isEdit: false,
      userInfo: {},
      items: [],
      headers: [
        {
          text: '表示順',
          value: 'ORDER',
        },
        {
          text: 'チャレンジ目標',
          value: 'CHG_GOAL_CONTENT',
        },
        {
          text: '自己評価',
          align: 'right',
          value: 'CHG_GOAL_SELF_SCORE_SHOW',
          width: '10%',
        },
        {
          text: '一次評価',
          align: 'right',
          value: 'CHG_GOAL_FIRST_SCORE_SHOW',
          width: '10%',
        },
        {
          text: '目標数',
          align: 'right',
          value: 'CHG_GOAL_GOAL_VAL',
          width: '10%',
        },
      ],
    };
  },
  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    // データ表示済みフラグを初期化
    this.isDataRead = false;

    // 初期設定
    this.isEdit = true;
    this.evalNoCurrentSelf = Number(this.completeNo);
    this.evalNoCurrentFirst = Number(this.completeNo);

    this.getEvaluationItems();
    // 2025.3.15 初期処理で状態を更新するのを中止
    /*
    if (this.entryKind == config.ENTRY_KIND_ENTRY) {
      this.updateEvalStatusInfo();
    }
    */
  },

  methods: {
    change(item) {
      this.$emit('change', item);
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
        this.confirmMessage = this.currentTabName + '情報を変更しますか？';
        this.$swal({
          icon: 'warning',
          title: config.SYSTEM_NAME,
          text: this.confirmMessage,
          buttons: true,
        }).then((isOkButton) => {
          if (isOkButton) {
            // 入力チェック
            var retMessage = this.checkChgScore();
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
      var retMessage = this.checkChgScore();
      if (retMessage) {
        this.$refs.dialog.open('info', retMessage);
        return;
      }
      // 確認ダイアログ表示
      this.confirmMessage = this.challengeGoalTitle + '情報を変更しますか？';
      this.$refs.confirm.open();
    },
    checkChgScore() {
      var retMessage = '';
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // ----- 自己評価の場合
        // チャレンジ目標1
        if (
          this.chgGoal1Content != config.GOAL_EMPTY_STRING &&
          this.chgGoal1SelfScore == config.GOAL_INIT_VAL
        ) {
          return (
            this.challengeGoalTitle +
            ' 1 ' +
            message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY
          );
        }
        // チャレンジ目標2
        if (
          this.chgGoal2Content != config.GOAL_EMPTY_STRING &&
          this.chgGoal2SelfScore == config.GOAL_INIT_VAL
        ) {
          return (
            this.challengeGoalTitle +
            ' 2 ' +
            message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY
          );
        }
        // チャレンジ目標3
        if (
          this.chgGoal3Content != config.GOAL_EMPTY_STRING &&
          this.chgGoal3SelfScore == config.GOAL_INIT_VAL
        ) {
          return (
            this.challengeGoalTitle +
            ' 3 ' +
            message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY
          );
        }
        // チャレンジ目標2
        if (
          this.chgGoal4Content != config.GOAL_EMPTY_STRING &&
          this.chgGoal4SelfScore == config.GOAL_INIT_VAL
        ) {
          return (
            this.challengeGoalTitle +
            ' 4 ' +
            message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY
          );
        }
      } else {
        // ----- 一次評価の場合
        if (
          this.chgGoal1Content != config.GOAL_EMPTY_STRING &&
          this.chgGoal1FirstScore == config.GOAL_INIT_VAL
        ) {
          return (
            this.challengeGoalTitle +
            ' 1 ' +
            message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY
          );
        }
        // チャレンジ目標2
        if (
          this.chgGoal2Content != config.GOAL_EMPTY_STRING &&
          this.chgGoal2FirstScore == config.GOAL_INIT_VAL
        ) {
          return (
            this.challengeGoalTitle +
            ' 2 ' +
            message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY
          );
        }
        // チャレンジ目標3
        if (
          this.chgGoal3Content != config.GOAL_EMPTY_STRING &&
          this.chgGoal3FirstScore == config.GOAL_INIT_VAL
        ) {
          return (
            this.challengeGoalTitle +
            ' 3 ' +
            message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY
          );
        }
        // チャレンジ目標2
        if (
          this.chgGoal4Content != config.GOAL_EMPTY_STRING &&
          this.chgGoal4FirstScore == config.GOAL_INIT_VAL
        ) {
          return (
            this.challengeGoalTitle +
            ' 4 ' +
            message.MSG_ACT_EMT_SELF_SCORE_NO_ENTRY
          );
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
      // チャレンジ情報更新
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
            // ここに保存処理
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
                this.chgGoal1FirstScore = this.chgGoal1SelfScore;
                this.chgGoal2FirstScore = this.chgGoal2SelfScore;
                this.chgGoal3FirstScore = this.chgGoal3SelfScore;
                this.chgGoal4FirstScore = this.chgGoal4SelfScore;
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

            //----- チャレンジ情報更新リクエストPOST
            axios
              .post(
                config.CONNECT_EVALUATIONS_URL +
                  '/Evaluations/manages/evaluation/chggoal/update/' +
                  evalKindStr,
                {
                  SESSION_ID: userInfo.SESSION_ID,
                  SESSION_USER_ID: userInfo.USER_ID,
                  EVAL_NO: evalNo,

                  GOAL_ID: this.goalId,
                  USER_ID: this.userId,
                  CHG_GOAL_1_SELF_SCORE: this.chgGoal1SelfScore,
                  CHG_GOAL_2_SELF_SCORE: this.chgGoal2SelfScore,
                  CHG_GOAL_3_SELF_SCORE: this.chgGoal3SelfScore,
                  CHG_GOAL_4_SELF_SCORE: this.chgGoal4SelfScore,

                  CHG_GOAL_1_FIRST_SCORE: this.chgGoal1FirstScore,
                  CHG_GOAL_2_FIRST_SCORE: this.chgGoal2FirstScore,
                  CHG_GOAL_3_FIRST_SCORE: this.chgGoal3FirstScore,
                  CHG_GOAL_4_FIRST_SCORE: this.chgGoal4FirstScore,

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
    updateEvalStatusInfo() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 評価状態
      var evalStatus = config.EVAL_STATUS_SELF_DURING;
      if (this.evalKind == config.EVAL_KIND_FIRST) {
        evalStatus = config.EVAL_STATUS_FIRST_DURING;
      }

      alert(evalStatus);

      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 評価状態更新リクエストPOST
      axios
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
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status != 200) {
            msgStr = '評価状態の更新が失敗しました。';
            this.$refs.dialog.open('info', msgStr);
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
          this.resolve(true);
          this.dialog = false;
        });
    },
    receiveChgGoalScore(groupId, actSelfScore, actFirstScore) {
      // ダイアログから受信したデータを設定
      if (groupId == 1) {
        // チャレンジ目標1
        this.chgGoal1SelfScore = actSelfScore;
        this.chgGoal1FirstScore = actFirstScore;
      } else if (groupId == 2) {
        // チャレンジ目標2
        this.chgGoal2SelfScore = actSelfScore;
        this.chgGoal2FirstScore = actFirstScore;
      } else if (groupId == 3) {
        // チャレンジ目標3
        this.chgGoal3SelfScore = actSelfScore;
        this.chgGoal3FirstScore = actFirstScore;
      } else if (groupId == 4) {
        // チャレンジ目標4
        this.chgGoal4SelfScore = actSelfScore;
        this.chgGoal4FirstScore = actFirstScore;
      }

      // 一覧に値設定
      this.settingChgGoalScore();
    },
    edit(item) {
      // 編集OKの場合のみ処理を行う
      if (!this.isEdit || item == null) {
        return;
      }

      var groupId = 0;
      var chgGoalContent = '';
      var chgGoalSelfScore = 0;
      var chgGoalFirstScore = 0;
      var chgGoalGoalVal = 0;
      var chgGoalSelfScoreTotal = 0;
      var chgGoalFirstScoreTotal = 0;

      groupId = item.ORDER;
      for (var i = 0; i < this.items.length; i++) {
        if (this.items[i].ORDER == groupId) {
          chgGoalContent = this.items[i].CHG_GOAL_CONTENT;
          chgGoalSelfScore = this.items[i].CHG_GOAL_SELF_SCORE;
          chgGoalFirstScore = this.items[i].CHG_GOAL_FIRST_SCORE;
          chgGoalGoalVal = this.items[i].CHG_GOAL_GOAL_VAL;
          chgGoalSelfScoreTotal = this.items[i].CHG_GOAL_SELF_SCORE_TOTAL;
          chgGoalFirstScoreTotal = this.items[i].CHG_GOAL_FIRST_SCORE_TOTAL;
        }
      }

      this.$refs.edit.open(
        this.goalId,
        this.userId,
        this.period_id,
        this.evalKind,
        groupId,
        chgGoalContent,
        chgGoalSelfScore,
        chgGoalFirstScore,
        chgGoalGoalVal,
        chgGoalSelfScoreTotal,
        chgGoalFirstScoreTotal,
        this.evalNoCurrentSelf,
        this.evalNoCurrentFirst,
        this.evalStatus,
        this.challengeGoalTitle
      );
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

          // 年度ID設定
          this.period_id = response.data[0].PERIOD_ID;
          // タイトル
          this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          this.challengeGoalTitleMsg =
            this.challengeGoalTitle + config.MESSAGE_EDIT;
          // 凡例
          var guide = response.data[0].CHALLENGE_GOAL_GUIDE;
          if (guide == config.GOAL_EMPTY_STRING) {
            this.challengeGoalGuide = '';
          } else {
            this.challengeGoalGuide = guide;
          }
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
          // チャレンジ目標1
          this.chgGoal1Content = response.data[0].CHG_GOAL_1_CONTENT;
          this.chgGoal1GoalVal = response.data[0].CHG_GOAL_1_GOAL_VAL;
          // チャレンジ目標2
          this.chgGoal2Content = response.data[0].CHG_GOAL_2_CONTENT;
          this.chgGoal2GoalVal = response.data[0].CHG_GOAL_2_GOAL_VAL;
          // チャレンジ目標3
          this.chgGoal3Content = response.data[0].CHG_GOAL_3_CONTENT;
          this.chgGoal3GoalVal = response.data[0].CHG_GOAL_3_GOAL_VAL;
          // チャレンジ目標4
          this.chgGoal4Content = response.data[0].CHG_GOAL_4_CONTENT;
          this.chgGoal4GoalVal = response.data[0].CHG_GOAL_4_GOAL_VAL;

          // ----- 自己評価点数設定
          for (var iSelf = 1; iSelf <= 4; iSelf++) {
            this.decideSelfScoreVal(
              response.data[0],
              iSelf,
              this.evalNoCurrentSelf
            );
          }

          // ----- 一次評価点数設定
          for (var iFirst = 1; iFirst <= 4; iFirst++) {
            this.decideFirstScoreVal(
              response.data[0],
              iFirst,
              this.evalNoCurrentFirst
            );
          }

          // ----- 自己評価点数合計設定
          for (var iSelfTotal = 1; iSelfTotal <= 4; iSelfTotal++) {
            this.decideSelfScoreValTotal(response.data[0], iSelfTotal);
          }

          // ----- 一次評価点数合計設定
          for (var iFirstTotal = 1; iFirstTotal <= 4; iFirstTotal++) {
            this.decideFirstScoreValTotal(response.data[0], iFirstTotal);
          }

          // チャレンジ目標一覧表へのデータ設定
          this.settingChgGoalScore();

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
    settingChgGoalScore() {
      this.items = [];

      // 合計点数初期化
      this.currentSelfScore = 0;
      this.currentFirstScore = 0;

      // 目標データ取得
      if (this.chgGoal1Content != config.GOAL_EMPTY_STRING) {
        // チャレンジ目標1
        var chgGoal1 = {
          ORDER: 1,
          CHG_GOAL_CONTENT: this.chgGoal1Content,
          CHG_GOAL_SELF_SCORE: this.chgGoal1SelfScore,
          CHG_GOAL_FIRST_SCORE: this.chgGoal1FirstScore,
          CHG_GOAL_SELF_SCORE_SHOW: convertInitScoreVal(this.chgGoal1SelfScore),
          CHG_GOAL_FIRST_SCORE_SHOW: convertInitScoreVal(
            this.chgGoal1FirstScore
          ),
          CHG_GOAL_GOAL_VAL: this.chgGoal1GoalVal,
          CHG_GOAL_SELF_SCORE_TOTAL: this.chgGoal1SelfScoreTotal,
          CHG_GOAL_FIRST_SCORE_TOTAL: this.chgGoal1FirstScoreTotal,
        };
        this.currentSelfScore =
          this.currentSelfScore + convertInitScoreVal(this.chgGoal1SelfScore);
        this.currentFirstScore =
          this.currentFirstScore + convertInitScoreVal(this.chgGoal1FirstScore);
        this.items.push(chgGoal1);
      }
      if (this.chgGoal2Content != config.GOAL_EMPTY_STRING) {
        // チャレンジ目標2
        var chgGoal2 = {
          ORDER: 2,
          CHG_GOAL_CONTENT: this.chgGoal2Content,
          CHG_GOAL_SELF_SCORE: this.chgGoal2SelfScore,
          CHG_GOAL_FIRST_SCORE: this.chgGoal2FirstScore,
          CHG_GOAL_SELF_SCORE_SHOW: convertInitScoreVal(this.chgGoal2SelfScore),
          CHG_GOAL_FIRST_SCORE_SHOW: convertInitScoreVal(
            this.chgGoal2FirstScore
          ),
          CHG_GOAL_GOAL_VAL: this.chgGoal2GoalVal,
          CHG_GOAL_SELF_SCORE_TOTAL: this.chgGoal2SelfScoreTotal,
          CHG_GOAL_FIRST_SCORE_TOTAL: this.chgGoal2FirstScoreTotal,
        };
        this.currentSelfScore =
          this.currentSelfScore + convertInitScoreVal(this.chgGoal2SelfScore);
        this.currentFirstScore =
          this.currentFirstScore + convertInitScoreVal(this.chgGoal2FirstScore);
        this.items.push(chgGoal2);
      }
      if (this.chgGoal3Content != config.GOAL_EMPTY_STRING) {
        // チャレンジ目標3
        var chgGoal3 = {
          ORDER: 3,
          CHG_GOAL_CONTENT: this.chgGoal3Content,
          CHG_GOAL_SELF_SCORE: this.chgGoal3SelfScore,
          CHG_GOAL_FIRST_SCORE: this.chgGoal3FirstScore,
          CHG_GOAL_SELF_SCORE_SHOW: convertInitScoreVal(this.chgGoal3SelfScore),
          CHG_GOAL_FIRST_SCORE_SHOW: convertInitScoreVal(
            this.chgGoal3FirstScore
          ),
          CHG_GOAL_GOAL_VAL: this.chgGoal3GoalVal,
          CHG_GOAL_SELF_SCORE_TOTAL: this.chgGoal3SelfScoreTotal,
          CHG_GOAL_FIRST_SCORE_TOTAL: this.chgGoal3FirstScoreTotal,
        };
        this.currentSelfScore =
          this.currentSelfScore + convertInitScoreVal(this.chgGoal3SelfScore);
        this.currentFirstScore =
          this.currentFirstScore + convertInitScoreVal(this.chgGoal3FirstScore);
        this.items.push(chgGoal3);
      }
      if (this.chgGoal4Content != config.GOAL_EMPTY_STRING) {
        // チャレンジ目標4
        var chgGoal4 = {
          ORDER: 4,
          CHG_GOAL_CONTENT: this.chgGoal4Content,
          CHG_GOAL_SELF_SCORE: this.chgGoal4SelfScore,
          CHG_GOAL_FIRST_SCORE: this.chgGoal4FirstScore,
          CHG_GOAL_SELF_SCORE_SHOW: convertInitScoreVal(this.chgGoal4SelfScore),
          CHG_GOAL_FIRST_SCORE_SHOW: convertInitScoreVal(
            this.chgGoal4FirstScore
          ),
          CHG_GOAL_GOAL_VAL: this.chgGoal4GoalVal,
          CHG_GOAL_SELF_SCORE_TOTAL: this.chgGoal4SelfScoreTotal,
          CHG_GOAL_FIRST_SCORE_TOTAL: this.chgGoal4FirstScoreTotal,
        };
        this.currentSelfScore =
          this.currentSelfScore + convertInitScoreVal(this.chgGoal4SelfScore);
        this.currentFirstScore =
          this.currentFirstScore + convertInitScoreVal(this.chgGoal4FirstScore);
        this.items.push(chgGoal4);
      }
    },
    decideSelfScoreVal(item, groupId, evalNo) {
      var retSelfScore = 0;
      if (groupId == 1) {
        // チャレンジ目標1
        if (evalNo == 1) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_1;
        } else if (evalNo == 2) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_2;
        } else if (evalNo == 3) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_3;
        } else if (evalNo == 4) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_4;
        } else if (evalNo == 5) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_5;
        } else if (evalNo == 6) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_6;
        } else if (evalNo == 7) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_7;
        } else if (evalNo == 8) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_8;
        } else if (evalNo == 9) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_9;
        } else if (evalNo == 10) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_10;
        } else if (evalNo == 11) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_11;
        } else if (evalNo == 12) {
          retSelfScore = item.CHG_GOAL_1_SELF_SCORE_12;
        }
        // 変数に値設定
        this.chgGoal1SelfScore = retSelfScore;
      } else if (groupId == 2) {
        // チャレンジ目標2
        if (evalNo == 1) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_1;
        } else if (evalNo == 2) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_2;
        } else if (evalNo == 3) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_3;
        } else if (evalNo == 4) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_4;
        } else if (evalNo == 5) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_5;
        } else if (evalNo == 6) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_6;
        } else if (evalNo == 7) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_7;
        } else if (evalNo == 8) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_8;
        } else if (evalNo == 9) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_9;
        } else if (evalNo == 10) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_10;
        } else if (evalNo == 11) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_11;
        } else if (evalNo == 12) {
          retSelfScore = item.CHG_GOAL_2_SELF_SCORE_12;
        }
        // 変数に値設定
        this.chgGoal2SelfScore = retSelfScore;
      } else if (groupId == 3) {
        // チャレンジ目標3
        if (evalNo == 1) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_1;
        } else if (evalNo == 2) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_2;
        } else if (evalNo == 3) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_3;
        } else if (evalNo == 4) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_4;
        } else if (evalNo == 5) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_5;
        } else if (evalNo == 6) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_6;
        } else if (evalNo == 7) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_7;
        } else if (evalNo == 8) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_8;
        } else if (evalNo == 9) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_9;
        } else if (evalNo == 10) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_10;
        } else if (evalNo == 11) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_11;
        } else if (evalNo == 12) {
          retSelfScore = item.CHG_GOAL_3_SELF_SCORE_12;
        }
        // 変数に値設定
        this.chgGoal3SelfScore = retSelfScore;
      } else if (groupId == 4) {
        // チャレンジ目標4
        if (evalNo == 1) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_1;
        } else if (evalNo == 2) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_2;
        } else if (evalNo == 3) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_3;
        } else if (evalNo == 4) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_4;
        } else if (evalNo == 5) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_5;
        } else if (evalNo == 6) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_6;
        } else if (evalNo == 7) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_7;
        } else if (evalNo == 8) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_8;
        } else if (evalNo == 9) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_9;
        } else if (evalNo == 10) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_10;
        } else if (evalNo == 11) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_11;
        } else if (evalNo == 12) {
          retSelfScore = item.CHG_GOAL_4_SELF_SCORE_12;
        }
        // 変数に値設定
        this.chgGoal4SelfScore = retSelfScore;
      }
      return retSelfScore;
    },
    decideFirstScoreVal(item, groupId, evalNo) {
      var retFirstScore = 0;
      if (groupId == 1) {
        // チャレンジ目標1
        if (evalNo == 1) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_1;
        } else if (evalNo == 2) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_2;
        } else if (evalNo == 3) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_3;
        } else if (evalNo == 4) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_4;
        } else if (evalNo == 5) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_5;
        } else if (evalNo == 6) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_6;
        } else if (evalNo == 7) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_7;
        } else if (evalNo == 8) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_8;
        } else if (evalNo == 9) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_9;
        } else if (evalNo == 10) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_10;
        } else if (evalNo == 11) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_11;
        } else if (evalNo == 12) {
          retFirstScore = item.CHG_GOAL_1_FIRST_SCORE_12;
        }
        // 変数に値設定
        this.chgGoal1FirstScore = retFirstScore;
      } else if (groupId == 2) {
        // チャレンジ目標2
        if (evalNo == 1) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_1;
        } else if (evalNo == 2) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_2;
        } else if (evalNo == 3) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_3;
        } else if (evalNo == 4) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_4;
        } else if (evalNo == 5) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_5;
        } else if (evalNo == 6) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_6;
        } else if (evalNo == 7) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_7;
        } else if (evalNo == 8) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_8;
        } else if (evalNo == 9) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_9;
        } else if (evalNo == 10) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_10;
        } else if (evalNo == 11) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_11;
        } else if (evalNo == 12) {
          retFirstScore = item.CHG_GOAL_2_FIRST_SCORE_12;
        }
        // 変数に値設定
        this.chgGoal2FirstScore = retFirstScore;
      } else if (groupId == 3) {
        // チャレンジ目標3
        if (evalNo == 1) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_1;
        } else if (evalNo == 2) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_2;
        } else if (evalNo == 3) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_3;
        } else if (evalNo == 4) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_4;
        } else if (evalNo == 5) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_5;
        } else if (evalNo == 6) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_6;
        } else if (evalNo == 7) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_7;
        } else if (evalNo == 8) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_8;
        } else if (evalNo == 9) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_9;
        } else if (evalNo == 10) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_10;
        } else if (evalNo == 11) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_11;
        } else if (evalNo == 12) {
          retFirstScore = item.CHG_GOAL_3_FIRST_SCORE_12;
        }
        // 変数に値設定
        this.chgGoal3FirstScore = retFirstScore;
      } else if (groupId == 4) {
        // チャレンジ目標4
        if (evalNo == 1) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_1;
        } else if (evalNo == 2) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_2;
        } else if (evalNo == 3) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_3;
        } else if (evalNo == 4) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_4;
        } else if (evalNo == 5) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_5;
        } else if (evalNo == 6) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_6;
        } else if (evalNo == 7) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_7;
        } else if (evalNo == 8) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_8;
        } else if (evalNo == 9) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_9;
        } else if (evalNo == 10) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_10;
        } else if (evalNo == 11) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_11;
        } else if (evalNo == 12) {
          retFirstScore = item.CHG_GOAL_4_FIRST_SCORE_12;
        }
        // 変数に値設定
        this.chgGoal4FirstScore = retFirstScore;
      }
      return retFirstScore;
    },
    decideSelfScoreValTotal(item, groupId) {
      var retSelfScore = 0;
      if (groupId == 1) {
        // チャレンジ目標1
        retSelfScore =
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_12);
        // 変数に設定
        this.chgGoal1SelfScoreTotal = retSelfScore;
      } else if (groupId == 2) {
        // チャレンジ目標2
        retSelfScore =
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_12);
        // 変数に設定
        this.chgGoal2SelfScoreTotal = retSelfScore;
      } else if (groupId == 3) {
        // チャレンジ目標3
        retSelfScore =
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_12);
        // 変数に設定
        this.chgGoal3SelfScoreTotal = retSelfScore;
      } else if (groupId == 4) {
        // チャレンジ目標4
        retSelfScore =
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_12);
        // 変数に設定
        this.chgGoal4SelfScoreTotal = retSelfScore;
      }
      return retSelfScore;
    },
    decideFirstScoreValTotal(item, groupId) {
      var retFirstScore = 0;
      if (groupId == 1) {
        // チャレンジ目標1
        retFirstScore =
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_12);
        // 変数に設定
        this.chgGoal1FirstScoreTotal = retFirstScore;
      } else if (groupId == 2) {
        // チャレンジ目標2
        retFirstScore =
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_12);
        // 変数に設定
        this.chgGoal2FirstScoreTotal = retFirstScore;
      } else if (groupId == 3) {
        // チャレンジ目標3
        retFirstScore =
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_12);
        // 変数に設定
        this.chgGoal3FirstScoreTotal = retFirstScore;
      } else if (groupId == 4) {
        // チャレンジ目標4
        retFirstScore =
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_12);
        // 変数に設定
        this.chgGoal4FirstScoreTotal = retFirstScore;
      }
      return retFirstScore;
    },
  },
};
</script>
