<template>
  <v-dialog v-model="dialog" scrollable max-width="600">
    <v-card>
      <v-card-title>
        {{ humanPowerTitle }} 二次評価
        <v-spacer />
        <IconButton icon="mdi-close" @click="cancel" />
      </v-card-title>

      <v-card-text>
        <v-form ref="act_form">
          <v-container>
            <v-row>
              <v-col cols="12" class="pt-0 pb-3 pl-1 pr-0">
                <h3>{{ actEmtName }}</h3>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="12" class="pt-1 pb-0 pl-1 pr-0"
                ><strong>行動内容1</strong></v-col
              >
              <v-col cols="12" class="pa-0">
                <h3
                  v-html="actEmtContent1"
                  style="
                    border: 2px double #ff7f50;
                    padding: 20px 10px 10px 10px;
                  "
                ></h3>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>自己評価計 : {{ selfScoreTotal1 }}</h3>
              </v-col>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>一次評価計 : {{ firstScoreTotal1 }}</h3>
              </v-col>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>目標数 : {{ actEmtGoalVal }}</h3>
              </v-col>
            </v-row>
            <v-row class="pa-0 mb-n6">
              <v-col cols="4" class="pt-6 pb-0 pl-0 pr-10">
                <FormInputComponent
                  label="二次評価"
                  type="number"
                  v-model="secondScoreTotal1"
                  @input="onClacEvalScore1"
                />
              </v-col>
              <v-col cols="4" class="pt-10 pb-0 pl-1 pr-0">
                <h3>ウェイト : {{ actEmtWeight1 }}</h3>
              </v-col>
              <v-col cols="4" class="pt-10 pb-0 pl-1 pr-0">
                <h3>
                  評価点数 :
                  <strong style="color: red">{{ evalCalcScore1 }}</strong> 点
                </h3>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-8 mb-n6">
              <v-col class="pa-0">
                <p><small>※小数点第2桁より切捨</small></p>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="12" class="pt-3 pb-0 pl-1 pr-0"
                ><strong>行動内容2</strong></v-col
              >
              <v-col cols="12" class="pa-0">
                <h3
                  v-html="actEmtContent2"
                  style="
                    border: 2px double #ff7f50;
                    padding: 20px 10px 10px 10px;
                  "
                ></h3>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>自己評価計 : {{ selfScoreTotal2 }}</h3>
              </v-col>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>一次評価計 : {{ firstScoreTotal2 }}</h3>
              </v-col>
              <v-col cols="4" class="pt-4 pb-0 pl-1 pr-0">
                <h3>目標数 : {{ actEmtGoalVal }}</h3>
              </v-col>
            </v-row>
            <v-row class="pa-0 mb-n6">
              <v-col cols="4" class="pt-6 pb-0 pl-0 pr-10">
                <FormInputComponent
                  label="二次評価"
                  type="number"
                  v-model="secondScoreTotal2"
                  @input="onClacEvalScore2"
                />
              </v-col>
              <v-col cols="4" class="pt-10 pb-0 pl-1 pr-0">
                <h3>ウェイト : {{ actEmtWeight2 }}</h3>
              </v-col>
              <v-col cols="4" class="pt-10 pb-0 pl-1 pr-0">
                <h3>
                  評価点数 :
                  <strong style="color: red">{{ evalCalcScore2 }}</strong> 点
                </h3>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-8">
              <v-col class="pa-0">
                <p><small>※小数点第2桁より切捨</small></p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pa-0">
                <Button @click="erntry_confirm" color="primary">登録</Button>
              </v-col>
            </v-row>
          </v-container>
        </v-form>

        <Loader :loading="loading" />

        <ConfirmDialog
          ref="confirm"
          :title="humanPowerTitleMsg"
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
  calcActEvlScoreMathFloor,
} from '../../../common.js';

