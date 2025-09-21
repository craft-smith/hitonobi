<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ totalTargetTitle }}</template>
    </PageHeader>

    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0">
        <h3>・{{ totalGoal1Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-5">
            <p v-html="totalGoal1Content" class="total_content new_line"></p>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0">
        <h3>・{{ totalGoal2Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-5">
            <p v-html="totalGoal2Content" class="total_content new_line"></p>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0">
        <h3>・{{ totalGoal3Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-5">
            <p v-html="totalGoal3Content" class="total_content new_line"></p>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <v-row class="text-center px-3">
      <v-col cols="6" md="4" lg="2">
        <Button @click="next()" color="primary">次へ</Button>
      </v-col>
    </v-row>
    <Loader :loading="loading" />
  </div>
</template>

<script>
import { getSessionStorageItem, makeReplaceTitleStr } from '../../../common.js';
import axios from 'axios';
import config from '../../../const.js';
import message from '../../../message.js';
export default {
  props: {
    goalId: {
      type: [String, String],
      required: true,
    },
    userId: {
      type: [String, String],
      required: true,
    },
    evalKind: {
      type: [Number, Number],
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

      totalTargetTitle: '',
      period_id: '',

      totalGoal1Title: '人生、夢、目標',
      totalGoal2Title: '自己啓発目標',
      totalGoal3Title: '３か月のありたい姿',

      totalGoal1Content: '人生、夢、目標のコメント',
      totalGoal2Content: '自己啓発目標のコメント',
      totalGoal3Content: '３か月のありたい姿のコメント',
    };
  },

  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    // 評価情報取得
    this.get_evaluation();
  },

  methods: {
    next() {
      this.$emit('next');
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

          // タイトル設定
          this.totalTargetTitle = response.data[0].TOTAL_TARGET_TITLE;

          // 総合目標設定
          this.totalGoal1Title = makeReplaceTitleStr(
            response.data[0].TOTAL_GOAL_TITLE_1,
            response.data[0].PERIOD_START_DATE,
            response.data[0].PERIOD_END_DATE
          );
          this.totalGoal2Title = makeReplaceTitleStr(
            response.data[0].TOTAL_GOAL_TITLE_2,
            response.data[0].PERIOD_START_DATE,
            response.data[0].PERIOD_END_DATE
          );
          this.totalGoal3Title = makeReplaceTitleStr(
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
<style>
.total_content {
  border: 1px double;
  padding: 10px 10px 10px 10px;
}
.new_line {
  white-space: pre-line;
}
</style>
