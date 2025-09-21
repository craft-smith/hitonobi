<template>
  <v-container>
    <Breadcrumbs :crumbs="crumbs" />
    <PageHeader>
      <template v-slot:header
        ><span style="margin-right: 50px">二次評価設定</span
        ><v-btn @click="linkToOtherWindow()" text color="blue"
          >評価の経緯を見る</v-btn
        ></template
      >
      <template v-slot:annotation
        >【{{ periodName }}】【{{
          userName
        }}】さんの二次評価を行います</template
      >
    </PageHeader>

    <v-row>
      <v-tabs v-model="tab" grow show-arrows>
        <v-tab v-if="isTotalTargetTabActive">{{ totalTargetTitle }}</v-tab>
        <v-tab v-if="isActionTargetTabActive">{{ humanPowerTitle }}</v-tab>
        <v-tab v-if="isChallengeTargetTabActive">{{
          challengeGoalTitle
        }}</v-tab>
        <v-tab v-if="isCommentTabActive">{{ commentTitle }}</v-tab>
        <v-tab v-if="isLastConfirmTabActive">{{ lastConfirmTitle }}</v-tab>
      </v-tabs>
    </v-row>
    <p v-if="isTotalTargetTabActive">
      <TotalTarget
        v-if="tab === totalTargetTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :evalKind="1"
        @next="tab = totalTargetNextTabNo"
      />
    </p>
    <p v-if="isActionTargetTabActive">
      <ActionTarget
        v-if="tab === actionTargetTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :entryKind="entryKind"
        :evalKind="1"
        :periodId="periodId"
        @next="tab = actionTargetNextTabNo"
      />
    </p>
    <p v-if="isChallengeTargetTabActive">
      <ChallengeTarget
        v-if="tab === challengeTargetTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :entryKind="entryKind"
        :evalKind="1"
        @next="tab = challengeTargetNextTabNo"
      />
    </p>
    <p v-if="isCommentTabActive">
      <Comment
        v-if="tab === commentTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :entryKind="entryKind"
        :evalKind="1"
        @next="tab = commentTabNextNo"
      />
    </p>
    <p v-if="isLastConfirmTabActive">
      <LastConfirm
        v-if="tab === lastConfirmTabNo"
        :goalId="goalIdDbUse"
        :userId="userIdDbUse"
        :entryKind="entryKind"
        :evalKind="1"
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
import { getSessionStorageItem } from '../../../common.js';
import TotalTarget from '@/components/pages/Evaluations/SecondTotalTarget.vue';
import ActionTarget from '@/components/pages/Evaluations/SecondActionTarget.vue';
import ChallengeTarget from '@/components/pages/Evaluations/SecondChallengeTarget.vue';
import Comment from '@/components/pages/Evaluations/SecondComment.vue';
import LastConfirm from '@/components/pages/Evaluations/SecondLastConfirm.vue';
import axios from 'axios';
import config from '../../../const.js';
import message from '../../../message.js';
import EvaluationView from './EvaluationViewLastDialog.vue';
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
          name: '二次評価',
          route: 'SecondEvaluation',
        },
        {
          name: '二次評価設定',
          route: 'SecondEvaluationDetail',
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
      evalNoCompleteFirst: 0,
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
        config.EVAL_KIND_SECOND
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
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_SECOND_WAIT &&
              response.data[0].EVAL_STATUS !=
                config.EVAL_STATUS_SECOND_DURING &&
              response.data[0].EVAL_STATUS != config.EVAL_STATUS_COMPLETE
            ) {
              var msgStr =
                '現在、評価の状態は「二次評価」ではありません。\n' +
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