export default {
  components: {
    ConfirmDialog,
    DialogMessageAsync,
  },
  data: () => ({
    dialog: false,
    editData: {},
    resolve: null,
    reject: null,
    loading: false,
    groupId: 0,
    confirmMessage: null,
    humanPowerTitle: '',
    humanPowerTitleMsg: '',
    entryKind: '',

    goalId: '',
    userId: '',
    actEmtId: '',
    actEmtName: '',
    actEmtContent1: '',
    actEmtContent2: '',
    selfScoreTotal1: '',
    selfScoreTotal2: '',
    firstScoreTotal1: '',
    firstScoreTotal2: '',
    secondScoreTotal1: '',
    secondScoreTotal2: '',
    actEmtWeight1: '',
    actEmtWeight2: '',
    actEmtGoalVal: '',
    evalCalcScore1: '',
    evalCalcScore2: '',

    // 不正な状態か否か
    hasWrong: false,
  }),
  methods: {
    open(
      goalId,
      userId,
      groupId,
      actEmtId,
      actEmtName,
      actEmtContent1,
      actEmtContent2,
      selfScoreTotal1,
      selfScoreTotal2,
      firstScoreTotal1,
      firstScoreTotal2,
      secondScoreTotal1,
      secondScoreTotal2,
      actEmtWeight1,
      actEmtWeight2,
      actEmtGoalVal,
      humanPowerTitle,
      entryKind
    ) {
      // 初期化
      this.goalId = goalId;
      this.userId = userId;
      this.dialog = true;
      this.hasWrong = false;

      this.humanPowerTitle = humanPowerTitle;
      this.humanPowerTitleMsg = humanPowerTitle + config.MESSAGE_EDIT;
      this.entryKind = entryKind;

      this.groupId = groupId;
      this.actEmtId = actEmtId;
      this.actEmtName = groupId + '. ' + actEmtName;
      this.actEmtContent1 = actEmtContent1;
      this.actEmtContent2 = actEmtContent2;
      this.selfScoreTotal1 = selfScoreTotal1;
      this.selfScoreTotal2 = selfScoreTotal2;
      this.firstScoreTotal1 = firstScoreTotal1;
      this.firstScoreTotal2 = firstScoreTotal2;
      this.secondScoreTotal1 = secondScoreTotal1;
      this.secondScoreTotal2 = secondScoreTotal2;
      this.actEmtWeight1 = actEmtWeight1;
      this.actEmtWeight2 = actEmtWeight2;
      this.actEmtGoalVal = actEmtGoalVal;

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
    onClacEvalScore1() {
      // 行動内容1の評価点数計算
      this.evalCalcScore1 = calcActEvlScoreMathFloor(
        this.secondScoreTotal1,
        this.actEmtGoalVal,
        this.actEmtWeight1
      );
    },
    onClacEvalScore2() {
      // 行動内容2の評価点数計算
      this.evalCalcScore2 = calcActEvlScoreMathFloor(
        this.secondScoreTotal2,
        this.actEmtGoalVal,
        this.actEmtWeight2
      );
    },
    erntry_confirm() {
      if (!this.secondScoreTotal1) {
        // 二次評価１
        this.$refs.dialog.open(
          'info',
          '二次評価1が入力されていません。二次評価1を入力して下さい。'
        );
        return;
      }
      if (this.actEmtContent2 && !this.secondScoreTotal2) {
        // 二次評価２
        this.$refs.dialog.open(
          'info',
          '二次評価2が入力されていません。二次評価2を入力して下さい。'
        );
        return;
      }
      if (this.secondScoreTotal1 > this.actEmtGoalVal) {
        this.$refs.dialog.open(
          'info',
          '二次評価1の入力値が目標値を超えています。\n' +
            ' 二次評価には、目標値以下の数値を入力してください。'
        );
        this.secondScoreTotal1 = this.actEmtGoalVal;
        return;
      }
      if (this.actEmtContent2 && this.secondScoreTotal2 > this.actEmtGoalVal) {
        this.$refs.dialog.open(
          'info',
          '二次評価2の入力値が目標値を超えています。\n' +
            ' 二次評価には、目標値以下の数値を入力してください。'
        );
        this.secondScoreTotal2 = this.actEmtGoalVal;
        return;
      }
      if (this.entryKind == config.ENTRY_KIND_UPDATE) {
        this.confirmMessage =
          this.humanPowerTitle +
          'の二次評価を登録しますか？\n\n' +
          ' 注) 二次評価の修正で評価を変更した場合は、必ず、評価の確定を行ってください。\n' +
          ' ※評価の確定を行わないと、不正な評価点数が算出されてしまいます。';
      } else {
        this.confirmMessage =
          this.humanPowerTitle + 'の二次評価を登録しますか？';
      }

      // 確認ダイアログ表示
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

          if (!this.actEmtContent2) {
            // 行動内容2が登録されていない場合
            this.secondScoreTotal2 = config.GOAL_INIT_VAL;
          }

          // 共通
          this.updateAt = moment().format('YYYYMMDDHHmmss');

          //----- 行動要素情報更新リクエストPOST
          axios
            .post(
              config.CONNECT_EVALUATIONS_URL +
                '/Evaluations/manages/evaluation/actemt/second/update',
              {
                SESSION_ID: userInfo.SESSION_ID,
                SESSION_USER_ID: userInfo.USER_ID,
                GROUP_ID: this.groupId,

                GOAL_ID: this.goalId,
                USER_ID: this.userId,
                ACT_EMT_GOAL1_SECOND_SCORE: this.secondScoreTotal1,
                ACT_EMT_GOAL2_SECOND_SCORE: this.secondScoreTotal2,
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

    async regist() {
      this.dialog = false;
    },
    cancel() {
      this.dialog = false;
    },
  },
};
</script>
