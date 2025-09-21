<template>
  <v-dialog v-model="dialog" scrollable max-width="500">
    <v-card>
      <v-card-title>
        {{ challengeGoalTitle }} 二次評価
        <v-spacer />
        <IconButton icon="mdi-close" @click="cancel" />
      </v-card-title>

      <v-card-text>
        <v-form ref="chg_form" onsubmit="return false;">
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
                <h3>自己評価 : {{ chgGoalSelfScoreTotal }}</h3>
              </v-col>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>一次評価 : {{ chgGoalFirstScoreTotal }}</h3>
              </v-col>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>目標数 : {{ chgGoalGoalVal }}</h3>
              </v-col>
            </v-row>
            <v-row class="pa-0 mb-n6">
              <v-col cols="4" class="pt-6 pb-0 pl-0 pr-10">
                <FormInputComponent
                  label="二次評価"
                  type="number"
                  v-model="chgGoalSecondScore"
                  @input="onClacEvalScore"
                />
              </v-col>
              <v-col cols="4" class="pt-10 pb-0 pl-1 pr-0">
                <h3>ウェイト : {{ chgWeight }}</h3>
              </v-col>
              <v-col cols="4" class="pt-10 pb-0 pl-1 pr-0">
                <h3>
                  評価点数 :
                  <strong style="color: red">{{ chgCalcScore }}</strong> 点
                </h3>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-7">
              <v-col class="pa-0">
                <p><small>※小数点第2桁より切捨</small></p>
              </v-col>
            </v-row>
            <v-row>
              <v-col>
                <Button @click="erntry_confirm" color="primary">登録</Button>
              </v-col>
            </v-row>
          </v-container>
        </v-form>

        <Loader :loading="loading" />

        <ConfirmDialog
          ref="confirm"
          :title="challengeGoalTitleMsg"
          :message="confirmMessage"
          buttonMessage="OK"
          @confirm="editEvaluationInfo"
        >
        </ConfirmDialog>
        <DialogMessageAsync ref="asyncdialog" @confirm="asyncDialogBack">
        </DialogMessageAsync>
        <DialogMessage ref="dialog" />
      </v-card-text>
    </v-card>
  </v-dialog>
</template>

<script>
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import DialogMessageAsync from '@/components/Common/DialogMessageAsync.vue';
import axios from 'axios';
import config from '../../../const.js';
import message from '../../../message.js';
import moment from 'moment';
import {
  getSessionStorageItem,
  calcChgEvlScoreMathFloor,
} from '../../../common.js';

export default {
  components: {
    ConfirmDialog,
    DialogMessageAsync,
  },
  data: () => ({
    dialog: false,
    resolve: null,
    reject: null,
    loading: false,
    groupId: 0,
    confirmMessage: null,
    challengeGoalTitle: '',
    challengeGoalTitleMsg: '',
    goalId: '',
    userId: '',
    chgGoalContent: '',
    chgGoalSelfScoreTotal: '',
    chgGoalFirstScoreTotal: '',
    chgGoalSecondScore: '',
    chgGoalGoalVal: '',
    chgWeight: '',
    chgCalcScore: 0,
    entryKind: '',

    // 不正な状態か否か
    hasWrong: false,
  }),

  methods: {
    open(
      goalId,
      userId,
      groupId,
      chgGoalContent,
      chgGoalSelfScoreTotal,
      chgGoalFirstScoreTotal,
      chgGoalSecondScore,
      chgGoalGoalVal,
      chgWeight,
      challengeGoalTitle,
      entryKind
    ) {
      // 初期化
      this.goalId = goalId;
      this.userId = userId;
      this.dialog = true;
      this.hasWrong = false;

      this.challengeGoalTitle = challengeGoalTitle;
      this.challengeGoalTitleMsg = challengeGoalTitle + config.MESSAGE_EDIT;

      this.entryKind = entryKind;

      this.groupId = groupId;
      this.chgGoalContent = chgGoalContent;
      this.chgGoalSelfScoreTotal = chgGoalSelfScoreTotal;
      this.chgGoalFirstScoreTotal = chgGoalFirstScoreTotal;
      this.chgGoalSecondScore = chgGoalSecondScore;
      this.chgGoalGoalVal = chgGoalGoalVal;
      this.chgWeight = chgWeight;

      return new Promise((resolve, reject) => {
        this.resolve = resolve;
        this.reject = reject;
      });
    },
    asyncDialogBack() {
      if (this.hasWrong) {
        // 状態不正の場合、ログアウト
        this.$router.push({ name: 'Login' });
      }
    },
    onClacEvalScore() {
      // 評価点数計算
      this.chgCalcScore = calcChgEvlScoreMathFloor(
        this.chgGoalSecondScore,
        this.chgGoalGoalVal,
        this.chgWeight
      );
    },
    erntry_confirm() {
      if (!this.chgGoalSecondScore) {
        this.$refs.dialog.open(
          'info',
          '二次評価が入力されていません。二次評価を入力して下さい。'
        );
        return;
      }
      if (this.chgGoalSecondScore > this.chgGoalGoalVal) {
        this.$refs.dialog.open(
          'info',
          '二次評価の入力値が目標値を超えています。\n' +
            ' 二次評価には、目標値以下の数値を入力してください。'
        );
        this.chgGoalSecondScore = this.chgGoalGoalVal;
        return;
      }
      if (this.entryKind == config.ENTRY_KIND_UPDATE) {
        this.confirmMessage =
          this.challengeGoalTitle +
          'の二次評価を登録しますか？\n\n' +
          ' 注) 二次評価の修正で評価を変更した場合は、必ず、評価の確定を行ってください。\n' +
          ' ※評価の確定を行わないと、不正な評価点数が算出されてしまいます。';
      } else {
        this.confirmMessage =
          this.challengeGoalTitle + 'の二次評価を登録しますか？';
      }
      this.$refs.confirm.open();
    },
    editEvaluationInfo() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/evaluation/primary/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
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

          // 評価状態チェック(登録の場合のみ)
          if (this.entryKind == config.ENTRY_KIND_ENTRY) {
            if (
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_SECOND_WAIT &&
              response.data[0].EVAL_STATUS !=
                config.EVAL_STATUS_SECOND_DURING &&
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_COMPLETE
            ) {
              this.hasWrong = true; // 状態不正あり
              var msgStr =
                '現在、評価の状態は「二次評価」ではありません。\n' +
                ' 操作で不具合が発生する可能性があるため、Hitonobiをログアウトします。';
              this.$refs.asyncdialog.open('info', msgStr);
              return;
            }
          }

          // 共通
          this.updateAt = moment().format('YYYYMMDDHHmmss');

          //----- チャレンジ情報更新リクエストPOST
          axios
            .post(
              config.CONNECT_EVALUATIONS_URL +
                '/Evaluations/manages/evaluation/chggoal/second/update',
              {
                SESSION_ID: userInfo.SESSION_ID,
                SESSION_USER_ID: userInfo.USER_ID,
                GROUP_ID: this.groupId,

                GOAL_ID: this.goalId,
                USER_ID: this.userId,
                CHG_GOAL_SECOND_SCORE: this.chgGoalSecondScore,
                EVAL_STATUS: config.EVAL_STATUS_SECOND_DURING,
                UPDATED_AT: this.updateAt,
              }
            )
            .then((response) => {
              // ローディング画像終了
              this.loading = false;
              let msgStr = '';
              if (response.status == 200) {
                msgStr = '二次評価の更新が成功しました。';
                this.$refs.dialog.open('info', msgStr);
                this.resolve(true);
                this.dialog = false;
                this.$emit('edit');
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
