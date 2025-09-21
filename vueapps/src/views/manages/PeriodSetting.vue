<template>
  <v-container>
    <Breadcrumbs :crumbs="crumbs" />
    <PageHeader>
      <template v-slot:header>年度設定</template>
      <template v-slot:annotation>
        評価対象となる年度(期間)の設定を行います。該当年度内の項目設定もこちらで行うことができます。<br />
      </template>
    </PageHeader>

    <v-row class="text-center px-3">
      <v-col cols="6" md="4" lg="2">
        <Button
          v-if="isTop"
          @click="onClickPeriodEditOpen(null)"
          color="primary"
          >新規追加</Button
        >
      </v-col>
      <v-col cols="6" md="4" lg="2">
        <Button
          v-if="isTop"
          @click="onClickPeriodCopyEditOpen(null)"
          color="info"
          >複製</Button
        >
      </v-col>
    </v-row>

    <v-row>
      <v-col>
        <v-data-table
          :headers="headers"
          :items="items"
          :loading="loading"
          loading-text="読み込み中..."
          no-data-text="年度設定は見つかりませんでした。新規追加ボタンより年度を設定してください。"
        >
          <template v-slot:[`item.BUTTON`]="{ item }">
            <Button
              v-if="isTop"
              color="secondary"
              class="mr-1"
              style="width: 80px"
              @click="onClickPeriodEditOpen(item)"
              :small="true"
              >編集</Button
            >
            <Button
              color="secondary"
              class="mr-1"
              style="width: 80px"
              @click="onClickPeriodDetail(item)"
              :small="true"
              >詳細</Button
            >
            <Button
              v-if="isTop"
              color="secondary"
              class="mr-1"
              style="width: 80px"
              @click="deletePeriodConfirm(item)"
              :small="true"
              >削除</Button
            >
          </template>
        </v-data-table>
      </v-col>
    </v-row>

    <PeriodEdit ref="edit" @edit="editPeriodInfo" @closeEdit="closeEdit" />
    <PeriodCopyEdit ref="editCopy" @edit="editPeriodInfo" />

    <ConfirmDialog
      ref="confirm"
      title="年度削除"
      :message="confirmMessage"
      buttonMessage="OK"
      @confirm="deletePeriodConfirmRetry"
    />

    <DialogMessage ref="dialog" />
  </v-container>
</template>

