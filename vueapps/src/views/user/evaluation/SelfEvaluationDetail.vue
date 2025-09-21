<template>
  <v-container>
    <Breadcrumbs :crumbs="crumbs" />
    <PageHeader>
      <template v-slot:header
        ><span style="margin-right: 50px">自己評価設定</span
        ><v-btn @click="linkToOtherWindow()" text color="blue"
          >前月以前の評価を見る</v-btn
        ></template
      >
      <template v-slot:annotation
        >【{{ periodName }}】【{{ userName }}】さんの【{{
          evalMothName
        }}】の自己評価を行います。&nbsp;</template
      >
    </PageHeader>

    <v-row>
      <v-tabs v-model="tab" grow show-arrows>
        <v-tab
          v-if="isTotalTargetTabActive"
          @click="selectTab(totalTargetTabNo)"
          >{{ totalTargetTitle }}</v-tab
        >
        <v-tab
          v-if="isActionTargetTabActive"
          @click="selectTab(actionTargetTabNo)"
          >{{ humanPowerTitle }}</v-tab
        >
        <v-tab
          v-if="isChallengeTargetTabActive"
          @click="selectTab(challengeTargetTabNo)"
          >{{ challengeGoalTitle }}</v-tab
        >
        <v-tab v-if="isCommentTabActive" @click="selectTab(commentTabNo)">{{
          commentTitle
        }}</v-tab>
        <v-tab
          v-if="isLastConfirmTabActive"
          @click="selectTab(lastConfirmTabNo)"
          >{{ lastConfirmTitle }}</v-tab
        >
      </v-tabs>
    </v-row>
    <p v-if="isTotalTargetTabActive">
      <TotalTarget
        v-if="tab === totalTargetTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :completeNo="completeNo"
        :entryKind="entryKind"
        :evalKind="0"
        :currentTabName="totalTargetTitle"
        ref="childTotalTarget"
        @next="
          tab = totalTargetNextTabNo;
          currentSlectTabNo = totalTargetNextTabNo;
        "
      />
    </p>
    <p v-if="isActionTargetTabActive">
      <ActionTarget
        v-if="tab === actionTargetTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :completeNo="completeNo"
        :entryKind="entryKind"
        :evalKind="0"
        :periodId="periodId"
        :currentTabName="humanPowerTitle"
        ref="childActionTarget"
        @next="
          tab = actionTargetNextTabNo;
          currentSlectTabNo = actionTargetNextTabNo;
        "
      />
    </p>
    <p v-if="isChallengeTargetTabActive">
      <ChallengeTarget
        v-if="tab === challengeTargetTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :completeNo="completeNo"
        :entryKind="entryKind"
        :evalKind="0"
        :currentTabName="challengeGoalTitle"
        ref="childChallengeTarget"
        @next="
          tab = challengeTargetNextTabNo;
          currentSlectTabNo = challengeTargetNextTabNo;
        "
      />
    </p>
    <p v-if="isCommentTabActive">
      <Comment
        v-if="tab === commentTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :completeNo="completeNo"
        :entryKind="entryKind"
        :evalKind="0"
        ref="childCommentTarget"
        :currentTabName="commentTitle"
        @next="
          tab = commentTabNextNo;
          currentSlectTabNo = commentTabNextNo;
        "
      />
    </p>
    <p v-if="isLastConfirmTabActive">
      <LastConfirm
        v-if="tab === lastConfirmTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :completeNo="completeNo"
        :entryKind="entryKind"
        :evalKind="0"
      />
    </p>
    <Loader :loading="loading" />
    <DialogMessage ref="dialog" />
    <EvaluationView ref="edit" />
    <DialogMessageAsync ref="asyncdialog" @confirm="asyncDialogBack">
    </DialogMessageAsync>
  </v-container>
</template>

<script>
import { getSessionStorageItem, makeMonthFormatStr } from '../../../common.js';
import TotalTarget from '@/components/pages/Evaluations/TotalTarget.vue';
import ActionTarget from '@/components/pages/Evaluations/ActionTarget.vue';
import ChallengeTarget from '@/components/pages/Evaluations/ChallengeTarget.vue';
import Comment from '@/components/pages/Evaluations/Comment.vue';
import LastConfirm from '@/components/pages/Evaluations/LastConfirm.vue';
import axios from 'axios';
import config from '../../../const.js';
import message from '../../../message.js';
import EvaluationView from './EvaluationViewDialog.vue';
import DialogMessageAsync from '@/components/Common/DialogMessageAsync.vue';

