<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ totalTargetTitle }}</template>
    </PageHeader>

    <v-row>
      <v-col>
        <h3 class="mb-2 text-secondary">・{{ totalGoalTitle1 }}</h3>
        <v-textarea
          v-model="totalGoal1Content"
          clearable
          clear-icon="cancel"
          hint="必達目標、チャレンジすること、決意など総合目標を書いてください"
          :disabled="!isEdit"
        ></v-textarea>
      </v-col>
    </v-row>
    <v-row>
      <v-col>
        <h3 class="mb-2 text-secondary">・{{ totalGoalTitle2 }}</h3>
        <v-textarea
          v-model="totalGoal2Content"
          clearable
          clear-icon="cancel"
          hint="必達目標、チャレンジすること、決意など総合目標を書いてください"
          :disabled="!isEdit"
        ></v-textarea>
      </v-col>
    </v-row>
    <v-row>
      <v-col>
        <h3 class="mb-2 text-secondary">・{{ totalGoalTitle3 }}</h3>
        <v-textarea
          v-model="totalGoal3Content"
          clearable
          clear-icon="cancel"
          hint="必達目標、チャレンジすること、決意など総合目標を書いてください"
          :disabled="!isEdit"
        ></v-textarea>
      </v-col>
    </v-row>
    <v-row class="text-center px-3">
      <v-col v-if="isEdit" cols="6" md="4" lg="2">
        <Button @click="change_confirm()" color="primary">保存して次へ</Button>
      </v-col>
    </v-row>
    <Loader :loading="loading" />
    <ConfirmDialog
      ref="confirm"
      :title="totalTargetTitleMsg"
      :message="confirmMessage"
      buttonMessage="OK"
      @confirm="saveEvaluationInfo"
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
import {
  getSessionStorageItem,
  getStrByteLength,
  isEmoji,
  makeReplaceTitleStr,
} from '../../../common.js';
import axios from 'axios';
import config from '../../../const.js';
import message from '../../../message.js';
import moment from 'moment';
export default {
  components: { ConfirmDialog, DialogMessageAsync },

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
      confirmMessage: null,
      userInfo: {},
      isEdit: false,
      hasAction: false,

      // タブ切替イベントで使用
      hasTabSwichEvent: false,
      isDataRead: false, // データ表示済みフラグ

      period_id: '',

      totalTargetTitle: '',
      totalTargetTitleMsg: '',

      totalGoalTitle1: '人生、夢、目標',
      totalGoalTitle2: '自己啓発目標',
      totalGoalTitle3: '３か月のありたい姿',

      totalGoal1Content: '人生、夢、目標のコメント',
      totalGoal2Content: '自己啓発目標のコメント',
      totalGoal3Content: '３か月のありたい姿のコメント',
      evalStatus: '',

      // 不正な状態か否か
      hasWrong: false,
    };
  },

  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    // データ表示済みフラグを初期化
    this.isDataRead = false;
    this.hasWrong = false;

    // 活性制御
    if (this.evalKind == config.EVAL_KIND_SELF) {
      // 自己評価の場合、編集可
      this.isEdit = true;
    } else {
      // 一次評価の場合、編集不可
      this.isEdit = false;
    }

    // 評価情報取得
    this.get_evaluation();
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
        this.confirmMessage = this.totalTargetTitleMsg + 'を変更しますか？';
        this.$swal({
          icon: 'warning',
          title: config.SYSTEM_NAME,
          text: this.confirmMessage,
          buttons: true,
        }).then((isOkButton) => {
          if (isOkButton) {
            // 入力チェック
            var retMessage = this.checkEntryValue();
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
    checkEntryValue() {
      var retMessage = '';
      var infoStr = '';
      var infoStrReplace = '';

      // 入力チェック
      if (
        !this.totalGoal1Content ||
        !this.totalGoal2Content ||
        !this.totalGoal3Content
      ) {
        infoStr =
          this.totalTargetTitle +
          'のいずれかが入力されていません。\n' +
          ' 全ての目標について入力をお願いします。';
        return infoStr;
      }

      var totalGoalTitleMaxLength = config.TOTAL_GOAL_ENTRY_MAX_LENGTH * 3;

      // 総合目標１文字数チェック
      if (getStrByteLength(this.totalGoal1Content) > totalGoalTitleMaxLength) {
        infoStr = message.MSG_INFO_TOTAL_GOAL_ENTRY_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          this.totalTargetTitle + 'タイトル1'
        );
        return infoStrReplace;
      }

      // 総合目標２文字数チェック
      if (getStrByteLength(this.totalGoal2Content) > totalGoalTitleMaxLength) {
        infoStr = message.MSG_INFO_TOTAL_GOAL_ENTRY_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          this.totalTargetTitle + 'タイトル2'
        );
        return infoStrReplace;
      }

      // 総合目標３文字数チェック
      if (getStrByteLength(this.totalGoal3Content) > totalGoalTitleMaxLength) {
        infoStr = message.MSG_INFO_TOTAL_GOAL_ENTRY_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          this.totalTargetTitle + 'タイトル3'
        );
        return infoStrReplace;
      }

      // 総合目標１絵文字チェック
      if (isEmoji(this.totalGoal1Content)) {
        let infoStr =
          this.totalTargetTitle +
          '1の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }

      // 総合目標2絵文字チェック
      if (isEmoji(this.totalGoal2Content)) {
        let infoStr =
          this.totalTargetTitle +
          '2の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }

      // 総合目標3絵文字チェック
      if (isEmoji(this.totalGoal3Content)) {
        let infoStr =
          this.totalTargetTitle +
          '3の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }
      // 正常の場合、空文字を返却
      return retMessage;
    },
    change_confirm() {
      this.hasTabSwichEvent = false;
      // 入力チェック
      var retMessage = this.checkEntryValue();
      if (!retMessage) {
        // 正常の場合、確認ダイアログ表示
        this.confirmMessage = this.totalTargetTitleMsg + 'を変更しますか？';
        this.$refs.confirm.open();
      } else {
        // エラーの場合、エラーメッセージ表示
        this.$refs.dialog.open('info', retMessage);
      }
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
      // 総合目標、他情報更新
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
            var evalStatus = this.evalStatus;
            if (this.entryKind == config.ENTRY_KIND_ENTRY) {
              // 新規登録の場合、評価状態を更新
              evalStatus = config.EVAL_STATUS_SELF_DURING;
              if (this.evalKind == config.EVAL_KIND_FIRST) {
                evalStatus = config.EVAL_STATUS_FIRST_DURING;
              }
            }
            // 共通
            this.updateAt = moment().format('YYYYMMDDHHmmss');

            //----- 総合目標更新リクエストPOST
            axios
              .post(
                config.CONNECT_EVALUATIONS_URL +
                  '/Evaluations/self/evaluation/totalgoal/update',
                {
                  SESSION_ID: userInfo.SESSION_ID,
                  SESSION_USER_ID: userInfo.USER_ID,

                  GOAL_ID: this.goalId,
                  USER_ID: this.userId,
                  PERIOD_ID: this.period_id,

                  TOTAL_GOAL_1_CONTENT: this.totalGoal1Content,
                  TOTAL_GOAL_2_CONTENT: this.totalGoal2Content,
                  TOTAL_GOAL_3_CONTENT: this.totalGoal3Content,
                  EVAL_STATUS: evalStatus,
                  UPDATED_AT: this.updateAt,
                }
              )
              .then((response) => {
                // ローディング画像終了
                this.loading = false;

                if (response.data[0] == null) {
                  let infoStr = message.MSG_INFO_EVALUATION_NO_DATA;
                  if (!this.hasTabSwichEvent) {
                    // [保存して次へ]ボタン押下時
                    this.$refs.dialog.open('info', infoStr);
                  } else {
                    // タブ切替遷移時
                    //alert(msgStr);
                    this.$swal({
                      icon: 'info',
                      title: config.SYSTEM_NAME,
                      text: infoStr,
                    });
                  }
                  return;
                }

                let msgStr = '';
                if (response.status == 200) {
                  msgStr = this.totalTargetTitle + 'の保存が成功しました。';
                  if (!this.hasTabSwichEvent) {
                    // [保存して次へ]ボタン押下時
                    this.$refs.asyncdialog.open('info', msgStr);
                  } else {
                    // タブ切替遷移時
                    //alert(msgStr);
                    this.$swal({
                      icon: 'success',
                      title: config.SYSTEM_NAME,
                      text: msgStr,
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
                    // [保存して次へ]ボタン押下時
                    this.$refs.dialog.open('error', errStr);
                  } else {
                    // タブ切替遷移時
                    //alert(errStr);
                    this.$swal({
                      icon: 'error',
                      title: config.SYSTEM_NAME,
                      text: errStr,
                    });
                  }
                } else {
                  errStr = message.MSG_ERROR_SYTEM_ERROR + error;
                  if (!this.hasTabSwichEvent) {
                    // [保存して次へ]ボタン押下時
                    this.$refs.dialog.open('error', errStr);
                  } else {
                    // タブ切替遷移時
                    //alert(errStr);
                    this.$swal({
                      icon: 'error',
                      title: config.SYSTEM_NAME,
                      text: errStr,
                    });
                  }
                }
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

    get_evaluation() {
      this.loading = true;

      if (this.userInfo == null) {
        this.$refs.dialog.open(
          'info',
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

          // 年度ID設定
          this.period_id = response.data[0].PERIOD_ID;

          this.totalTargetTitle = response.data[0].TOTAL_TARGET_TITLE;
          this.totalTargetTitleMsg =
            this.totalTargetTitle + config.MESSAGE_EDIT;

          // 状態
          this.evalStatus = response.data[0].EVAL_STATUS;

          // 総合目標設定
          this.totalGoalTitle1 = makeReplaceTitleStr(
            response.data[0].TOTAL_GOAL_TITLE_1,
            response.data[0].PERIOD_START_DATE,
            response.data[0].PERIOD_END_DATE
          );
          this.totalGoalTitle2 = makeReplaceTitleStr(
            response.data[0].TOTAL_GOAL_TITLE_2,
            response.data[0].PERIOD_START_DATE,
            response.data[0].PERIOD_END_DATE
          );
          this.totalGoalTitle3 = makeReplaceTitleStr(
            response.data[0].TOTAL_GOAL_TITLE_3,
            response.data[0].PERIOD_START_DATE,
            response.data[0].PERIOD_END_DATE
          );
          this.totalGoal1Content = response.data[0].TOTAL_GOAL_1_CONTENT;
          if (this.totalGoal1Content == config.GOAL_EMPTY_STRING) {
            this.totalGoal1Content = '';
          }
          this.totalGoal2Content = response.data[0].TOTAL_GOAL_2_CONTENT;
          if (this.totalGoal2Content == config.GOAL_EMPTY_STRING) {
            this.totalGoal2Content = '';
          }
          this.totalGoal3Content = response.data[0].TOTAL_GOAL_3_CONTENT;
          if (this.totalGoal3Content == config.GOAL_EMPTY_STRING) {
            this.totalGoal3Content = '';
          }
          // データ表示済み
          this.isDataRead = true;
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
  },
};
</script>
