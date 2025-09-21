<template>
  <v-container>
    <Breadcrumbs :crumbs="crumbs" />
    <PageHeader>
      <template v-slot:header>年度項目設定</template>
      <template v-slot:annotation>
        <strong>【{{ periodName }}】</strong>
        <small v-if="isEdit">
          の評価項目の設定を行います。部署と優先順位を選択して表示ボタンをクリックした後、各評価項目の設定を行ってください。</small
        >
        <small v-if="!isEdit">
          の評価項目を表示します。部署と優先順位を選択して表示ボタンをクリックした後、該当する評価データを参照できます。</small
        ><br />
        <div style="text-align: left; padding: 0px 0px 0px 10px">
          <small v-if="isEdit">
            また、「評価作成」ボタンを押下すると評価を行うスタッフ様の評価データが作成されます。</small
          >
          <small v-if="!isEdit">
            ※本年度の評価はすでに開始されているため、評価データの作成・編集はできません。</small
          >
        </div>
      </template>
    </PageHeader>

    <v-row class="text-center px-3">
      <v-col cols="12" sm="4" md="3" lg="3" class="pt-0 pb-1 pl-3 pr-3 ma-0">
        <v-select
          label="部署"
          v-model="departmentName"
          item-text="label"
          item-value="value"
          :items="departmentItems"
          @input="departmentSelect"
          outlined
          dense
          return-object
        />
      </v-col>
      <v-col cols="12" sm="3" md="3" lg="3" class="pt-0 pb-1 pl-3 pr-3 ma-0">
        <v-select
          label="優先順位"
          v-model="userRank"
          item-text="label"
          item-value="value"
          :items="userRankItems"
          @input="userRankSelect"
          outlined
          dense
          return-object
        />
      </v-col>

      <v-col cols="6" sm="2" md="2" lg="2" class="pt-0 pb-1 pl-3 pr-3 ma-0">
        <Button @click="showGoalTab()" color="primary">目標表示</Button>
      </v-col>
      <v-col cols="6" sm="2" md="2" lg="2" class="pt-0 pb-1 pl-3 pr-3 ma-0">
        <Button v-if="isEdit" @click="create_evaluation_confirm()" color="info"
          >評価作成</Button
        >
      </v-col>
      <v-col cols="6" sm="2" md="2" lg="2" class="pt-0 pb-1 pl-3 pr-3 ma-0">
        <Button v-if="isEdit" @click="delete_evaluation_confirm()" color="info"
          >評価削除</Button
        >
      </v-col>
    </v-row>
    <v-row class="text-center px-3" v-if="isRateActive">
      <v-col cols="12" sm="3" md="3" lg="2" class="pt-0 pb-1 pl-3 pr-3 ma-0">
        <FormInputComponent
          label="人間力(%)"
          v-model="humanPowerRate"
          type="number"
          :counter="3"
          clearable
          v-bind:disabled="!isEdit"
        />
      </v-col>
      <v-col cols="12" sm="3" md="3" lg="2" class="pt-0 pb-1 pl-3 pr-3 ma-0">
        <FormInputComponent
          label="チャレンジ目標(%)"
          v-model="challengeGoalRate"
          type="number"
          :counter="3"
          clearable
          v-bind:disabled="!isEdit"
        />
      </v-col>
      <v-col cols="6" sm="2" md="2" lg="2" class="pt-0 pb-1 pl-3 pr-3 ma-0">
        <Button v-if="isEdit" @click="change_rate_confirm()" color="primary"
          >比率更新</Button
        >
      </v-col>
    </v-row>

    <v-row>
      <v-tabs v-model="tab" grow show-arrows>
        <v-tab v-if="isActionTabActive">{{ humanPowerTitle }}</v-tab>
        <v-tab v-if="isChallengeTabActive">{{ challengeGoalTitle }}</v-tab>
        <v-tab v-if="isTotalTabActive">{{ totalTargetTitle }}、他</v-tab>
      </v-tabs>
    </v-row>

    <p v-if="isActionTabActive">
      <ActionDetail
        v-if="tab === actionTabNo"
        :periodId="periodIdDbUse"
        :departmentKey="departmentName.value"
        :userRank="userRank.value"
        :periodStatus="periodStatus"
      />
    </p>
    <p v-if="isChallengeTabActive">
      <ChallengeTarget
        v-if="tab === challengeTabNo"
        :periodId="periodIdDbUse"
        :departmentKey="departmentName.value"
        :userRank="userRank.value"
        :periodStatus="periodStatus"
      />
    </p>
    <p v-if="isTotalTabActive">
      <TotalTartget
        v-if="tab === totalTabNo"
        :periodId="periodIdDbUse"
        :departmentKey="departmentName.value"
        :userRank="userRank.value"
        :periodStatus="periodStatus"
      />
    </p>
    <Loader :loading="loading" />
    <DialogMessage ref="dialog" />
    <ConfirmDialog
      ref="confirm"
      title="年度項目編集"
      :message="confirmMessage"
      buttonMessage="OK"
      @confirm="editGoalInfo"
    >
    </ConfirmDialog>
  </v-container>
</template>

<script>
import ActionDetail from '@/components/pages/Manages/ActionDetail.vue';
import ChallengeTarget from '@/components/pages/Manages/ChallengeTarget.vue';
import TotalTartget from '@/components/pages/Manages/TotalTartget.vue';
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import axios from 'axios';
import config from '../../const.js';
import message from '../../message.js';
import moment from 'moment';
import { getSessionStorageItem, makeEvalNum } from '../../common.js';

