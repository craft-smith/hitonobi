<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ humanPowerTitle }}</template>
    </PageHeader>

    <v-row>
      <v-col cols="3" class="pt-0 pb-0 pl-3 pr-2">
        <FormInputComponent
          label="タイトル"
          type="string"
          v-model="humanPowerTitle"
          rules="required"
          v-bind:disabled="!isEdit"
        />
      </v-col>
      <v-col cols="9" class="pt-4 pb-0 pl-0 pr-0">
        <p>
          <span style="margin-right: 15px">ウェイト合計</span>&nbsp;
          <strong style="color: red">{{ totalWeight }}</strong
          >&nbsp;／&nbsp;
          <strong>{{ currentWeight }}</strong>
          <span v-if="totalWeight != currentWeight" style="margin-left: 20px"
            ><strong style="color: red"
              >※合計点数が一致していません。</strong
            ></span
          >
          <span v-if="totalWeight == currentWeight" style="margin-left: 20px"
            ><strong style="color: blue"
              >※合計点数が一致しています。</strong
            ></span
          >
        </p>
      </v-col>
    </v-row>
    <v-row>
      <v-col
        v-if="humanPowerTitle != humanPowerTitleInit"
        cols="3"
        xs="4"
        class="pt-0 pb-3 pl-3 pr-0"
      >
        <Button v-if="isEdit" @click="change_confirm()" color="primary"
          >タイトル更新</Button
        >
      </v-col>
      <v-col cols="2" xs="4" class="pt-0 pb-3 pl-3 pr-0">
        <Button v-if="isEdit" @click="edit()" color="info">新規追加</Button>
      </v-col>
      <v-col cols="2" xs="4" class="pt-0 pb-3 pl-3 pr-0">
        <Button v-if="isEdit" @click="copy_confirm()" color="primary"
          >コピー</Button
        >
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
          no-data-text="行動内容は見つかりませんでした。新規追加ボタンより行動内容を設定してください。"
        >
          <template v-slot:[`item.ACT_EMT_CONTENT`]="{ item }">
            <p
              style="padding: 16px 5px 0px 0px"
              v-html="item.ACT_EMT_CONTENT"
            ></p>
          </template>
          <template
            #[`group.header`]="{ group, items, headers, toggle, isOpen }"
          >
            <td colspan="2">
              <v-btn @click="toggle" x-small icon :ref="group">
                <v-icon v-if="isOpen">mdi-minus</v-icon>
                <v-icon v-else>mdi-plus</v-icon>
              </v-btn>
              {{ group }}
            </td>
            <td align="right">{{ getTotal(items) }}</td>
            <td :colspan="headers.length"></td>
          </template>
        </v-data-table>
      </v-col>
    </v-row>

    <ConfirmDialog
      ref="confirm"
      :title="humanPowerTitleMsg"
      :message="confirmMessage"
      buttonMessage="OK"
      @confirm="changeGoalInfo"
    >
    </ConfirmDialog>
    <DialogMessage ref="dialog" />

    <ActionDetailEdit ref="edit" @edit="editGoalInfo" @closeEdit="closeEdit" />
  </div>
</template>

<script>
import ActionDetailEdit from './ActionDetailEdit.vue';
import message from '../../../message.js';
import axios from 'axios';
import config from '../../../const.js';
import moment from 'moment';
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import { getSessionStorageItem } from '../../../common.js';