<script>
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import PeriodEdit from '@/components/pages/Manages/PeriodEdit.vue';
import PeriodCopyEdit from '@/components/pages/Manages/PeriodCopyEdit.vue';
import config from '../../const.js';
import axios from 'axios';
import message from '../../message.js';
import { getSessionStorageItem, makeDateFormatStr } from '@/common.js';
export default {
  components: {
    ConfirmDialog,
    PeriodEdit,
    PeriodCopyEdit,
  },
  data() {
    return {
      // Breadcrumbs
      crumbs: [
        {
          name: '年度設定',
          route: 'PeriodSetting',
        },
      ],
      userInfo: {},
      loading: false,
      isTop: false,
      userRank: '',
      confirmMessage: null,
      periodId: '',
      periodName: '',
      periodStatus: config.PERIOD_GORL_MAKING,
      isDelConfirmRetry: false,
      periodIdCopyUse: '',
      periodEndDateCopyUse: '',
      items: [],
      headers: [
        {
          text: '年度(期間)名称',
          value: 'PERIOD_NAME',
          width: '13%',
        },
        {
          text: '開始年月日',
          value: 'PERIOD_START_DATE',
          width: '10%',
        },
        {
          text: '終了年月日',
          value: 'PERIOD_END_DATE',
          width: '10%',
        },
        {
          text: '実施頻度',
          value: 'GOAL_INTERVAL_NAME',
          width: '10%',
        },
        {
          text: '評価状態',
          value: 'PERIOD_STATUS_NAME',
          width: '10%',
        },
        {
          text: '',
          value: 'BUTTON',
          width: '29%',
        },
      ],
    };
  },
  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;
    if (userInfo) {
      this.userRank = userInfo.USER_RANK;
      if (
        this.userRank == config.USER_RANK_TOP ||
        this.userRank == config.USER_RANK_SYSOP
      ) {
        // Top
        this.isTop = true;
      } else {
        // Top以外
        this.isTop = false;
      }
    }
    this.getPeriod();
  },

  methods: {
    onClickPeriodEditOpen(item) {
      // 年度情報編集画面を表示
      if (item == null) {
        this.$refs.edit.open(null, { color: 'red' });
      } else {
        this.$refs.edit.open(item, { color: 'red' });
      }
    },
    onClickPeriodCopyEditOpen() {
      var dataCnt = 0;
      for (var i = 0; i < this.items.length; i++) {
        dataCnt = dataCnt + 1;
      }
      if (dataCnt == 0) {
        this.$refs.dialog.open(
          'info',
          '年度情報が存在しないため、複製処理を開始できません。\n' +
            ' 年度情報を作成し、評価を実施した後に複製処理を行ってください。'
        );
        return;
      }
      // 複製押下処理
      this.getForCopyPeriod();
    },
    onClickPeriodDetail(item) {
      this.$router.push({
        name: 'PeriodPartSetting',
        params: {
          periodId: Buffer.from(item.PERIOD_ID).toString('base64'),
        },
      });
    },
    deletePeriodConfirm(item) {
      // 確認ダイアログ表示
      this.periodId = item.PERIOD_ID;
      this.periodName = item.PERIOD_NAME;
      this.periodStatus = item.PERIOD_STATUS;
      this.isDelConfirmRetry = false;

      if (this.periodStatus == config.PERIOD_STATUS_EVAL_DURING) {
        // 評価中
        this.$refs.dialog.open(
          'info',
          '[' +
            this.periodName +
            '] の人事考課は、現在、実施中です。\n' +
            ' 年度情報の削除は行えません。'
        );
        return;
      } else if (this.periodStatus == config.PERIOD_STATUS_MAKE_GOAL) {
        // 目標作成
        this.isDelConfirmRetry = true;
        this.confirmMessage =
          '[' +
          this.periodName +
          ']の年度情報を削除すると、作成した目標情報を含めて削除されます。\n' +
          ' 削除してよろしいでしょうか？';
      } else if (this.periodStatus == config.PERIOD_STATUS_EVAL_COMPLETE) {
        // 評価確定済
        if (this.userRank == config.USER_RANK_SYSOP) {
          // シスオペ権限
          this.$refs.dialog.open(
            'info',
            'システム管理者の権限では、評価確定済の年度情報は削除できません。'
          );
          return;
        }
        this.isDelConfirmRetry = false;
        this.confirmMessage =
          '[' +
          this.periodName +
          ']の年度情報を削除すると、\n' +
          ' 作成した目標情報を含めた人事考課の情報が全て削除されます。\n' +
          ' 削除してよろしいでしょうか？';
      } else {
        this.isDelConfirmRetry = true;
        this.confirmMessage =
          '[' + this.periodName + ']の年度情報を削除してよろしいでしょうか？';
      }
      this.$refs.confirm.open();
    },
    editPeriodInfo() {
      // 年度情報取得
      this.getPeriod();
    },
    async getForCopyPeriod() {
      this.loading = true;
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          this.loading = false;
          // 年度データ取得
          var isExistPeriodConfirm = false;
          this.periodIdCopyUse = '';
          this.periodStartDateCopyUse = '';
          if (
            response.data[0].PERIOD_STATUS ==
              config.PERIOD_STATUS_EVAL_DURING ||
            response.data[0].PERIOD_STATUS == config.PERIOD_STATUS_EVAL_COMPLETE
          ) {
            this.periodIdCopyUse = response.data[0].PERIOD_ID;
            this.periodEndDateCopyUse = response.data[0].PERIOD_END_DATE;
            isExistPeriodConfirm = true;
          }

          if (isExistPeriodConfirm) {
            // 年度情報複製画面を表示
            this.$refs.editCopy.open(
              this.periodIdCopyUse,
              this.periodEndDateCopyUse,
              { color: 'red' }
            );
            return;
          } else {
            this.$refs.dialog.open(
              'info',
              '最新年度の評価情報が確定されていないため、複製処理を実施できません。\n' +
                ' 評価を開始または完了後に複製処理を実施してください。'
            );
            return;
          }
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

      this.loading = false;
    },
    async getPeriod() {
      this.loading = true;
      let vm = this;
      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          // 年度データ取得
          vm.items = response.data;
          for (var i = 0; i < vm.items.length; i++) {
            // 開始年月
            vm.items[i].PERIOD_START_DATE = makeDateFormatStr(
              vm.items[i].PERIOD_START_DATE,
              '/',
              '/',
              ''
            );
            // 終了年月
            vm.items[i].PERIOD_END_DATE = makeDateFormatStr(
              vm.items[i].PERIOD_END_DATE,
              '/',
              '/',
              ''
            );
            // 実施頻度
            if (vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_1) {
              // 毎月
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_1;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_2
            ) {
              // 2ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_2;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_3
            ) {
              // 3ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_3;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_4
            ) {
              // 4ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_4;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_5
            ) {
              // 5ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_5;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_6
            ) {
              // 6ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_6;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_7
            ) {
              // 7ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_7;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_8
            ) {
              // 8ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_8;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_9
            ) {
              // 9ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_9;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_10
            ) {
              // 10ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_10;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_11
            ) {
              // 11ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_11;
            } else if (
              vm.items[i].GOAL_INTERVAL == config.GOAL_INTERVAL_VALUE_12
            ) {
              // 12ヵ月置き
              vm.items[i].GOAL_INTERVAL_NAME = config.GOAL_INTERVAL_LABEL_12;
            }
            // 評価状態
            if (vm.items[i].PERIOD_STATUS == config.PERIOD_STATUS_BEFORE_GOAL) {
              // 目標作成前
              vm.items[i].PERIOD_STATUS_NAME =
                config.PERIOD_STATUS_BEFORE_GOAL_STR;
            } else if (
              vm.items[i].PERIOD_STATUS == config.PERIOD_STATUS_MAKE_GOAL
            ) {
              // 目標作成中
              vm.items[i].PERIOD_STATUS_NAME =
                config.PERIOD_STATUS_MAKE_GOAL_STR;
            } else if (
              vm.items[i].PERIOD_STATUS == config.PERIOD_STATUS_EVAL_DURING
            ) {
              // 評価中
              vm.items[i].PERIOD_STATUS_NAME =
                config.PERIOD_STATUS_EVAL_DURING_STR;
            } else if (
              vm.items[i].PERIOD_STATUS == config.PERIOD_STATUS_EVAL_COMPLETE
            ) {
              // 評価確定
              vm.items[i].PERIOD_STATUS_NAME =
                config.PERIOD_STATUS_EVAL_COMPLETE_STR;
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
    deletePeriodConfirmRetry() {
      if (!this.isDelConfirmRetry) {
        this.isDelConfirmRetry = true;
        this.confirmMessage =
          '[' +
          this.periodName +
          ']の年度情報を削除して本当によろしいでしょうか？\n\n' +
          ' ※年度情報に紐づく人事考課のデータが全て消えてしまいます！\n' +
          ' ※正気であれば[OK]を押してください';
        this.$refs.confirm.open();
      } else {
        // 年度情報削除
        this.deletePeriodInfoRequest();
      }
    },
    deletePeriodInfoRequest() {
      // ローディング画像表示
      this.loading = true;
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      //----- 年度情報削除リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL + '/Evaluations/manages/period/delete',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,
            ORGANIZATION_KEY: userInfo.ORGANIZATION_KEY,
            PERIOD_ID: this.periodId,
            PERIOD_STATUS: this.periodStatus,
          }
        )
        .then((response) => {
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status == 200) {
            msgStr = this.periodName + message.MSG_INFO_PERIOD_DELETE_COMPLETE;
            this.$refs.dialog.open('info', msgStr);
            this.$emit('edit');

            // 年度情報取得
            this.getPeriod();
          }
        })
        .catch((error) => {
          this.loading = false;

          let errStr = '';
          if (error.status == 400) {
            errStr = message.MSG_ERROR_SESSION_ERROR + error;
            this.$refs.dialog.open('error', errStr);
          } else {
            errStr = message.MSG_ERROR_SYTEM_ERROR + error;
            this.$refs.dialog.open('error', errStr);
          }
        })
        .finally(() => {
          this.gradeId = null;
          this.gradeName = null;

          // ローディング画像終了
          this.loading = false;
        });
    },
    closeEdit() {
      this.getPeriod();
    },

    deleteHistory() {
      alert('未作成');
    },
  },
};
</script>