export default {
  components: {
    ActionDetail,
    ChallengeTarget,
    TotalTartget,
    ConfirmDialog,
  },
  data() {
    return {
      // Breadcrumbs
      crumbs: [
        {
          name: '年度設定',
          route: 'PeriodSetting',
        },
        {
          name: '年度項目設定',
          route: 'PeriodPartSetting',
        },
      ],
      departmentNameBackUp: '',
      departmentName: { value: '', label: '' },
      userRankBackUp: '',
      userRank: { label: '', value: '' },
      departmentItems: [],
      userRankItems: [],
      departmentItemsTemp: [],
      userRankItemsTemp: [],
      departmentItemsUserData: [],
      userRankItemsUserData: [],
      items: [],
      userInfo: {},

      // TAB情報
      tab: 0,
      isRateActive: false,
      isActionTabActive: false,
      isChallengeTabActive: false,
      isTotalTabActive: false,
      actionTabNo: 0,
      challengeTabNo: 1,
      totalTabNo: 2,
      hasAction: true,
      isChangeRate: false,
      isDelete: false,
      confirmMessage: null,
      isEdit: true,

      // 組織情報
      totalGoalTitle1: '',
      totalGoalTitle2: '',
      totalGoalTitle3: '',
      humanPowerTitle: '',
      challengeGoalTitle: '',
      totalTargetTitle: '',
      commentTitle: '',
      lastConfirmTitle: '',
      taskSelfTitle1: '',
      taskSelfTitle2: '',
      taskSelfTitle3: '',
      taskManageTitle1: '',
      taskManageTitle2: '',
      taskManageTitle3: '',
      userRankName1: '',
      userRankName2: '',
      userRankName3: '',
      userRankName4: '',
      userRankName5: '',

      // 年度情報
      periodIdDbUse: '',
      periodName: '',
      goalInterval: '',
      periodStatus: config.PERIOD_STATUS_BEFORE_GOAL,
      symbolPoint1: 0,
      symbolPoint2: 0,
      symbolPoint3: 0,
      symbolPoint4: 0,
      symbolPoint5: 0,

      // 目標情報
      goalId: '',
      goalStatus: config.GORL_DATA_MAKING,
      humanPowerRate: 0,
      challengeGoalRate: 0,
      actEmtGoalVal: 0,
      createdAt: '',
      updateAt: '',
    };
  },

  props: {
    periodId: {
      type: [String, String],
      required: true,
    },
  },

  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    // 年度情報を取得
    this.periodIdDbUse = Buffer.from(this.periodId, 'base64').toString();
    this.getPeriod();

    // ユーザランク情報の設定
    this.get_userRank();
    // 部署情報の設定
    this.get_department();
    // 組織情報の設定
    this.get_organization();
  },

  methods: {
    departmentSelect() {
      if (this.departmentNameBackUp != this.departmentName.label) {
        this.isActionTabActive = false;
        this.isChallengeTabActive = false;
        this.isTotalTabActive = false;
        this.isRateActive = false;
        this.departmentNameBackUp = this.departmentName.label;
      }
    },
    userRankSelect() {
      if (this.userRankBackUp != this.userRank.label) {
        this.isActionTabActive = false;
        this.isChallengeTabActive = false;
        this.isTotalTabActive = false;
        this.isRateActive = false;
        this.userRankBackUp = this.userRank.label;
      }
    },
    showGoalTab() {
      var departmentName = this.departmentName.value;
      var userRank = this.userRank.value;
      if (!departmentName || !userRank) {
        this.$refs.dialog.open(
          'info',
          '部署もしくは優先順位が選択されていません。\n' +
            ' 部署と優先順位を選択してください。'
        );
        return;
      }

      if (!this.totalTargetTitle) {
        this.$refs.dialog.open(
          'info',
          '総合目標のタイトルを取得できません。\n' +
            ' 組織情報設定画面で総合目標タイトルが入力されていることをご確認ください。'
        );
        return;
      }

      // 目標データを作成し、各評価項目タブを表示する
      this.editGoalInfoRequest();
    },
    change_rate_confirm() {
      // 人間力
      if (!this.humanPowerRate) {
        this.$refs.dialog.open(
          'info',
          '人間力比率が入力されていません。人間力比率を入力して下さい。'
        );
        return;
      }
      // 人間力 + チャレンジ目標
      var totalWeight =
        Number(this.humanPowerRate) + Number(this.challengeGoalRate);
      if (totalWeight != 100) {
        this.$refs.dialog.open(
          'info',
          '人間力比率とチャレンジ目標比率の合計が「100」でありません。\n' +
            ' 合計が「100」となるように比率を入力して下さい。'
        );
        return;
      }
      // チャレンジ
      if (!this.challengeGoalRate) {
        this.$refs.dialog.open(
          'info',
          'チャレンジ目標比率が入力されていません。チャレンジ目標比率を入力して下さい。'
        );
        return;
      } else {
        var goalRate = Number(this.challengeGoalRate);
        if (goalRate == 0) {
          this.$refs.dialog.open(
            'info',
            'チャレンジ目標比率には「0」を設定できません。\n' +
              ' チャレンジ目標比率の見直しをお願いします。'
          );
          return;
        }
      }

      // 年度情報再取得
      this.getPeriod();

      this.isChangeRate = true;
      // 確認ダイアログ表示
      this.confirmMessage = '比率情報を更新しますか？';
      this.$refs.confirm.open();
    },
    async create_evaluation_confirm() {
      this.isChangeRate = false;

      var departmentName = this.departmentName.value;
      var userRank = this.userRank.value;
      if (!departmentName || !userRank) {
        this.$refs.dialog.open(
          'info',
          '部署もしくは優先順位が選択されていません。\n' +
            ' 部署と優先順位を選択してください。'
        );
        return;
      }

      let goalId =
        this.periodIdDbUse + this.departmentName.value + this.userRank.value;
      let userInfo = getSessionStorageItem();

      // 年度情報再取得
      this.getPeriod();

      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/goal/primary/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            goalId
        )
        .then((response) => {
          if (response.data.length == 0) {
            this.$refs.dialog.open(
              'info',
              '部署：[' +
                this.departmentName.label +
                ']、優先順位：[' +
                this.userRank.label +
                '] のチャレンジ目標が存在しません。\n' +
                ' チャレンジ目標などを作成後、評価作成ボタンをクリックしてください。'
            );
            return;
          } else {
            // タブを一時的に非表示
            this.isActionTabActive = false;
            this.isChallengeTabActive = false;
            this.isTotalTabActive = false;

            //---- タブ情報再生成
            this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
            this.challengeGoalRate = Number(
              response.data[0].CHALLENGE_GOAL_RATE
            );
            if (this.humanPowerRate == 0) {
              this.hasAction = false;
            } else {
              this.hasAction = true;
            }

            // 比率入力項目を表示
            this.isRateActive = true;

            // 評価項目タブを表示
            if (this.hasAction) {
              // 行動内容を表示する場合
              this.isActionTabActive = true;
              this.isChallengeTabActive = true;
              this.isTotalTabActive = true;
              this.actionTabNo = 0;
              this.challengeTabNo = 1;
              this.totalTabNo = 2;
            } else {
              // 行動内容を表示しない場合
              this.isActionTabActive = false;
              this.isChallengeTabActive = true;
              this.isTotalTabActive = true;
              this.actionTabNo = 9;
              this.challengeTabNo = 0;
              this.totalTabNo = 1;
            }
            this.tab = 0;

            //---- 初期チェック
            let hasEntryGoal = false;
            if (this.hasAction) {
              // 行動内容の入力チェック
              if (
                response.data[0].ACT_EMT_1_NAME != config.GOAL_EMPTY_STRING ||
                response.data[0].ACT_EMT_2_NAME != config.GOAL_EMPTY_STRING ||
                response.data[0].ACT_EMT_3_NAME != config.GOAL_EMPTY_STRING ||
                response.data[0].ACT_EMT_4_NAME != config.GOAL_EMPTY_STRING ||
                response.data[0].ACT_EMT_5_NAME != config.GOAL_EMPTY_STRING ||
                response.data[0].ACT_EMT_6_NAME != config.GOAL_EMPTY_STRING
              ) {
                hasEntryGoal = true;
              }
            } else {
              // チャレンジ内容の入力チェック
              if (
                response.data[0].CHG_GOAL_1_CONTENT !=
                  config.GOAL_EMPTY_STRING ||
                response.data[0].CHG_GOAL_2_CONTENT !=
                  config.GOAL_EMPTY_STRING ||
                response.data[0].CHG_GOAL_3_CONTENT !=
                  config.GOAL_EMPTY_STRING ||
                response.data[0].CHG_GOAL_4_CONTENT != config.GOAL_EMPTY_STRING
              ) {
                hasEntryGoal = true;
              }
            }
            if (!hasEntryGoal) {
              // 行動目標の評価が何も入力されていないため、メッセージを表示せずに処理終了
              this.$refs.dialog.open(
                'info',
                '目標が設定されていません。\n' +
                  ' 目標設定後に評価作成ボタンを押下してください。'
              );
              return;
            }

            //---- 行動内容チェック
            if (this.hasAction) {
              // タイトル
              let humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
              if (humanPowerTitle == config.GOAL_EMPTY_STRING) {
                this.$refs.dialog.open(
                  'info',
                  this.humanPowerTitle +
                    'のタイトルが更新されていません。\n' +
                    ' タイトルを入力して変更ボタンで更新してください。'
                );
                return;
              }
              // ウェイト
              if (this.humanPowerRate > 0) {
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

                if (this.humanPowerRate != humanPowerTotal) {
                  this.$refs.dialog.open(
                    'info',
                    this.humanPowerTitle +
                      'のウェイト合計が' +
                      this.humanPowerRate +
                      'でありません。\n' +
                      ' ウェイトの合計が' +
                      this.humanPowerRate +
                      'となるように調整してください。'
                  );
                  return;
                }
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
                this.challengeGoalTitle +
                  'のタイトルが更新されていません。\n' +
                  ' タイトルを入力後、タイトル更新ボタンをクリックし、タイトルを更新してください。'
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
                this.challengeGoalTitle +
                  'の凡例が更新されていません。\n' +
                  ' 凡例を入力後、凡例更新ボタンをクリックし、凡例を更新してください。'
              );
              return;
            }
            if (
              response.data[0].CHG_GOAL_1_CONTENT == config.GOAL_EMPTY_STRING
            ) {
              this.$refs.dialog.open(
                'info',
                this.challengeGoalTitle +
                  'の入力が不足しています。\n' +
                  ' ' +
                  this.challengeGoalTitle +
                  'は最大4つ、最小で1つを追加してください。'
              );
              return;
            }
            // ウェイト
            let challengeGoalRate = Number(
              response.data[0].CHALLENGE_GOAL_RATE
            );
            let chgGoal1Weight = Number(response.data[0].CHG_GOAL_1_WEIGHT);
            let chgGoal2Weight = Number(response.data[0].CHG_GOAL_2_WEIGHT);
            let chgGoal3Weight = Number(response.data[0].CHG_GOAL_3_WEIGHT);
            let chgGoal4Weight = Number(response.data[0].CHG_GOAL_4_WEIGHT);

            let challengeGoalTotal =
              chgGoal1Weight + chgGoal2Weight + chgGoal3Weight + chgGoal4Weight;
            if (challengeGoalRate != challengeGoalTotal) {
              this.$refs.dialog.open(
                'info',
                this.challengeGoalTitle +
                  'のウェイト合計が' +
                  challengeGoalRate +
                  'でありません。\n' +
                  ' 各チャレンジ目標のウェイトの合計が' +
                  challengeGoalRate +
                  'となるように調整してください。'
              );
              return;
            }

            //----- 総合目標、他チェック
            // 総合目標タイトル
            let totalGoalTitle1 = response.data[0].TOTAL_GOAL_TITLE_1;
            let totalGoalTitle2 = response.data[0].TOTAL_GOAL_TITLE_2;
            let totalGoalTitle3 = response.data[0].TOTAL_GOAL_TITLE_3;
            if (
              totalGoalTitle1 == config.GOAL_EMPTY_STRING ||
              totalGoalTitle2 == config.GOAL_EMPTY_STRING ||
              totalGoalTitle3 == config.GOAL_EMPTY_STRING
            ) {
              this.$refs.dialog.open(
                'info',
                this.totalTargetTitle +
                  'タイトル1～3のいずれかが更新されていません。\n' +
                  ' タイトルを入力して変更ボタンで更新してください。'
              );
              return;
            }
            // 課題自己タイトル
            let taskSelfTitle1 = response.data[0].TASK_SELF_TITLE_1;
            let taskSelfTitle2 = response.data[0].TASK_SELF_TITLE_2;
            let taskSelfTitle3 = response.data[0].TASK_SELF_TITLE_3;
            if (
              taskSelfTitle1 == config.GOAL_EMPTY_STRING ||
              taskSelfTitle2 == config.GOAL_EMPTY_STRING ||
              taskSelfTitle3 == config.GOAL_EMPTY_STRING
            ) {
              this.$refs.dialog.open(
                'info',
                '課題自己タイトル1～3のいずれかが更新されていません。\n' +
                  ' 課題自己タイトルを入力して変更ボタンで更新してください。'
              );
              return;
            }
            // 課題管理タイトル
            let taskManageTitle1 = response.data[0].TASK_MANAGE_TITLE_1;
            let taskManageTitle2 = response.data[0].TASK_MANAGE_TITLE_2;
            let taskManageTitle3 = response.data[0].TASK_MANAGE_TITLE_3;
            if (
              taskManageTitle1 == config.GOAL_EMPTY_STRING ||
              taskManageTitle2 == config.GOAL_EMPTY_STRING ||
              taskManageTitle3 == config.GOAL_EMPTY_STRING
            ) {
              this.$refs.dialog.open(
                'info',
                '課題管理タイトル1～3のいずれかが更新されていません。\n' +
                  ' 課題管理タイトルを入力して変更ボタンで更新してください。'
              );
              return;
            }

            // 削除フラグOFF
            this.isDelete = false;

            // 確認ダイアログ表示
            this.confirmMessage =
              '部署：[' +
              this.departmentName.label +
              ']、優先順位：[' +
              this.userRank.label +
              '] の評価情報を作成しますか？';
            this.$refs.confirm.open();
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
      this.loading = false;
    },
    delete_evaluation_confirm() {
      this.isChangeRate = false;

      var departmentName = this.departmentName.value;
      var userRank = this.userRank.value;
      if (!departmentName || !userRank) {
        this.$refs.dialog.open(
          'info',
          '部署もしくは優先順位が選択されていません。\n' +
            ' 部署と優先順位を選択してください。'
        );
        return;
      }

      // 年度情報再取得
      this.getPeriod();

      // 削除フラグON
      this.isDelete = true;

      // 確認ダイアログ表示
      this.confirmMessage =
        '部署：[' +
        this.departmentName.label +
        ']、優先順位：[' +
        this.userRank.label +
        '] の評価情報を削除しますか？\n' +
        ' ※年度、部署、優先順位に該当するスタッフ様の全ての評価情報を削除します。';
      this.$refs.confirm.open();

      this.loading = false;
    },
    editGoalInfo() {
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

      // 年度状態チェック
      if (
        this.periodStatus != config.PERIOD_STATUS_BEFORE_GOAL &&
        this.periodStatus != config.PERIOD_STATUS_MAKE_GOAL
      ) {
        // 年度の状態が「0:目標設定未確定(目標作成前)、1:目標作成」以外の場合は処理終了
        this.$refs.dialog.open(
          'info',
          '[' +
            this.periodName +
            '] の人事考課が開始されましたので、\n' +
            ' 目標・評価情報等の編集は行えません。'
        );

        // 目標情報非表示
        this.isActionTabActive = false;
        this.isChallengeTabActive = false;
        this.isTotalTabActive = false;

        return;
      }
      if (this.isChangeRate) {
        // 比率変更処理
        this.changeRateInfoRequest();
      } else {
        if (!this.isDelete) {
          // 評価作成処理
          this.createEvaluationInfoRequest();
        } else {
          // 評価削除処理
          this.deleteEvaluationInfoRequest();
        }
      }
    },
    deleteEvaluationInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      //----- 目標作成状態チェック
      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/Organization/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          let userMakeStatus = response.data[0].GOAL_MAKE_STATUS;
          if (userMakeStatus == config.EXEC_RUN) {
            // ローディング画像終了
            this.loading = false;

            // 1:実行中の場合は処理終了
            this.$refs.dialog.open('info', message.MSG_BULK_PROGRAM_RUNNING);
            return;
          } else {
            //----- 評価データ一括削除リクエストPOST
            this.loading = true;

            axios
              .post(
                config.CONNECT_EVALUATIONS_URL +
                  '/Evaluations/manages/evaluation/delete',
                {
                  SESSION_ID: userInfo.SESSION_ID,
                  SESSION_USER_ID: userInfo.USER_ID,

                  ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
                  PERIOD_ID: this.periodIdDbUse,
                  DEPARTMENT_KEY: this.departmentName.value,
                  USER_RANK: this.userRank.value,
                }
              )
              .then((response) => {
                // ローディング画像終了
                this.loading = false;

                let msgStr = '';
                if (response.status == 200) {
                  msgStr = message.MSG_INFO_BULK_DELETE_EVALUATION_COMPLETE;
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
              });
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
    createEvaluationInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();
      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 目標作成状態チェック
      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/Organization/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          let userMakeStatus = response.data[0].GOAL_MAKE_STATUS;
          if (userMakeStatus == config.EXEC_RUN) {
            // ローディング画像終了
            this.loading = false;

            // 1:実行中の場合は処理終了
            this.$refs.dialog.open('info', message.MSG_BULK_PROGRAM_RUNNING);
            return;
          } else {
            //----- 評価データ一括登録リクエストPOST
            this.loading = true;
            axios
              .post(
                config.CONNECT_EVALUATIONS_URL +
                  '/Evaluations/manages/evaluation/entry',
                {
                  SESSION_ID: userInfo.SESSION_ID,
                  SESSION_USER_ID: userInfo.USER_ID,

                  ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
                  PERIOD_ID: this.periodIdDbUse,
                  DEPARTMENT_KEY: this.departmentName.value,
                  USER_RANK: this.userRank.value,
                  UPDATED_AT: this.updateAt,
                }
              )
              .then((response) => {
                // ローディング画像終了
                this.loading = false;

                let msgStr = '';
                if (response.status == 200) {
                  msgStr = message.MSG_INFO_BULK_ENTRY_EVALUATION_COMPLETE;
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
              });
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
    changeRateInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();
      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');
      // 目標ID
      if (!this.goalId) {
        this.goalId =
          this.periodIdDbUse + this.departmentName.value + this.userRank.value;
      }
      // タブを一時的に非表示
      this.isActionTabActive = false;
      this.isChallengeTabActive = false;
      this.isTotalTabActive = false;

      //----- 目標比率更新リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/goal/rate/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            HUMAN_POWER_RATE: this.humanPowerRate,
            CHALLENGE_GOAL_RATE: this.challengeGoalRate,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
            this.challengeGoalRate = Number(
              response.data[0].CHALLENGE_GOAL_RATE
            );

            if (this.humanPowerRate == 0) {
              this.hasAction = false;
            } else {
              this.hasAction = true;
            }

            // 評価項目タブを表示
            if (this.hasAction) {
              // 行動内容を表示する場合
              this.isActionTabActive = true;
              this.isChallengeTabActive = true;
              this.isTotalTabActive = true;
              this.actionTabNo = 0;
              this.challengeTabNo = 1;
              this.totalTabNo = 2;
            } else {
              // 行動内容を表示しない場合
              this.isActionTabActive = false;
              this.isChallengeTabActive = true;
              this.isTotalTabActive = true;
              this.actionTabNo = 9;
              this.challengeTabNo = 0;
              this.totalTabNo = 1;
            }
            this.tab = 0;

            msgStr = '比率情報の更新が成功しました。';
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
        });
    },
    async editGoalInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 目標ID作成
      this.goalId =
        this.periodIdDbUse + this.departmentName.value + this.userRank.value;
      // 共通
      this.createdAt = moment().format('YYYYMMDDHHmmss');
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 目標情報登録リクエストPOST
      await axios
        .post(
          config.CONNECT_EVALUATIONS_URL + '/Evaluations/manages/goal/entry',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
            PERIOD_ID: this.periodIdDbUse,
            PERIOD_NAME: this.periodName,
            DEPARTMENT_KEY: this.departmentName.value,
            DEPARTMENT_NAME: this.departmentName.label,
            USER_RANK: this.userRank.value,
            GOAL_STATUS: config.GORL_DATA_MAKING,

            TOTAL_GOAL_TITLE_1: this.totalGoalTitle1,
            TOTAL_GOAL_TITLE_2: this.totalGoalTitle2,
            TOTAL_GOAL_TITLE_3: this.totalGoalTitle3,
            HUMAN_POWER_TITLE: this.humanPowerTitle,
            CHALLENGE_GOAL_TITLE: this.challengeGoalTitle,
            TOTAL_TARGET_TITLE: this.totalTargetTitle,
            COMMENT_TITLE: this.commentTitle,
            LAST_CONFIRM_TITLE: this.lastConfirmTitle,

            CHALLENGE_GOAL_GUIDE: config.GOAL_EMPTY_STRING,
            TASK_SELF_TITLE_1: this.taskSelfTitle1,
            TASK_SELF_TITLE_2: this.taskSelfTitle2,
            TASK_SELF_TITLE_3: this.taskSelfTitle3,
            TASK_MANAGE_TITLE_1: this.taskManageTitle1,
            TASK_MANAGE_TITLE_2: this.taskManageTitle2,
            TASK_MANAGE_TITLE_3: this.taskManageTitle3,

            HUMAN_POWER_RATE: '50',
            CHALLENGE_GOAL_RATE: '50',

            ACT_EMT_1_ID: config.GOAL_EMPTY_STRING,
            ACT_EMT_1_NAME: config.GOAL_EMPTY_STRING,
            ACT_EMT_1_CONTENT1: config.GOAL_EMPTY_STRING,
            ACT_EMT_1_CONTENT2: config.GOAL_EMPTY_STRING,
            ACT_EMT_1_WEIGHT1: '0',
            ACT_EMT_1_WEIGHT2: '0',

            ACT_EMT_2_ID: config.GOAL_EMPTY_STRING,
            ACT_EMT_2_NAME: config.GOAL_EMPTY_STRING,
            ACT_EMT_2_CONTENT1: config.GOAL_EMPTY_STRING,
            ACT_EMT_2_CONTENT2: config.GOAL_EMPTY_STRING,
            ACT_EMT_2_WEIGHT1: '0',
            ACT_EMT_2_WEIGHT2: '0',

            ACT_EMT_3_ID: config.GOAL_EMPTY_STRING,
            ACT_EMT_3_NAME: config.GOAL_EMPTY_STRING,
            ACT_EMT_3_CONTENT1: config.GOAL_EMPTY_STRING,
            ACT_EMT_3_CONTENT2: config.GOAL_EMPTY_STRING,
            ACT_EMT_3_WEIGHT1: '0',
            ACT_EMT_3_WEIGHT2: '0',

            ACT_EMT_4_ID: config.GOAL_EMPTY_STRING,
            ACT_EMT_4_NAME: config.GOAL_EMPTY_STRING,
            ACT_EMT_4_CONTENT1: config.GOAL_EMPTY_STRING,
            ACT_EMT_4_CONTENT2: config.GOAL_EMPTY_STRING,
            ACT_EMT_4_WEIGHT1: '0',
            ACT_EMT_4_WEIGHT2: '0',

            ACT_EMT_5_ID: config.GOAL_EMPTY_STRING,
            ACT_EMT_5_NAME: config.GOAL_EMPTY_STRING,
            ACT_EMT_5_CONTENT1: config.GOAL_EMPTY_STRING,
            ACT_EMT_5_CONTENT2: config.GOAL_EMPTY_STRING,
            ACT_EMT_5_WEIGHT1: '0',
            ACT_EMT_5_WEIGHT2: '0',

            ACT_EMT_6_ID: config.GOAL_EMPTY_STRING,
            ACT_EMT_6_NAME: config.GOAL_EMPTY_STRING,
            ACT_EMT_6_CONTENT1: config.GOAL_EMPTY_STRING,
            ACT_EMT_6_CONTENT2: config.GOAL_EMPTY_STRING,
            ACT_EMT_6_WEIGHT1: '0',
            ACT_EMT_6_WEIGHT2: '0',

            ACT_EMT_GOAL_VAL: this.actEmtGoalVal,

            CHG_GOAL_1_CONTENT: config.GOAL_EMPTY_STRING,
            CHG_GOAL_1_GOAL_VAL: '0',
            CHG_GOAL_1_WEIGHT: '0',
            CHG_GOAL_2_CONTENT: config.GOAL_EMPTY_STRING,
            CHG_GOAL_2_GOAL_VAL: '0',
            CHG_GOAL_2_WEIGHT: '0',
            CHG_GOAL_3_CONTENT: config.GOAL_EMPTY_STRING,
            CHG_GOAL_3_GOAL_VAL: '0',
            CHG_GOAL_3_WEIGHT: '0',
            CHG_GOAL_4_CONTENT: config.GOAL_EMPTY_STRING,
            CHG_GOAL_4_GOAL_VAL: '0',
            CHG_GOAL_4_WEIGHT: '0',

            CREATED_AT: this.createdAt,
            UPDATED_AT: this.updateAt,

            IS_EDIT: this.isEdit,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;
          if (response.status == 200) {
            if (Object.keys(response.data).length === 0) {
              var errMessage = '';
              if (this.isEdit) {
                // 編集モード
                errMessage =
                  '部署：[' +
                  this.departmentName.label +
                  ']、優先順位：[' +
                  this.userRank.label +
                  '] のスタッフ様が存在しないため、\n' +
                  ' チャレンジ目標等を表示できません。';
              } else {
                // 参照モード
                errMessage =
                  '部署：[' +
                  this.departmentName.label +
                  ']、優先順位：[' +
                  this.userRank.label +
                  '] の目標データが存在しないため、\n' +
                  ' チャレンジ目標等を表示できません。';
              }
              this.$refs.dialog.open('info', errMessage);
              return;
            }

            // 参照モード
            if (!this.isEdit) {
              if (
                response.data[0].CHG_GOAL_1_CONTENT == config.GOAL_EMPTY_STRING
              ) {
                // [チャレンジ目標1_目標]が未入力の場合、目標未作成と判断し、目標表示処理を中断
                this.$refs.dialog.open(
                  'info',
                  '部署：[' +
                    this.departmentName.label +
                    ']、優先順位：[' +
                    this.userRank.label +
                    '] の目標データが存在しないため、\n' +
                    ' チャレンジ目標等を表示できません。'
                );
                return;
              }
            }

            this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
            this.challengeGoalRate = Number(
              response.data[0].CHALLENGE_GOAL_RATE
            );

            if (this.humanPowerRate == 0) {
              this.hasAction = false;
            } else {
              this.hasAction = true;
            }

            // 比率入力項目を表示
            this.isRateActive = true;

            // タブのタイトル設定
            this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
            this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
            this.totalTargetTitle = response.data[0].TOTAL_TARGET_TITLE;
            this.commentTitle = response.data[0].COMMENT_TITLE;
            this.lastConfirmTitle = response.data[0].LAST_CONFIRM_TITLE;

            // 評価項目タブを表示
            if (this.hasAction) {
              // 行動内容を表示する場合
              this.isActionTabActive = true;
              this.isChallengeTabActive = true;
              this.isTotalTabActive = true;
              this.actionTabNo = 0;
              this.challengeTabNo = 1;
              this.totalTabNo = 2;
            } else {
              // 行動内容を表示しない場合
              this.isActionTabActive = false;
              this.isChallengeTabActive = true;
              this.isTotalTabActive = true;
              this.actionTabNo = 9;
              this.challengeTabNo = 0;
              this.totalTabNo = 1;
            }
            this.tab = 0;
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

    async getPeriod() {
      this.loading = true;
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/primary/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.periodIdDbUse
        )
        .then((response) => {
          // 年度データ取得
          for (let i = 0; i < response.data.length; i++) {
            this.periodName = response.data[i].PERIOD_NAME;
            this.periodStatus = response.data[i].PERIOD_STATUS;
            this.goalInterval = response.data[i].GOAL_INTERVAL;

            // 評価記号ポイント設定
            this.symbolPoint1 = 0;
            this.symbolPoint2 = 0;
            this.symbolPoint3 = 0;
            this.symbolPoint4 = 0;
            this.symbolPoint5 = 0;

            if (response.data[i].SYMBOL_EXPIRATION_1 == config.USE_IN) {
              this.symbolPoint1 = Number(response.data[i].SYMBOL_POINT_1);
            }
            if (response.data[i].SYMBOL_EXPIRATION_2 == config.USE_IN) {
              this.symbolPoint2 = Number(response.data[i].SYMBOL_POINT_2);
            }
            if (response.data[i].SYMBOL_EXPIRATION_3 == config.USE_IN) {
              this.symbolPoint3 = Number(response.data[i].SYMBOL_POINT_3);
            }
            if (response.data[i].SYMBOL_EXPIRATION_4 == config.USE_IN) {
              this.symbolPoint4 = Number(response.data[i].SYMBOL_POINT_4);
            }
            if (response.data[i].SYMBOL_EXPIRATION_5 == config.USE_IN) {
              this.symbolPoint5 = Number(response.data[i].SYMBOL_POINT_5);
            }

            // 最も高い評価記号ポイントを設定
            var maxSymbolPoint = this.symbolPoint5;
            if (this.symbolPoint1 > maxSymbolPoint) {
              maxSymbolPoint = this.symbolPoint1;
            }
            if (this.symbolPoint2 > maxSymbolPoint) {
              maxSymbolPoint = this.symbolPoint2;
            }
            if (this.symbolPoint3 > maxSymbolPoint) {
              maxSymbolPoint = this.symbolPoint3;
            }
            if (this.symbolPoint4 > maxSymbolPoint) {
              maxSymbolPoint = this.symbolPoint4;
            }

            var evalNum = makeEvalNum(
              response.data[i].PERIOD_START_DATE,
              response.data[i].PERIOD_END_DATE,
              Number(response.data[i].GOAL_INTERVAL)
            );

            // 行動要素目標値を算出
            this.actEmtGoalVal = maxSymbolPoint * evalNum;

            if (
              this.periodStatus == config.PERIOD_STATUS_BEFORE_GOAL ||
              this.periodStatus == config.PERIOD_STATUS_MAKE_GOAL
            ) {
              // 目標作成前、目標作成の場合のみ編集可能
              this.isEdit = true;
            } else {
              this.isEdit = false;
            }

            if (!this.isRateActive) {
              // 初回表示のみタブ設定
              this.hasAction = true;
              this.actionTabNo = 0;
              this.challengeTabNo = 1;
              this.totalTabNo = 2;
            }
          }
          this.loading = false;
          // 組織情報取得
          //this.get_organization();
        })
        .catch((error) => {
          this.loading = false;
          let errStr = '';
          if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM + error;
            this.$refs.dialog.open('error', errStr);
          }
        });
    },
    async get_organization() {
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
          config.CONNECT_URL +
            '/Encouragements/manage/organization/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          this.loading = false;

          // 組織データ取得
          const items = response.data[0];
          this.totalGoalTitle1 = items.TOTAL_GOAL_TITLE_1;
          this.totalGoalTitle2 = items.TOTAL_GOAL_TITLE_2;
          this.totalGoalTitle3 = items.TOTAL_GOAL_TITLE_3;
          this.humanPowerTitle = items.HUMAN_POWER_TITLE;
          this.challengeGoalTitle = items.CHALLENGE_GOAL_TITLE;
          this.totalTargetTitle = items.TOTAL_TARGET_TITLE;
          this.commentTitle = items.COMMENT_TITLE;
          this.lastConfirmTitle = items.LAST_CONFIRM_TITLE;

          this.taskSelfTitle1 = items.TASK_SELF_TITLE_1;
          this.taskSelfTitle2 = items.TASK_SELF_TITLE_2;
          this.taskSelfTitle3 = items.TASK_SELF_TITLE_3;
          this.taskManageTitle1 = items.TASK_MANAGE_TITLE_1;
          this.taskManageTitle2 = items.TASK_MANAGE_TITLE_2;
          this.taskManageTitle3 = items.TASK_MANAGE_TITLE_3;

          this.userRankName1 = items.USER_RANK_NAME_1;
          this.userRankName2 = items.USER_RANK_NAME_2;
          this.userRankName3 = items.USER_RANK_NAME_3;
          this.userRankName4 = items.USER_RANK_NAME_4;
          this.userRankName5 = items.USER_RANK_NAME_5;

          // 優先順位取得
          //this.get_userRank();
          // 部署情報取得
          //this.get_department();
        })
        .catch((error) => {
          let errStr = '';
          if (error.response.status == 404) {
            errStr = message.MSG_INFO_ORGANIZATION_NOT_FOUND;
            this.$refs.dialog.open('info', errStr);
          } else if (error.response.status == 400) {
            errStr = message.MSG_ERROR_SESSION + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM + error;
            this.$refs.dialog.open('error', errStr);
          }
          this.loading = false;
        })
        .finally(() => {
          this.loading = false;
        });
    },
    async get_userRank() {
      if (this.userInfo) {
        this.expiration = this.userInfo.ORGANIZATION_EXPIRATION;
      }
      if (this.expiration == config.EXPIRATION_PURASUNOKI) {
        // プラスの氣
        this.isJinji = false;
      } else {
        // 人事考課
        this.isJinji = true;
      }

      // ローディング画像表示
      this.loading = true;

      // M
      if (
        this.userInfo.USER_RANK == config.USER_RANK_TOP ||
        this.userInfo.USER_RANK == config.USER_RANK_SYSOP
      ) {
        var itemM = {
          label: this.userInfo.USER_RANK_NAME_2,
          value: config.USER_RANK_M,
        };
        this.userRankItems.push(itemM);
      }

      // S
      if (
        this.userInfo.USER_RANK == config.USER_RANK_TOP ||
        this.userInfo.USER_RANK == config.USER_RANK_SYSOP ||
        this.userInfo.USER_RANK == config.USER_RANK_M
      ) {
        var itemS = {
          label: this.userInfo.USER_RANK_NAME_3,
          value: config.USER_RANK_S,
        };
        this.userRankItems.push(itemS);
      }

      // J
      if (
        this.userInfo.USER_RANK == config.USER_RANK_TOP ||
        this.userInfo.USER_RANK == config.USER_RANK_SYSOP ||
        this.userInfo.USER_RANK == config.USER_RANK_M ||
        this.userInfo.USER_RANK == config.USER_RANK_S
      ) {
        var itemJ = {
          label: this.userInfo.USER_RANK_NAME_4,
          value: config.USER_RANK_J,
        };
        this.userRankItems.push(itemJ);
      }

      // E
      if (
        this.userInfo.USER_RANK == config.USER_RANK_TOP ||
        this.userInfo.USER_RANK == config.USER_RANK_SYSOP ||
        this.userInfo.USER_RANK == config.USER_RANK_M ||
        this.userInfo.USER_RANK == config.USER_RANK_S ||
        this.userInfo.USER_RANK == config.USER_RANK_J
      ) {
        var itemE = {
          label: this.userInfo.USER_RANK_NAME_5,
          value: config.USER_RANK_E,
        };
        this.userRankItems.push(itemE);
      }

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
          vm.items = response.data;
          for (let i = 0; i < vm.items.length; i++) {
            var item = {
              label: vm.items[i].DEPARTMENT_NAME,
              value: vm.items[i].DEPARTMENT_KEY,
            };
            this.departmentItems.push(item);
          }
          /*
          if (!this.isEdit) {
            // 編集不可の場合、目標ユーザーデータを取得
            this.getEvaluation();
          }
          */
          this.loading = false;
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
          this.loading = false;
        });
    },
    async getEvaluation() {
      this.loading = true;
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/evaluation/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.periodIdDbUse
        )
        .then((response) => {
          // 目標ユーザーデータ取得
          const items = response.data;
          this.departmentItemsUserData = [];
          this.userRankItemsUserData = [];

          for (var i = 0; i < items.length; i++) {
            //----- 部署情報の設定
            if (
              this.departmentItemsUserData.find(
                ({ DEPARTMENT_KEY }) =>
                  DEPARTMENT_KEY == items[i].DEPARTMENT_KEY
              ) == undefined
            ) {
              // 部署情報が追加されていない場合のみ追加
              var itemBusyoData = {
                DEPARTMENT_NAME: items[i].DEPARTMENT_NAME,
                DEPARTMENT_KEY: items[i].DEPARTMENT_KEY,
              };
              this.departmentItemsUserData.push(itemBusyoData);
            }

            //----- ユーザーランク情報の設定
            if (
              this.userRankItemsUserData.find(
                ({ USER_RANK }) => USER_RANK == items[i].USER_RANK
              ) == undefined
            ) {
              // 部署情報が追加されていない場合のみ追加
              var itemRankData = {
                USER_RANK: items[i].USER_RANK,
              };
              this.userRankItemsUserData.push(itemRankData);
            }
          }
          //----- 部署情報リストの精査
          for (var bu_j = 0; bu_j < this.departmentItemsTemp.length; bu_j++) {
            var existDepartmentFlg = false;
            for (
              var bu_k = 0;
              bu_k < this.departmentItemsUserData.length;
              bu_k++
            ) {
              if (
                this.departmentItemsTemp[bu_j].value ==
                this.departmentItemsUserData[bu_k].DEPARTMENT_KEY
              ) {
                existDepartmentFlg = true;
                break;
              }
            }
            if (existDepartmentFlg) {
              // 目標ユーザーデータの部署情報に存在する場合、リストに追加
              var itemBusyo = {
                label: this.departmentItemsTemp[bu_j].label,
                value: this.departmentItemsTemp[bu_j].value,
              };
              this.departmentItems.push(itemBusyo);
            }
          }

          //----- ユーザーランクリストの精査
          for (
            var rank_j = 0;
            rank_j < this.userRankItemsTemp.length;
            rank_j++
          ) {
            var existRankFlg = false;
            for (
              var rank_k = 0;
              rank_k < this.userRankItemsUserData.length;
              rank_k++
            ) {
              if (
                this.userRankItemsTemp[rank_j].value ==
                this.userRankItemsUserData[rank_k].USER_RANK
              ) {
                existRankFlg = true;
                break;
              }
            }
            if (existRankFlg) {
              // 目標ユーザーデータのユーザーランクに存在する場合、リストに追加
              var itemRank = {
                label: this.userRankItemsTemp[rank_j].label,
                value: this.userRankItemsTemp[rank_j].value,
              };
              this.userRankItems.push(itemRank);
            }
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
        })
        .finally(() => {
          // ローディング画像終了
          this.loading = false;
        });
    },
  },
};
</script>