export default {
  components: {
    ActionDetailEdit,
    ConfirmDialog,
  },
  props: {
    periodId: {
      type: String,
      required: true,
    },
    departmentKey: {
      type: String,
      required: true,
    },
    userRank: {
      type: String,
      required: true,
    },
    periodStatus: {
      type: String,
      required: true,
    },
  },
  data() {
    return {
      loading: false,
      confirm: false,
      totalWeight: 0,
      currentWeight: 0,
      humanPowerTitleMsg: null,
      humanPowerTitle: null,
      humanPowerTitleInit: null,
      confirmMessage: null,
      goalId: '',
      isEdit: true,
      isCopy: false,

      // 目標情報の他更新項目
      periodName: '',
      departmentName: '',
      goalStatus: '',
      totalGoalTitle1: config.GOAL_EMPTY_STRING,
      totalGoalTitle2: config.GOAL_EMPTY_STRING,
      totalGoalTitle3: config.GOAL_EMPTY_STRING,
      challengeGoalTitle: config.GOAL_EMPTY_STRING,
      totalTargetTitle: config.GOAL_EMPTY_STRING,
      commentTitle: config.GOAL_EMPTY_STRING,
      lastConfirmTitle: config.GOAL_EMPTY_STRING,
      challengeGoalGuide: config.GOAL_EMPTY_STRING,
      taskSelfTitle1: config.GOAL_EMPTY_STRING,
      taskSelfTitle2: config.GOAL_EMPTY_STRING,
      taskSelfTitle3: config.GOAL_EMPTY_STRING,
      taskManageTitle1: config.GOAL_EMPTY_STRING,
      taskManageTitle2: config.GOAL_EMPTY_STRING,
      taskManageTitle3: config.GOAL_EMPTY_STRING,
      challengeGoalRate: 0,
      actEmtGoalVal: 0,
      chgGoal1Content: config.GOAL_EMPTY_STRING,
      chgGoal1GoalVal: 0,
      chgGoal1GoalWeight: 0,
      chgGoal2Content: config.GOAL_EMPTY_STRING,
      chgGoal2GoalVal: 0,
      chgGoal2GoalWeight: 0,
      chgGoal3Content: config.GOAL_EMPTY_STRING,
      chgGoal3GoalVal: 0,
      chgGoal3GoalWeight: 0,
      chgGoal4Content: config.GOAL_EMPTY_STRING,
      chgGoal4GoalVal: 0,
      chgGoal4GoalWeight: 0,
      updateAt: '',
      createdAt: '',

      // 行動要素更新項目
      actEmt1Id: config.GOAL_EMPTY_STRING,
      actEmt1Name: config.GOAL_EMPTY_STRING,
      actEmt1Content1: config.GOAL_EMPTY_STRING,
      actEmt1Content2: config.GOAL_EMPTY_STRING,
      actEmt1Weight1: '0',
      actEmt1Weight2: '0',

      actEmt2Id: config.GOAL_EMPTY_STRING,
      actEmt2Name: config.GOAL_EMPTY_STRING,
      actEmt2Content1: config.GOAL_EMPTY_STRING,
      actEmt2Content2: config.GOAL_EMPTY_STRING,
      actEmt2Weight1: '0',
      actEmt2Weight2: '0',

      actEmt3Id: config.GOAL_EMPTY_STRING,
      actEmt3Name: config.GOAL_EMPTY_STRING,
      actEmt3Content1: config.GOAL_EMPTY_STRING,
      actEmt3Content2: config.GOAL_EMPTY_STRING,
      actEmt3Weight1: '0',
      actEmt3Weight2: '0',

      actEmt4Id: config.GOAL_EMPTY_STRING,
      actEmt4Name: config.GOAL_EMPTY_STRING,
      actEmt4Content1: config.GOAL_EMPTY_STRING,
      actEmt4Content2: config.GOAL_EMPTY_STRING,
      actEmt4Weight1: '0',
      actEmt4Weight2: '0',

      actEmt5Id: config.GOAL_EMPTY_STRING,
      actEmt5Name: config.GOAL_EMPTY_STRING,
      actEmt5Content1: config.GOAL_EMPTY_STRING,
      actEmt5Content2: config.GOAL_EMPTY_STRING,
      actEmt5Weight1: '0',
      actEmt5Weight2: '0',

      actEmt6Id: config.GOAL_EMPTY_STRING,
      actEmt6Name: config.GOAL_EMPTY_STRING,
      actEmt6Content1: config.GOAL_EMPTY_STRING,
      actEmt6Content2: config.GOAL_EMPTY_STRING,
      actEmt6Weight1: '0',
      actEmt6Weight2: '0',

      userInfo: {},
      items: [],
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
          width: '80%',
        },
        {
          text: 'ウェイト',
          align: 'right',
          value: 'ACT_EMT_WEIGHT',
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

    this.getGoalItems();

    // 活性・非活性制御
    if (
      this.periodStatus == config.PERIOD_STATUS_BEFORE_GOAL ||
      this.periodStatus == config.PERIOD_STATUS_MAKE_GOAL
    ) {
      // 年度の状態が「0:目標設定未確定(目標作成前)、1:目標作成」の場合に活性
      this.isEdit = true;
    } else {
      this.isEdit = false;
    }
  },
  methods: {
    toggle() {
      this.isOpen = !this.isOpen;
    },
    editGoalInfo() {
      // 目標情報取得
      this.getGoalItems();
    },
    copy_confirm() {
      this.isCopy = false;
      // タイトル
      if (!this.humanPowerTitle) {
        this.$refs.dialog.open(
          'info',
          'タイトルが未入力です。\n' +
            ' タイトルを入力後、コピーボタンをクリックしてください。'
        );
        return;
      }
      // ウェイト
      if (this.totalWeight != this.currentWeight) {
        this.$refs.dialog.open(
          'info',
          '合計点数が一致していません。\n' +
            ' 合計点数を一致させた後、コピーボタンをクリックしてください。'
        );
        return;
      }
      this.isCopy = true;
      // 確認ダイアログ表示
      this.confirmMessage =
        '部署：[ ' +
        this.departmentName +
        ' ] の' +
        this.humanPowerTitle +
        '情報を他優先順位にコピーしますか？\n' +
        ' ※他優先順位の目標データが存在する場合は、上書き更新を実施しません。';
      this.$refs.confirm.open();
    },
    change_confirm() {
      this.isCopy = false;
      // タイトル
      if (!this.humanPowerTitle) {
        this.$refs.dialog.open(
          'info',
          'タイトルが未入力です。タイトルを入力してください。'
        );
        return;
      }
      // 確認ダイアログ表示
      this.confirmMessage = this.humanPowerTitle + 'の情報を更新しますか？';
      this.$refs.confirm.open();
    },
    changeGoalInfo() {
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
      if (this.isCopy) {
        // コピー処理
        this.copyActionInfoRequest();
      } else {
        // 行動内容その他情報更新
        this.changeActionOtherInfoRequest();
      }
    },
    async copyActionInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();
      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 目標情報コピーリクエストPOST
      await axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/goal/action/copy',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
            PERIOD_ID: this.periodId,
            PERIOD_NAME: this.periodName,
            DEPARTMENT_KEY: this.departmentKey,
            DEPARTMENT_NAME: this.departmentName,
            USER_RANK: this.userRank,
            GOAL_STATUS: this.goalStatus,

            TOTAL_GOAL_TITLE_1: this.totalGoalTitle1,
            TOTAL_GOAL_TITLE_2: this.totalGoalTitle2,
            TOTAL_GOAL_TITLE_3: this.totalGoalTitle3,
            HUMAN_POWER_TITLE: this.humanPowerTitle,
            CHALLENGE_GOAL_TITLE: this.challengeGoalTitle,
            TOTAL_TARGET_TITLE: this.totalTargetTitle,
            COMMENT_TITLE: this.commentTitle,
            LAST_CONFIRM_TITLE: this.lastConfirmTitle,

            CHALLENGE_GOAL_GUIDE: this.challengeGoalGuide,
            TASK_SELF_TITLE_1: this.taskSelfTitle1,
            TASK_SELF_TITLE_2: this.taskSelfTitle2,
            TASK_SELF_TITLE_3: this.taskSelfTitle3,
            TASK_MANAGE_TITLE_1: this.taskManageTitle1,
            TASK_MANAGE_TITLE_2: this.taskManageTitle2,
            TASK_MANAGE_TITLE_3: this.taskManageTitle3,

            HUMAN_POWER_RATE: this.currentWeight,
            CHALLENGE_GOAL_RATE: this.challengeGoalRate,

            ACT_EMT_1_ID: this.actEmt1Id,
            ACT_EMT_1_NAME: this.actEmt1Name,
            ACT_EMT_1_CONTENT1: this.actEmt1Content1,
            ACT_EMT_1_CONTENT2: this.actEmt1Content2,
            ACT_EMT_1_WEIGHT1: this.actEmt1Weight1,
            ACT_EMT_1_WEIGHT2: this.actEmt1Weight2,
            ACT_EMT_2_ID: this.actEmt2Id,
            ACT_EMT_2_NAME: this.actEmt2Name,
            ACT_EMT_2_CONTENT1: this.actEmt2Content1,
            ACT_EMT_2_CONTENT2: this.actEmt2Content2,
            ACT_EMT_2_WEIGHT1: this.actEmt2Weight1,
            ACT_EMT_2_WEIGHT2: this.actEmt2Weight2,
            ACT_EMT_3_ID: this.actEmt3Id,
            ACT_EMT_3_NAME: this.actEmt3Name,
            ACT_EMT_3_CONTENT1: this.actEmt3Content1,
            ACT_EMT_3_CONTENT2: this.actEmt3Content2,
            ACT_EMT_3_WEIGHT1: this.actEmt3Weight1,
            ACT_EMT_3_WEIGHT2: this.actEmt3Weight2,
            ACT_EMT_4_ID: this.actEmt4Id,
            ACT_EMT_4_NAME: this.actEmt4Name,
            ACT_EMT_4_CONTENT1: this.actEmt4Content1,
            ACT_EMT_4_CONTENT2: this.actEmt4Content2,
            ACT_EMT_4_WEIGHT1: this.actEmt4Weight1,
            ACT_EMT_4_WEIGHT2: this.actEmt4Weight2,
            ACT_EMT_5_ID: this.actEmt5Id,
            ACT_EMT_5_NAME: this.actEmt5Name,
            ACT_EMT_5_CONTENT1: this.actEmt5Content1,
            ACT_EMT_5_CONTENT2: this.actEmt5Content2,
            ACT_EMT_5_WEIGHT1: this.actEmt5Weight1,
            ACT_EMT_5_WEIGHT2: this.actEmt5Weight2,
            ACT_EMT_6_ID: this.actEmt6Id,
            ACT_EMT_6_NAME: this.actEmt6Name,
            ACT_EMT_6_CONTENT1: this.actEmt6Content1,
            ACT_EMT_6_CONTENT2: this.actEmt6Content2,
            ACT_EMT_6_WEIGHT1: this.actEmt6Weight1,
            ACT_EMT_6_WEIGHT2: this.actEmt6Weight2,

            ACT_EMT_GOAL_VAL: this.actEmtGoalVal,

            CHG_GOAL_1_CONTENT: this.chgGoal1Content,
            CHG_GOAL_1_GOAL_VAL: this.chgGoal1GoalVal,
            CHG_GOAL_1_WEIGHT: this.chgGoal1GoalWeight,
            CHG_GOAL_2_CONTENT: this.chgGoal2Content,
            CHG_GOAL_2_GOAL_VAL: this.chgGoal2GoalVal,
            CHG_GOAL_2_WEIGHT: this.chgGoal2GoalWeight,
            CHG_GOAL_3_CONTENT: this.chgGoal3Content,
            CHG_GOAL_3_GOAL_VAL: this.chgGoal3GoalVal,
            CHG_GOAL_3_WEIGHT: this.chgGoal3GoalWeight,
            CHG_GOAL_4_CONTENT: this.chgGoal4Content,
            CHG_GOAL_4_GOAL_VAL: this.chgGoal4GoalVal,
            CHG_GOAL_4_WEIGHT: this.chgGoal4GoalWeight,

            CREATED_AT: this.createdAt,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            msgStr =
              '部署：[ ' +
              this.departmentName +
              ' ] の' +
              this.humanPowerTitle +
              '情報を他優先順位にコピーしました。';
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
    changeActionOtherInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();
      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 行動内容その他情報更新リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/goal/action/other/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            HUMAN_POWER_TITLE: this.humanPowerTitle,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            this.humanPowerTitleInit = this.humanPowerTitle;
            this.humanPowerTitleMsg =
              this.humanPowerTitle + config.MESSAGE_EDIT;
            msgStr = this.humanPowerTitle + 'の登録が成功しました。';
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
    async getGoalItems() {
      this.loading = true;
      this.goalId = this.periodId + this.departmentKey + this.userRank;

      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/goal/primary/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.goalId
        )
        .then((response) => {
          // 行動要素以外の目標情報設定
          this.periodName = response.data[0].PERIOD_NAME;
          this.departmentName = response.data[0].DEPARTMENT_NAME;
          this.goalStatus = response.data[0].GOAL_STATUS;
          this.totalGoalTitle1 = response.data[0].TOTAL_GOAL_TITLE_1;
          this.totalGoalTitle2 = response.data[0].TOTAL_GOAL_TITLE_2;
          this.totalGoalTitle3 = response.data[0].TOTAL_GOAL_TITLE_3;
          this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          this.totalTargetTitle = response.data[0].TOTAL_TARGET_TITLE;
          this.commentTitle = response.data[0].COMMENT_TITLE;
          this.lastConfirmTitle = response.data[0].LAST_CONFIRM_TITLE;
          this.challengeGoalGuide = response.data[0].CHALLENGE_GOAL_GUIDE;
          this.taskSelfTitle1 = response.data[0].TASK_SELF_TITLE_1;
          this.taskSelfTitle2 = response.data[0].TASK_SELF_TITLE_2;
          this.taskSelfTitle3 = response.data[0].TASK_SELF_TITLE_3;
          this.taskManageTitle1 = response.data[0].TASK_MANAGE_TITLE_1;
          this.taskManageTitle2 = response.data[0].TASK_MANAGE_TITLE_2;
          this.taskManageTitle3 = response.data[0].TASK_MANAGE_TITLE_3;
          this.challengeGoalRate = Number(response.data[0].CHALLENGE_GOAL_RATE);
          this.actEmtGoalVal = Number(response.data[0].ACT_EMT_GOAL_VAL);
          this.chgGoal1Content = response.data[0].CHG_GOAL_1_CONTENT;
          this.chgGoal1GoalVal = Number(response.data[0].CHG_GOAL_1_GOAL_VAL);
          this.chgGoal1GoalWeight = Number(response.data[0].CHG_GOAL_1_WEIGHT);
          this.chgGoal2Content = response.data[0].CHG_GOAL_2_CONTENT;
          this.chgGoal2GoalVal = Number(response.data[0].CHG_GOAL_2_GOAL_VAL);
          this.chgGoal2GoalWeight = Number(response.data[0].CHG_GOAL_2_WEIGHT);
          this.chgGoal3Content = response.data[0].CHG_GOAL_3_CONTENT;
          this.chgGoal3GoalVal = Number(response.data[0].CHG_GOAL_3_GOAL_VAL);
          this.chgGoal3GoalWeight = Number(response.data[0].CHG_GOAL_3_WEIGHT);
          this.chgGoal4Content = response.data[0].CHG_GOAL_4_CONTENT;
          this.chgGoal4GoalVal = Number(response.data[0].CHG_GOAL_4_GOAL_VAL);
          this.chgGoal4GoalWeight = Number(response.data[0].CHG_GOAL_4_WEIGHT);
          this.createdAt = response.data[0].CREATED_AT;

          // 人間力タイトル
          this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
          this.humanPowerTitleInit = response.data[0].HUMAN_POWER_TITLE;
          this.humanPowerTitleMsg = this.humanPowerTitle + config.MESSAGE_EDIT;
          this.currentWeight = Number(response.data[0].HUMAN_POWER_RATE);
          this.totalWeight = 0;

          this.items = [];

          // 目標データ取得
          if (response.data[0].ACT_EMT_1_ID != config.GOAL_EMPTY_STRING) {
            // 更新情報設定
            this.actEmt1Id = response.data[0].ACT_EMT_1_ID;
            this.actEmt1Name = response.data[0].ACT_EMT_1_NAME;

            // 行動要素1-1
            if (
              response.data[0].ACT_EMT_1_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt1_1 = {
                GROUP_ID: 1,
                ORDER: 1,
                ACT_EMT_ID: response.data[0].ACT_EMT_1_ID,
                ACT_EMT_NAME:
                  1 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_1_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_1_CONTENT1,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_1_WEIGHT1),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_1_WEIGHT1);
              this.items.push(actEmt1_1);

              // 更新情報設定
              this.actEmt1Content1 = response.data[0].ACT_EMT_1_CONTENT1;
              this.actEmt1Weight1 = Number(response.data[0].ACT_EMT_1_WEIGHT1);
            }
            // 行動要素1-2
            if (
              response.data[0].ACT_EMT_1_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt1_2 = {
                GROUP_ID: 1,
                ORDER: 2,
                ACT_EMT_ID: response.data[0].ACT_EMT_1_ID,
                ACT_EMT_NAME:
                  1 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_1_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_1_CONTENT2,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_1_WEIGHT2),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_1_WEIGHT2);
              this.items.push(actEmt1_2);

              // 更新情報設定
              this.actEmt1Content2 = response.data[0].ACT_EMT_1_CONTENT2;
              this.actEmt1Weight2 = Number(response.data[0].ACT_EMT_1_WEIGHT2);
            }
          }

          if (response.data[0].ACT_EMT_2_ID != config.GOAL_EMPTY_STRING) {
            // 更新情報設定
            this.actEmt2Id = response.data[0].ACT_EMT_2_ID;
            this.actEmt2Name = response.data[0].ACT_EMT_2_NAME;

            // 行動要素2-1
            if (
              response.data[0].ACT_EMT_2_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt2_1 = {
                GROUP_ID: 2,
                ORDER: 1,
                ACT_EMT_ID: response.data[0].ACT_EMT_2_ID,
                ACT_EMT_NAME:
                  2 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_2_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_2_CONTENT1,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_2_WEIGHT1),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_2_WEIGHT1);
              this.items.push(actEmt2_1);

              // 更新情報設定
              this.actEmt2Content1 = response.data[0].ACT_EMT_2_CONTENT1;
              this.actEmt2Weight1 = Number(response.data[0].ACT_EMT_2_WEIGHT1);
            }
            // 行動要素2-2
            if (
              response.data[0].ACT_EMT_2_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt2_2 = {
                GROUP_ID: 2,
                ORDER: 2,
                ACT_EMT_ID: response.data[0].ACT_EMT_2_ID,
                ACT_EMT_NAME:
                  2 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_2_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_2_CONTENT2,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_2_WEIGHT2),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_2_WEIGHT2);
              this.items.push(actEmt2_2);

              // 更新情報設定
              this.actEmt2Content2 = response.data[0].ACT_EMT_2_CONTENT2;
              this.actEmt2Weight2 = Number(response.data[0].ACT_EMT_2_WEIGHT2);
            }
          }

          if (response.data[0].ACT_EMT_3_ID != config.GOAL_EMPTY_STRING) {
            // 更新情報設定
            this.actEmt3Id = response.data[0].ACT_EMT_3_ID;
            this.actEmt3Name = response.data[0].ACT_EMT_3_NAME;

            // 行動要素3-1
            if (
              response.data[0].ACT_EMT_3_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt3_1 = {
                GROUP_ID: 3,
                ORDER: 1,
                ACT_EMT_ID: response.data[0].ACT_EMT_3_ID,
                ACT_EMT_NAME:
                  3 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_3_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_3_CONTENT1,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_3_WEIGHT1),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_3_WEIGHT1);
              this.items.push(actEmt3_1);

              // 更新情報設定
              this.actEmt3Content1 = response.data[0].ACT_EMT_3_CONTENT1;
              this.actEmt3Weight1 = Number(response.data[0].ACT_EMT_3_WEIGHT1);
            }
            // 行動要素3-2
            if (
              response.data[0].ACT_EMT_3_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt3_2 = {
                GROUP_ID: 3,
                ORDER: 2,
                ACT_EMT_ID: response.data[0].ACT_EMT_3_ID,
                ACT_EMT_NAME:
                  3 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_3_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_3_CONTENT2,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_3_WEIGHT2),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_3_WEIGHT2);
              this.items.push(actEmt3_2);

              // 更新情報設定
              this.actEmt3Content2 = response.data[0].ACT_EMT_3_CONTENT2;
              this.actEmt3Weight2 = Number(response.data[0].ACT_EMT_3_WEIGHT2);
            }
          }

          if (response.data[0].ACT_EMT_4_ID != config.GOAL_EMPTY_STRING) {
            // 更新情報設定
            this.actEmt4Id = response.data[0].ACT_EMT_4_ID;
            this.actEmt4Name = response.data[0].ACT_EMT_4_NAME;

            // 行動要素4-1
            if (
              response.data[0].ACT_EMT_4_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt4_1 = {
                GROUP_ID: 4,
                ORDER: 1,
                ACT_EMT_ID: response.data[0].ACT_EMT_4_ID,
                ACT_EMT_NAME:
                  4 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_4_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_4_CONTENT1,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_4_WEIGHT1),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_4_WEIGHT1);
              this.items.push(actEmt4_1);

              // 更新情報設定
              this.actEmt4Content1 = response.data[0].ACT_EMT_4_CONTENT1;
              this.actEmt4Weight1 = Number(response.data[0].ACT_EMT_4_WEIGHT1);
            }
            // 行動要素4-2
            if (
              response.data[0].ACT_EMT_4_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt4_2 = {
                GROUP_ID: 4,
                ORDER: 2,
                ACT_EMT_ID: response.data[0].ACT_EMT_4_ID,
                ACT_EMT_NAME:
                  4 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_4_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_4_CONTENT2,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_4_WEIGHT2),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_4_WEIGHT2);
              this.items.push(actEmt4_2);

              // 更新情報設定
              this.actEmt4Content2 = response.data[0].ACT_EMT_4_CONTENT2;
              this.actEmt4Weight2 = Number(response.data[0].ACT_EMT_4_WEIGHT2);
            }
          }

          if (response.data[0].ACT_EMT_5_ID != config.GOAL_EMPTY_STRING) {
            // 更新情報設定
            this.actEmt5Id = response.data[0].ACT_EMT_5_ID;
            this.actEmt5Name = response.data[0].ACT_EMT_5_NAME;

            // 行動要素5-1
            if (
              response.data[0].ACT_EMT_5_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt5_1 = {
                GROUP_ID: 5,
                ORDER: 1,
                ACT_EMT_ID: response.data[0].ACT_EMT_5_ID,
                ACT_EMT_NAME:
                  5 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_5_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_5_CONTENT1,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_5_WEIGHT1),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_5_WEIGHT1);
              this.items.push(actEmt5_1);

              // 更新情報設定
              this.actEmt5Content1 = response.data[0].ACT_EMT_5_CONTENT1;
              this.actEmt5Weight1 = Number(response.data[0].ACT_EMT_5_WEIGHT1);
            }
            // 行動要素5-2
            if (
              response.data[0].ACT_EMT_5_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt5_2 = {
                GROUP_ID: 5,
                ORDER: 2,
                ACT_EMT_ID: response.data[0].ACT_EMT_5_ID,
                ACT_EMT_NAME:
                  5 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_5_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_5_CONTENT2,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_5_WEIGHT2),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_5_WEIGHT2);
              this.items.push(actEmt5_2);

              // 更新情報設定
              this.actEmt5Content2 = response.data[0].ACT_EMT_5_CONTENT2;
              this.actEmt5Weight2 = Number(response.data[0].ACT_EMT_5_WEIGHT2);
            }
          }

          if (response.data[0].ACT_EMT_6_ID != config.GOAL_EMPTY_STRING) {
            // 更新情報設定
            this.actEmt6Id = response.data[0].ACT_EMT_6_ID;
            this.actEmt6Name = response.data[0].ACT_EMT_6_NAME;

            // 行動要素6-1
            if (
              response.data[0].ACT_EMT_6_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt6_1 = {
                GROUP_ID: 6,
                ORDER: 1,
                ACT_EMT_ID: response.data[0].ACT_EMT_6_ID,
                ACT_EMT_NAME:
                  6 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_6_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_6_CONTENT1,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_6_WEIGHT1),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_6_WEIGHT1);
              this.items.push(actEmt6_1);

              // 更新情報設定
              this.actEmt6Content1 = response.data[0].ACT_EMT_6_CONTENT1;
              this.actEmt6Weight1 = Number(response.data[0].ACT_EMT_6_WEIGHT1);
            }
            // 行動要素6-2
            if (
              response.data[0].ACT_EMT_6_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
              var actEmt6_2 = {
                GROUP_ID: 6,
                ORDER: 2,
                ACT_EMT_ID: response.data[0].ACT_EMT_6_ID,
                ACT_EMT_NAME:
                  6 +
                  config.ACT_EMT_NAME_ADD_STR +
                  response.data[0].ACT_EMT_6_NAME,
                ACT_EMT_CONTENT: response.data[0].ACT_EMT_6_CONTENT2,
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_6_WEIGHT2),
              };
              this.totalWeight =
                this.totalWeight + Number(response.data[0].ACT_EMT_6_WEIGHT2);
              this.items.push(actEmt6_2);

              // 更新情報設定
              this.actEmt6Content2 = response.data[0].ACT_EMT_6_CONTENT2;
              this.actEmt6Weight2 = Number(response.data[0].ACT_EMT_6_WEIGHT2);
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
        });

      this.loading = false;
    },
    getTotal(items) {
      let total = 0;
      total = items.reduce((prev, current) => {
        return prev + current.ACT_EMT_WEIGHT;
      }, 0);
      return total;
    },

    edit(item) {
      // 編集OKの場合のみ処理を行う
      if (!this.isEdit) {
        return;
      }

      var updateFlg = false;
      var groupId = 0;
      var actEmtId = '';
      var actEmtName = '';
      var actEmtContent1 = '';
      var actEmtContent2 = '';
      var actEmtWeight1 = 0;
      var actEmtWeight2 = 0;

      if (item != null) {
        updateFlg = true;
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
              actEmtWeight1 = this.items[i].ACT_EMT_WEIGHT;
            } else {
              actEmtContent2 = this.items[i].ACT_EMT_CONTENT;
              actEmtWeight2 = this.items[i].ACT_EMT_WEIGHT;
            }
          }
        }
      } else {
        if (this.items.length >= 12) {
          // 行動要素が6つ入力されている場合は処理終了
          this.$refs.dialog.open('info', message.MSG_INFO_ACT_ENTRY_NG);
          return;
        }
        updateFlg = false;
        var isElement1 = true;
        var isElement2 = true;
        var isElement3 = true;
        var isElement4 = true;
        var isElement5 = true;
        var isElement6 = true;

        // 行動要素1の存在チェック
        for (var cnt1 = 0; cnt1 < this.items.length; cnt1++) {
          if (this.items[cnt1].GROUP_ID == 1) {
            isElement1 = false;
          }
        }
        // 行動要素2の存在チェック
        for (var cnt2 = 0; cnt2 < this.items.length; cnt2++) {
          if (this.items[cnt2].GROUP_ID == 2) {
            isElement2 = false;
          }
        }
        // 行動要素3の存在チェック
        for (var cnt3 = 0; cnt3 < this.items.length; cnt3++) {
          if (this.items[cnt3].GROUP_ID == 3) {
            isElement3 = false;
          }
        }
        // 行動要素4の存在チェック
        for (var cnt4 = 0; cnt4 < this.items.length; cnt4++) {
          if (this.items[cnt4].GROUP_ID == 4) {
            isElement4 = false;
          }
        }
        // 行動要素5の存在チェック
        for (var cnt5 = 0; cnt5 < this.items.length; cnt5++) {
          if (this.items[cnt5].GROUP_ID == 5) {
            isElement5 = false;
          }
        }
        // 行動要素6の存在チェック
        for (var cnt6 = 0; cnt6 < this.items.length; cnt6++) {
          if (this.items[cnt6].GROUP_ID == 6) {
            isElement5 = false;
          }
        }
        // GROUP_IDの決定
        if (isElement1) {
          groupId = 1;
        } else if (isElement2) {
          groupId = 2;
        } else if (isElement3) {
          groupId = 3;
        } else if (isElement4) {
          groupId = 4;
        } else if (isElement5) {
          groupId = 5;
        } else if (isElement6) {
          groupId = 6;
        }
      }

      this.$refs.edit.open(
        this.goalId,
        groupId,
        actEmtId,
        actEmtName,
        actEmtContent1,
        actEmtContent2,
        actEmtWeight1,
        actEmtWeight2,
        updateFlg,
        this.humanPowerTitle
      );
    },

    closeEdit() {
      this.getItems();
    },
  },
};
</script>
<style>
.centered-input input {
  text-align: center;
}
</style>