export default {
  components: {
    TotalTarget,
    ActionTarget,
    ChallengeTarget,
    Comment,
    LastConfirm,
    EvaluationView,
    DialogMessageAsync,
  },

  data() {
    return {
      crumbs: [
        {
          name: '自己評価',
          route: 'SelfEvaluation',
        },
        {
          name: '自己評価設定',
          route: 'SelfEvaluationDetail',
        },
      ],

      loading: false,
      item: {
        NAME: 'テスト',
      },

      totalTargets: [],
      actionTargets: [],
      challengeTargets: [],
      comment: {},
      userInfo: {},

      tab: 0,
      totalTargetTabNo: 0,
      actionTargetTabNo: 1,
      challengeTargetTabNo: 2,
      commentTabNo: 3,
      lastConfirmTabNo: 4,

      totalTargetNextTabNo: 1,
      actionTargetNextTabNo: 2,
      challengeTargetNextTabNo: 3,
      commentTabNextNo: 4,

      currentSlectTabNo: 0,

      isTotalTargetTabActive: false,
      isActionTargetTabActive: false,
      isChallengeTargetTabActive: false,
      isCommentTabActive: false,
      isLastConfirmTabActive: false,

      isEdit: false,
      hasAction: false,

      goalIdDbUse: '',
      userIdDbUse: '',

      periodId: '',

      userName: 'データなし',
      periodName: 'データなし',
      evalMothName: 'データなし',
      evalNoCompleteSelf: 0,

      humanPowerTitle: '',
      challengeGoalTitle: '',
      totalTargetTitle: '',
      commentTitle: '',
      lastConfirmTitle: '',

      confirmTitle: 'TEST',
      confirmMessage: 'TEST MESSAGE',
    };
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
  },

  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    this.goalIdDbUse = Buffer.from(this.goalId, 'base64').toString();
    this.userIdDbUse = Buffer.from(this.userId, 'base64').toString();

    this.evalNoCompleteSelf = Number(this.completeNo);

    // ログインユーザーチェック
    this.checkLoginUser();

    // 評価情報取得
    this.get_evaluation();
  },

  methods: {
    asyncDialogBack() {
      // ログイン画面遷移処理
      this.$router.push({ name: 'Login' });
    },
    async checkLoginUser() {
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
              var msgStr =
                'Hitonobiを操作しているスタッフ様の等級が変更されています。\n' +
                ' 操作で不具合が発生する可能性があるため、Hitonobiをログアウトします。';
              this.$refs.asyncdialog.open('info', msgStr);
              return;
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
    async selectTab(tabNo) {
      if (this.currentSlectTabNo == this.totalTargetTabNo) {
        if (tabNo != this.totalTargetTabNo) {
          // 総合目標Tab切替時イベント
          this.$refs.childTotalTarget.tabSwitchEvent();
        }
      } else if (this.currentSlectTabNo == this.actionTargetTabNo) {
        if (tabNo != this.actionTargetTabNo) {
          // 行動目標Tab切替時イベント
          this.$refs.childActionTarget.tabSwitchEvent();
        }
      } else if (this.currentSlectTabNo == this.challengeTargetTabNo) {
        if (tabNo != this.challengeTargetTabNo) {
          // チャレンジ目標Tab切替時イベント
          this.$refs.childChallengeTarget.tabSwitchEvent();
        }
      } else if (this.currentSlectTabNo == this.commentTabNo) {
        if (tabNo != this.commentTabNo) {
          // 振り返りTab切替時イベント
          this.$refs.childCommentTarget.tabSwitchEvent();
        }
      }
      // 現在に選択しているタブ番号を設定
      this.currentSlectTabNo = tabNo;
    },
    updateActions(item) {
      console.log('updateActions', item);
    },

    updateChallenge(item) {
      console.log('updateChallenge', item);
    },

    updateComment() {
      console.log('updateComment', this.comment);
    },

    saveDraft() {
      console.log('saveDraft');
    },

    save() {
      console.log('save');
    },
    linkToOtherWindow() {
      // 評価閲覧画面表示
      this.$refs.edit.open(
        this.goalIdDbUse,
        this.userIdDbUse,
        this.periodId,
        config.EVAL_KIND_SELF
      );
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

      // タブを一時的に非表示
      this.isTotalTargetTabActive = false;
      this.isActionTargetTabActive = false;
      this.isChallengeTargetTabActive = false;
      this.isCommentTabActive = false;
      this.isLastConfirmTabActive = false;

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/evaluation/primary/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.goalIdDbUse +
            '/' +
            this.userIdDbUse
        )
        .then((response) => {
          // 評価データ取得
          const items = response.data[0];
          if (items == null) {
            this.$refs.dialog.open('info', message.MSG_INFO_EVALUATION_NO_DATA);
            return;
          }

          // 評価状態チェック(登録の場合のみ)
          if (this.entryKind == config.ENTRY_KIND_ENTRY) {
            if (
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_SELF_WAIT &&
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_SELF_DURING
            ) {
              var msgStr =
                '現在、評価の状態は「自己評価」ではありません。\n' +
                ' 操作で不具合が発生する可能性があるため、Hitonobiをログアウトします。';
              this.$refs.asyncdialog.open('info', msgStr);
              return;
            }
          }

          this.userName = items.USER_NAME;
          this.periodName = items.PERIOD_NAME;
          this.periodId = items.PERIOD_ID;

          // タイトル設定
          this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
          this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          this.totalTargetTitle = response.data[0].TOTAL_TARGET_TITLE;
          this.commentTitle = response.data[0].COMMENT_TITLE;
          this.lastConfirmTitle = response.data[0].LAST_CONFIRM_TITLE;

          this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
          if (this.humanPowerRate == 0) {
            this.hasAction = false;
          } else {
            this.hasAction = true;
          }

          // 評価年月設定
          if (this.evalNoCompleteSelf == 1) {
            // 1回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_1,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 2) {
            // 2回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_2,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 3) {
            // 3回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_3,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 4) {
            // 4回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_4,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 5) {
            // 5回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_5,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 6) {
            // 6回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_6,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 7) {
            // 7回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_7,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 8) {
            // 8回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_8,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 9) {
            // 9回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_9,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 10) {
            // 10回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_10,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 11) {
            // 11回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_11,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          } else if (this.evalNoCompleteSelf == 12) {
            // 12回目
            this.evalMothName = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_12,
              config.TITLE_REPLACE_YEAR_STR,
              config.TITLE_REPLACE_MONTH_STR
            );
          }

          //##### 評価データチェック
          //---- チャレンジ目標必須チェック
          /*
          if (
            response.data[0].CHG_GOAL_1_CONTENT == config.GOAL_EMPTY_STRING ||
            response.data[0].CHG_GOAL_2_CONTENT == config.GOAL_EMPTY_STRING ||
            response.data[0].CHG_GOAL_3_CONTENT == config.GOAL_EMPTY_STRING ||
            response.data[0].CHG_GOAL_4_CONTENT == config.GOAL_EMPTY_STRING
          ) {
            this.$refs.dialog.open(
              'info',
              this.challengeGoalTitle +
                'が4つ追加されていないため、評価を開始できません。。\n' +
                ' ' +
                this.challengeGoalTitle +
                'を追加するよう、管理者様に依頼してください。'
            );
            return;
          }
          */
          if (response.data[0].CHG_GOAL_1_CONTENT == config.GOAL_EMPTY_STRING) {
            this.$refs.dialog.open(
              'info',
              this.challengeGoalTitle +
                'が一つも追加されていないため、評価を開始できません。\n' +
                ' ' +
                this.challengeGoalTitle +
                'を追加するよう、管理者様に依頼してください。'
            );
            return;
          }
          //---- 行動内容ウェイトチェック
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
                  'でないため、評価を開始できません。\n' +
                  ' ウェイトに正しい値を入力するよう、管理者様に依頼してください。'
              );
              return;
            }
          }

          //----- チャレンジ目標ウェイトチェック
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
                'でないため、評価を開始できません。\n' +
                ' ウェイトに正しい値を入力するよう、管理者様に依頼してください。'
            );
            return;
          }

          // 活性制御
          if (
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SELF_WAIT ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SELF_DURING
          ) {
            this.isEdit = true; // 編集許可
          } else {
            this.isEdit = false; // 編集不可
          }

          // 評価項目タブを表示
          if (this.hasAction) {
            // 行動内容を表示する場合
            this.isTotalTargetTabActive = true;
            this.isActionTargetTabActive = true;
            this.isChallengeTargetTabActive = true;
            this.isCommentTabActive = true;
            this.isLastConfirmTabActive = true;

            this.totalTargetTabNo = 0;
            this.actionTargetTabNo = 1;
            this.challengeTargetTabNo = 2;
            this.commentTabNo = 3;
            this.lastConfirmTabNo = 4;

            this.totalTargetNextTabNo = 1;
            this.actionTargetNextTabNo = 2;
            this.challengeTargetNextTabNo = 3;
            this.commentTabNextNo = 4;
          } else {
            // 行動内容を表示しない場合
            this.isTotalTargetTabActive = true;
            this.isActionTargetTabActive = false;
            this.isChallengeTargetTabActive = true;
            this.isCommentTabActive = true;
            this.isLastConfirmTabActive = true;

            this.totalTargetTabNo = 0;
            this.actionTargetTabNo = 9;
            this.challengeTargetTabNo = 1;
            this.commentTabNo = 2;
            this.lastConfirmTabNo = 3;

            this.totalTargetNextTabNo = 1;
            this.actionTargetNextTabNo = 9;
            this.challengeTargetNextTabNo = 2;
            this.commentTabNextNo = 3;
          }
          this.tab = 0;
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
