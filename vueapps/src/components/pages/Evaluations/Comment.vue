<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ commentTitle }}</template>
    </PageHeader>

    <v-row>
      <v-col>
        <h3 class="mb-2 text-secondary">【自己】{{ taskSelfTitle1 }}</h3>
        <v-textarea
          v-model="taskSelfContent1"
          clearable
          clear-icon="cancel"
          hint="振り返りと次月への取り組み課題を書いてください"
          :disabled="!isSelfEdit"
        ></v-textarea>
      </v-col>
      <v-col>
        <h3 class="mb-2 text-secondary">【管理者】{{ taskManageTitle1 }}</h3>
        <v-textarea
          v-model="taskManageContent1"
          clearable
          clear-icon="cancel"
          hint="振り返りと次月への取り組み課題を書いてください"
          :disabled="!isFirstEdit"
        ></v-textarea>
      </v-col>
    </v-row>
    <v-row>
      <v-col>
        <h3 class="mb-2 text-secondary">【自己】{{ taskSelfTitle2 }}</h3>
        <v-textarea
          v-model="taskSelfContent2"
          clearable
          clear-icon="cancel"
          hint="振り返りと次月への取り組み課題を書いてください"
          :disabled="!isSelfEdit"
        ></v-textarea>
      </v-col>
      <v-col>
        <h3 class="mb-2 text-secondary">【管理者】{{ taskManageTitle2 }}</h3>
        <v-textarea
          v-model="taskManageContent2"
          clearable
          clear-icon="cancel"
          hint="振り返りと次月への取り組み課題を書いてください"
          :disabled="!isFirstEdit"
        ></v-textarea>
      </v-col>
    </v-row>
    <v-row>
      <v-col>
        <h3 class="mb-2 text-secondary">【自己】{{ taskSelfTitle3 }}</h3>
        <v-textarea
          v-model="taskSelfContent3"
          clearable
          clear-icon="cancel"
          hint="振り返りと次月への取り組み課題を書いてください"
          :disabled="!isSelfEdit"
        ></v-textarea>
      </v-col>
      <v-col>
        <h3 class="mb-2 text-secondary">【管理者】{{ taskManageTitle3 }}</h3>
        <v-textarea
          v-model="taskManageContent3"
          clearable
          clear-icon="cancel"
          hint="振り返りと次月への取り組み課題を書いてください"
          :disabled="!isFirstEdit"
        ></v-textarea>
      </v-col>
    </v-row>
    <Loader :loading="loading" />
    <v-row class="text-center px-3">
      <v-col v-if="isEdit" cols="6" md="4" lg="2">
        <Button @click="change_confirm()" color="primary">保存して次へ</Button>
      </v-col>
    </v-row>

    <ConfirmDialog
      ref="confirm"
      :title="commentTitleMsg"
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
      isEdit: true,
      isSelfEdit: true,
      isFirstEdit: true,
      hasAction: false,

      commentTitle: '',
      commentTitleMsg: '',

      evalNoCurrentSelf: 0,
      evalNoCurrentFirst: 0,

      periodId: '',

      taskSelfTitle1: '',
      taskSelfTitle2: '',
      taskSelfTitle3: '',

      taskManageTitle1: '',
      taskManageTitle2: '',
      taskManageTitle3: '',

      taskSelfContent1: '',
      taskSelfContent2: '',
      taskSelfContent3: '',

      taskManageContent1: '',
      taskManageContent2: '',
      taskManageContent3: '',

      // 不正な状態か否か
      hasWrong: false,

      // タブ切替イベントで使用
      hasTabSwichEvent: false,
      isDataRead: false, // データ表示済みフラグ
    };
  },

  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    // 初期設定
    this.isEdit = false;
    this.evalNoCurrentSelf = Number(this.completeNo);
    this.evalNoCurrentFirst = Number(this.completeNo);
    this.hasWrong = false;

    // データ表示済みフラグを初期化
    this.isDataRead = false;

    this.isSelfEdit = false;
    this.isFirstEdit = false;
    if (this.evalKind == config.EVAL_KIND_SELF) {
      // 【自己】入力編集許可
      this.isSelfEdit = true;
    } else {
      // 【管理】入力編集許可
      this.isFirstEdit = true;
    }

    // 評価情報取得
    this.get_evaluation();
  },

  methods: {
    next() {
      this.$emit('change');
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
        this.confirmMessage = this.currentTabName + '情報を変更しますか？';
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
    change_confirm() {
      this.hasTabSwichEvent = false;
      // 入力チェック
      var retMessage = this.checkEntryValue();
      if (!retMessage) {
        // 正常の場合、確認ダイアログ表示
        this.confirmMessage = this.commentTitle + '情報を変更しますか？';
        this.$refs.confirm.open();
      } else {
        // エラーの場合、エラーメッセージ表示
        this.$refs.dialog.open('info', retMessage);
      }
    },
    checkEntryValue() {
      var infoStr = '';
      var infoStrReplace = '';
      var totalTaskMaxLength = config.TASK_ENTRY_MAX_LENGTH * 3;

      // 入力チェック
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価の場合
        if (
          !this.taskSelfContent1 ||
          !this.taskSelfContent2 ||
          !this.taskSelfContent3
        ) {
          infoStr =
            '【自己】' +
            this.commentTitle +
            'のいずれかが入力されていません。\n' +
            ' 全ての振り返りについて入力をお願いします。';
          return infoStr;
        }
      } else if (this.evalKind == config.EVAL_KIND_FIRST) {
        // 一次評価の場合
        if (
          !this.taskManageContent1 ||
          !this.taskManageContent2 ||
          !this.taskManageContent3
        ) {
          infoStr =
            '【管理】' +
            this.commentTitle +
            'のいずれかが入力されていません。\n' +
            ' 全ての振り返りについて入力をお願いします。';
          return infoStr;
        }
      }

      // 【自己】課題1文字数チェック
      if (getStrByteLength(this.taskSelfContent1) > totalTaskMaxLength) {
        infoStr = message.MSG_INFO_TASK_CONTENT_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          '【自己】' + this.commentTitle + '1'
        );
        return infoStrReplace;
      }
      // 【自己】課題2文字数チェック
      if (getStrByteLength(this.taskSelfContent2) > totalTaskMaxLength) {
        infoStr = message.MSG_INFO_TASK_CONTENT_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          '【自己】' + this.commentTitle + '2'
        );
        return infoStrReplace;
      }
      // 【自己】課題3文字数チェック
      if (getStrByteLength(this.taskSelfContent3) > totalTaskMaxLength) {
        infoStr = message.MSG_INFO_TASK_CONTENT_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          '【自己】' + this.commentTitle + '3'
        );
        return infoStrReplace;
      }

      // 【管理】課題1文字数チェック
      if (getStrByteLength(this.taskManageContent1) > totalTaskMaxLength) {
        infoStr = message.MSG_INFO_TASK_CONTENT_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          '【管理】' + this.commentTitle + '1'
        );
        return infoStrReplace;
      }
      // 【管理】課題2文字数チェック
      if (getStrByteLength(this.taskManageContent2) > totalTaskMaxLength) {
        infoStr = message.MSG_INFO_TASK_CONTENT_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          '【管理】' + this.commentTitle + '2'
        );
        return infoStrReplace;
      }
      // 【管理】課題3文字数チェック
      if (getStrByteLength(this.taskManageContent3) > totalTaskMaxLength) {
        infoStr = message.MSG_INFO_TASK_CONTENT_LENGTH_NG;
        infoStrReplace = infoStr.replace(
          /a/g,
          '【管理】' + this.commentTitle + '3'
        );
        return infoStrReplace;
      }

      // 【自己】課題1絵文字チェック
      if (isEmoji(this.taskSelfContent1)) {
        let infoStr =
          '【自己】' +
          this.commentTitle +
          '1の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }
      // 【自己】課題2絵文字チェック
      if (isEmoji(this.taskSelfContent2)) {
        let infoStr =
          '【自己】' +
          this.commentTitle +
          '2の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }
      // 【自己】課題3絵文字チェック
      if (isEmoji(this.taskSelfContent3)) {
        let infoStr =
          '【自己】' +
          this.commentTitle +
          '3の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }

      // 【管理】課題1絵文字チェック
      if (isEmoji(this.taskManageContent1)) {
        let infoStr =
          '【管理】' +
          this.commentTitle +
          '1の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }
      // 【管理】課題2絵文字チェック
      if (isEmoji(this.taskManageContent2)) {
        let infoStr =
          '【管理】' +
          this.commentTitle +
          '2の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }
      // 【管理】課題3絵文字チェック
      if (isEmoji(this.taskManageContent3)) {
        let infoStr =
          '【管理】' +
          this.commentTitle +
          '3の' +
          message.MSG_INFO_PURASUNOKI_EMOJI_STRING;
        return infoStr;
      }
      // 正常の場合、空文字を返却
      return infoStr;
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
              if (this.entryKind == config.ENTRY_KIND_ENTRY) {
                // 自己評価で、且つ、新規登録の場合、一次評価を[入力なし]で初期化
                this.taskManageContent1 = config.GOAL_EMPTY_STRING;
                this.taskManageContent2 = config.GOAL_EMPTY_STRING;
                this.taskManageContent3 = config.GOAL_EMPTY_STRING;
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

            // 共通
            this.updateAt = moment().format('YYYYMMDDHHmmss');

            //----- 総合目標更新リクエストPOST
            axios
              .post(
                config.CONNECT_EVALUATIONS_URL +
                  '/Evaluations/self/evaluation/taskcontent/update',
                {
                  SESSION_ID: userInfo.SESSION_ID,
                  SESSION_USER_ID: userInfo.USER_ID,
                  EVAL_NO: evalNo,

                  GOAL_ID: this.goalId,
                  USER_ID: this.userId,
                  PERIOD_ID: this.periodId,
                  TASK_SELF_CONTENT_1: this.taskSelfContent1,
                  TASK_SELF_CONTENT_2: this.taskSelfContent2,
                  TASK_SELF_CONTENT_3: this.taskSelfContent3,
                  TASK_MANAGE_CONTENT_1: this.taskManageContent1,
                  TASK_MANAGE_CONTENT_2: this.taskManageContent2,
                  TASK_MANAGE_CONTENT_3: this.taskManageContent3,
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
                  msgStr = this.commentTitle + 'の保存が成功しました。';
                  if (!this.hasTabSwichEvent) {
                    // [保存して次へ]ボタン押下時
                    this.$refs.asyncdialog.open('info', msgStr);
                  } else {
                    // タブ切替遷移時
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

          // 年度ID設定
          this.periodId = response.data[0].PERIOD_ID;

          // 活性制御
          if (
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SELF_WAIT ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SELF_DURING ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_FIRST_WAIT ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_FIRST_DURING
          ) {
            // 1:自己評価待ち、2:自己評価中、3:一次評価待ち、4:一次評価中の場合のみ編集許可
            this.isEdit = true;
          }

          // タイトル設定
          this.commentTitle = response.data[0].COMMENT_TITLE;
          this.commentTitleMsg = this.commentTitle + config.MESSAGE_EDIT;

          // 状態
          this.evalStatus = response.data[0].EVAL_STATUS;

          // 振り返り等タイトル設定
          this.taskSelfTitle1 = response.data[0].TASK_SELF_TITLE_1;
          this.taskSelfTitle2 = response.data[0].TASK_SELF_TITLE_2;
          this.taskSelfTitle3 = response.data[0].TASK_SELF_TITLE_3;

          this.taskManageTitle1 = response.data[0].TASK_MANAGE_TITLE_1;
          this.taskManageTitle2 = response.data[0].TASK_MANAGE_TITLE_2;
          this.taskManageTitle3 = response.data[0].TASK_MANAGE_TITLE_3;
          // 振り返り等内容設定
          this.decideTaskSelfContent(response.data[0], this.evalNoCurrentSelf);
          this.decideTaskManageContent(
            response.data[0],
            this.evalNoCurrentFirst
          );

          // 初期値は「入力なし」のため、置き換え処理
          if (this.taskSelfContent1 == config.GOAL_EMPTY_STRING) {
            this.taskSelfContent1 = '';
          }
          if (this.taskSelfContent2 == config.GOAL_EMPTY_STRING) {
            this.taskSelfContent2 = '';
          }
          if (this.taskSelfContent3 == config.GOAL_EMPTY_STRING) {
            this.taskSelfContent3 = '';
          }
          if (this.taskManageContent1 == config.GOAL_EMPTY_STRING) {
            this.taskManageContent1 = '';
          }
          if (this.taskManageContent2 == config.GOAL_EMPTY_STRING) {
            this.taskManageContent2 = '';
          }
          if (this.taskManageContent3 == config.GOAL_EMPTY_STRING) {
            this.taskManageContent3 = '';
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
    decideTaskSelfContent(item, evalNo) {
      if (evalNo == 1) {
        // 1回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_1;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_1;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_1;
      } else if (evalNo == 2) {
        // 2回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_2;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_2;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_2;
      } else if (evalNo == 3) {
        // 3回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_3;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_3;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_3;
      } else if (evalNo == 4) {
        // 4回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_4;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_4;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_4;
      } else if (evalNo == 5) {
        // 5回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_5;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_5;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_5;
      } else if (evalNo == 6) {
        // 6回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_6;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_6;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_6;
      } else if (evalNo == 7) {
        // 7回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_7;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_7;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_7;
      } else if (evalNo == 8) {
        // 8回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_8;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_8;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_8;
      } else if (evalNo == 9) {
        // 9回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_9;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_9;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_9;
      } else if (evalNo == 10) {
        // 10回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_10;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_10;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_10;
      } else if (evalNo == 11) {
        // 11回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_11;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_11;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_11;
      } else if (evalNo == 12) {
        // 12回目
        this.taskSelfContent1 = item.TASK_SELF_1_CONTENT_12;
        this.taskSelfContent2 = item.TASK_SELF_2_CONTENT_12;
        this.taskSelfContent3 = item.TASK_SELF_3_CONTENT_12;
      }
    },
    decideTaskManageContent(item, evalNo) {
      if (evalNo == 1) {
        // 1回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_1;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_1;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_1;
      } else if (evalNo == 2) {
        // 2回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_2;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_2;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_2;
      } else if (evalNo == 3) {
        // 3回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_3;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_3;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_3;
      } else if (evalNo == 4) {
        // 4回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_4;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_4;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_4;
      } else if (evalNo == 5) {
        // 5回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_5;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_5;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_5;
      } else if (evalNo == 6) {
        // 6回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_6;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_6;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_6;
      } else if (evalNo == 7) {
        // 7回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_7;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_7;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_7;
      } else if (evalNo == 8) {
        // 8回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_8;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_8;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_8;
      } else if (evalNo == 9) {
        // 9回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_9;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_9;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_9;
      } else if (evalNo == 10) {
        // 10回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_10;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_10;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_10;
      } else if (evalNo == 11) {
        // 11回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_11;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_11;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_11;
      } else if (evalNo == 12) {
        // 12回目
        this.taskManageContent1 = item.TASK_MANAGE_1_CONTENT_12;
        this.taskManageContent2 = item.TASK_MANAGE_2_CONTENT_12;
        this.taskManageContent3 = item.TASK_MANAGE_3_CONTENT_12;
      }
    },
  },
};
</script>
