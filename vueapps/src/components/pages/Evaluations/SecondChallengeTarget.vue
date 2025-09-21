<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ challengeGoalTitle }}</template>
    </PageHeader>

    <v-row>
      <v-col cols="9" class="pt-1 pb-0 pl-5 pr-0">
        <p>
          <small v-html="challengeGoalGuide"></small>
        </p>
      </v-col>
      <v-col cols="3" class="text-right pt-0 pb-0 pl-0 pr-4">
        <p><small>※評価点数は小数点第2桁より切捨</small></p>
      </v-col>
    </v-row>
    <v-row>
      <v-col>
        <v-data-table
          :headers="headers"
          :items="items"
          hide-default-footer
          @click:row="edit"
          :loading="loading"
          loading-text="読み込み中..."
          no-data-text="チャレンジ目標は見つかりませんでした。チャレンジ目標を設定してください。"
        >
          <template v-slot:[`item.CHG_GOAL_CONTENT`]="{ item }">
            <p
              style="padding: 16px 5px 0px 0px"
              v-html="item.CHG_GOAL_CONTENT"
            ></p>
          </template>
        </v-data-table>
      </v-col>
    </v-row>
    <v-row class="text-right pt-0 pb-0 pl-0 pr-3">
      <v-col>
        <p>
          <span style="margin-right: 10px"
            ><small>合計( </small>{{ challengeGoalRate
            }}<small>点満点 )</small></span
          ><span style="margin-right: 10px"
            ><strong style="color: red">{{ challengePowerScore }}</strong
            ><small>点</small></span
          >
        </p>
      </v-col>
    </v-row>

    <v-row class="text-center px-3">
      <v-col cols="6" md="4" lg="2">
        <Button @click="next()" color="primary">次へ</Button>
      </v-col>
    </v-row>
    <Loader :loading="loading" />
    <ChallengeTargetEdit ref="edit" @edit="editEvaluationInfo" />
    <DialogMessage ref="dialog" />
  </div>
</template>

<script>
import ChallengeTargetEdit from './SecondChallengeTargetEdit.vue';
import message from '../../../message.js';
import axios from 'axios';
import config from '../../../const.js';
import moment from 'moment';
import {
  getSessionStorageItem,
  convertInitScoreVal,
  calcChgEvlScoreMathFloor,
  totalChgEvlScoreMathFloor,
} from '../../../common.js';
export default {
  components: { ChallengeTargetEdit },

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
    evalKind: {
      type: [Number, Number],
      required: true,
    },
  },

  data() {
    return {
      loading: false,
      confirm: false,
      isEdit: false,

      challengeGoalTitle: '',
      challengeGoalGuide: '',

      challengeGoalRate: 0,
      challengePowerScore: 0,

      chgGoal1GoalVal: 0,
      chgGoal2GoalVal: 0,
      chgGoal3GoalVal: 0,
      chgGoal4GoalVal: 0,

      chgGoal1EvalScore: 0,
      chgGoal2EvalScore: 0,
      chgGoal3EvalScore: 0,
      chgGoal4EvalScore: 0,

      userInfo: {},
      items: [],
      headers: [
        {
          text: '表示順',
          value: 'ORDER',
        },
        {
          text: 'チャレンジ目標',
          value: 'CHG_GOAL_CONTENT',
          width: '38%',
        },
        {
          text: '自己評価',
          align: 'right',
          value: 'CHG_SELF_SCORE_TOTAL',
          width: '9%',
        },
        {
          text: '一次評価',
          align: 'right',
          value: 'CHG_FIRST_SCORE_TOTAL',
          width: '9%',
        },
        {
          text: '二次評価',
          align: 'right',
          value: 'CHG_SECOND_SCORE',
          width: '9%',
        },
        {
          text: '目標数',
          align: 'right',
          value: 'CHG_GOAL_GOAL_VAL',
          width: '9%',
        },
        {
          text: 'ウェイト',
          align: 'right',
          value: 'CHG_WEIGHT_SHOW',
          width: '9%',
        },
        {
          text: '評価点数',
          align: 'right',
          value: 'EVAL_SCORE_SHOW',
          groupable: false,
          width: '9%',
        },
      ],
    };
  },
  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    this.getEvaluationItems();
    // 2025.3.15 初期処理で状態を更新するのを中止
    /*
    if (this.entryKind == config.ENTRY_KIND_ENTRY) {
      this.updateEvalStatusInfo();
    }
    */
  },

  methods: {
    change(item) {
      this.$emit('change', item);
    },
    next() {
      this.$emit('next');
    },
    editEvaluationInfo() {
      // 評価情報取得
      this.getEvaluationItems();
    },
    updateEvalStatusInfo() {
      // ユーザ情報の取得
      let userInfo = getSessionStorageItem();

      // 共通
      this.updateAt = moment().format('YYYYMMDDHHmmss');

      //----- 評価状態更新リクエストPOST
      axios
        .post(
          config.CONNECT_EVALUATIONS_URL + '/Evaluations/evalstatus/update',
          {
            SESSION_ID: userInfo.SESSION_ID,
            SESSION_USER_ID: userInfo.USER_ID,

            GOAL_ID: this.goalId,
            USER_ID: this.userId,
            EVAL_STATUS: config.EVAL_STATUS_SECOND_DURING,
            UPDATED_AT: this.updateAt,
          }
        )
        .then((response) => {
          let msgStr = '';
          if (response.status != 200) {
            msgStr = '評価状態の更新が失敗しました。';
            this.$refs.dialog.open('info', msgStr);
          }
        })
        .catch((error) => {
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
    },
    edit(item) {
      // 編集OKの場合のみ処理を行う
      if (!this.isEdit || item == null) {
        return;
      }

      var groupId = 0;
      var chgGoalContent = '';
      var chgGoalSelfScoreTotal = 0;
      var chgGoalFirstScoreTotal = 0;
      var chgGoalSecondScore = 0;
      var chgGoalGoalVal = 0;
      var chgWeight = 0;

      groupId = item.ORDER;
      for (var i = 0; i < this.items.length; i++) {
        if (this.items[i].ORDER == groupId) {
          chgGoalContent = this.items[i].CHG_GOAL_CONTENT;
          chgGoalSelfScoreTotal = this.items[i].CHG_SELF_SCORE_TOTAL;
          chgGoalFirstScoreTotal = this.items[i].CHG_FIRST_SCORE_TOTAL;
          chgGoalSecondScore = this.items[i].CHG_SECOND_SCORE;
          chgGoalGoalVal = this.items[i].CHG_GOAL_GOAL_VAL;
          chgWeight = this.items[i].CHG_WEIGHT;
        }
      }

      this.$refs.edit.open(
        this.goalId,
        this.userId,
        groupId,
        chgGoalContent,
        chgGoalSelfScoreTotal,
        chgGoalFirstScoreTotal,
        chgGoalSecondScore,
        chgGoalGoalVal,
        chgWeight,
        this.challengeGoalTitle,
        this.entryKind
      );
    },
    async getEvaluationItems() {
      this.loading = true;

      await axios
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

          // タイトル
          this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          // チャレンジ目標比率
          this.challengeGoalRate = Number(response.data[0].CHALLENGE_GOAL_RATE);

          // 凡例
          var guide = response.data[0].CHALLENGE_GOAL_GUIDE;
          if (guide == config.GOAL_EMPTY_STRING) {
            this.challengeGoalGuide = '';
          } else {
            this.challengeGoalGuide = guide;
          }

          // 活性制御
          if (
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SECOND_WAIT ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SECOND_DURING ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_COMPLETE
          ) {
            // 5:二次評価待ち、6:二次評価中の場合のみ編集許可
            this.isEdit = true;
          } else {
            // 上記以外は、編集不可
            this.isEdit = false;
          }

          this.items = [];

          // #####チャレンジ目標1
          if (response.data[0].CHG_GOAL_1_CONTENT != config.GOAL_EMPTY_STRING) {
            // 目標値
            this.chgGoal1GoalVal = Number(response.data[0].CHG_GOAL_1_GOAL_VAL);

            // 評価点計算
            this.chgGoal1EvalScore = calcChgEvlScoreMathFloor(
              response.data[0].CHG_GOAL_1_SECOND_SCORE_TOTAL,
              this.chgGoal1GoalVal,
              response.data[0].CHG_GOAL_1_WEIGHT
            );

            var chgGoal1 = {
              ORDER: 1,
              CHG_GOAL_CONTENT: response.data[0].CHG_GOAL_1_CONTENT,
              CHG_SELF_SCORE_TOTAL: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_1_SELF_SCORE_TOTAL
                )
              ),
              CHG_FIRST_SCORE_TOTAL: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_TOTAL
                )
              ),
              CHG_SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_1_SECOND_SCORE_TOTAL
                )
              ),
              CHG_GOAL_GOAL_VAL: Number(response.data[0].CHG_GOAL_1_GOAL_VAL),
              CHG_WEIGHT: Number(response.data[0].CHG_GOAL_1_WEIGHT),
              CHG_WEIGHT_SHOW: Number(
                response.data[0].CHG_GOAL_1_WEIGHT
              ).toFixed(1),

              EVAL_SCORE: this.chgGoal1EvalScore,
              EVAL_SCORE_SHOW: this.chgGoal1EvalScore.toFixed(1),
            };

            this.items.push(chgGoal1);
          }

          // #####チャレンジ目標2
          if (response.data[0].CHG_GOAL_2_CONTENT != config.GOAL_EMPTY_STRING) {
            // 目標値
            this.chgGoal2GoalVal = Number(response.data[0].CHG_GOAL_2_GOAL_VAL);

            // 評価点計算
            this.chgGoal2EvalScore = calcChgEvlScoreMathFloor(
              response.data[0].CHG_GOAL_2_SECOND_SCORE_TOTAL,
              this.chgGoal2GoalVal,
              response.data[0].CHG_GOAL_2_WEIGHT
            );

            var chgGoal2 = {
              ORDER: 2,
              CHG_GOAL_CONTENT: response.data[0].CHG_GOAL_2_CONTENT,
              CHG_SELF_SCORE_TOTAL: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_2_SELF_SCORE_TOTAL
                )
              ),
              CHG_FIRST_SCORE_TOTAL: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_TOTAL
                )
              ),
              CHG_SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_2_SECOND_SCORE_TOTAL
                )
              ),
              CHG_GOAL_GOAL_VAL: Number(response.data[0].CHG_GOAL_2_GOAL_VAL),
              CHG_WEIGHT: Number(response.data[0].CHG_GOAL_2_WEIGHT),
              CHG_WEIGHT_SHOW: Number(
                response.data[0].CHG_GOAL_2_WEIGHT
              ).toFixed(1),

              EVAL_SCORE: this.chgGoal2EvalScore,
              EVAL_SCORE_SHOW: this.chgGoal2EvalScore.toFixed(1),
            };

            this.items.push(chgGoal2);
          }

          // #####チャレンジ目標3
          if (response.data[0].CHG_GOAL_3_CONTENT != config.GOAL_EMPTY_STRING) {
            // 目標値
            this.chgGoal3GoalVal = Number(response.data[0].CHG_GOAL_3_GOAL_VAL);

            // 評価点計算
            this.chgGoal3EvalScore = calcChgEvlScoreMathFloor(
              response.data[0].CHG_GOAL_3_SECOND_SCORE_TOTAL,
              this.chgGoal3GoalVal,
              response.data[0].CHG_GOAL_3_WEIGHT
            );

            var chgGoal3 = {
              ORDER: 3,
              CHG_GOAL_CONTENT: response.data[0].CHG_GOAL_3_CONTENT,
              CHG_SELF_SCORE_TOTAL: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_3_SELF_SCORE_TOTAL
                )
              ),
              CHG_FIRST_SCORE_TOTAL: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_TOTAL
                )
              ),
              CHG_SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_3_SECOND_SCORE_TOTAL
                )
              ),
              CHG_GOAL_GOAL_VAL: Number(response.data[0].CHG_GOAL_3_GOAL_VAL),
              CHG_WEIGHT: Number(response.data[0].CHG_GOAL_3_WEIGHT),
              CHG_WEIGHT_SHOW: Number(
                response.data[0].CHG_GOAL_3_WEIGHT
              ).toFixed(1),

              EVAL_SCORE: this.chgGoal3EvalScore,
              EVAL_SCORE_SHOW: this.chgGoal3EvalScore.toFixed(1),
            };

            this.items.push(chgGoal3);
          }

          // #####チャレンジ目標4
          if (response.data[0].CHG_GOAL_4_CONTENT != config.GOAL_EMPTY_STRING) {
            // 目標値
            this.chgGoal4GoalVal = Number(response.data[0].CHG_GOAL_4_GOAL_VAL);

            // 評価点計算
            this.chgGoal4EvalScore = calcChgEvlScoreMathFloor(
              response.data[0].CHG_GOAL_4_SECOND_SCORE_TOTAL,
              this.chgGoal4GoalVal,
              response.data[0].CHG_GOAL_4_WEIGHT
            );

            var chgGoal4 = {
              ORDER: 4,
              CHG_GOAL_CONTENT: response.data[0].CHG_GOAL_4_CONTENT,
              CHG_SELF_SCORE_TOTAL: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_4_SELF_SCORE_TOTAL
                )
              ),
              CHG_FIRST_SCORE_TOTAL: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_TOTAL
                )
              ),
              CHG_SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].CHG_GOAL_4_SECOND_SCORE_TOTAL
                )
              ),
              CHG_GOAL_GOAL_VAL: Number(response.data[0].CHG_GOAL_4_GOAL_VAL),
              CHG_WEIGHT: Number(response.data[0].CHG_GOAL_4_WEIGHT),
              CHG_WEIGHT_SHOW: Number(
                response.data[0].CHG_GOAL_4_WEIGHT
              ).toFixed(1),

              EVAL_SCORE: this.chgGoal4EvalScore,
              EVAL_SCORE_SHOW: this.chgGoal4EvalScore.toFixed(1),
            };

            this.items.push(chgGoal4);
          }

          // チャレンジ評価点数合計
          this.challengePowerScore = totalChgEvlScoreMathFloor(
            this.chgGoal1EvalScore,
            this.chgGoal2EvalScore,
            this.chgGoal3EvalScore,
            this.chgGoal4EvalScore
          );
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

    decideSelfScoreValTotal(item, groupId) {
      var retSelfScore = 0;
      // チャレンジ目標1
      if (groupId == 1) {
        retSelfScore =
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_1_SELF_SCORE_12);
        // チャレンジ目標2
      } else if (groupId == 2) {
        retSelfScore =
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_2_SELF_SCORE_12);
        // チャレンジ目標3
      } else if (groupId == 3) {
        retSelfScore =
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_3_SELF_SCORE_12);
        // チャレンジ目標4
      } else if (groupId == 4) {
        retSelfScore =
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_4_SELF_SCORE_12);
      }
      return retSelfScore;
    },
    decideFirstScoreValTotal(item, groupId) {
      var retFirstScore = 0;
      // チャレンジ目標1
      if (groupId == 1) {
        retFirstScore =
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_1_FIRST_SCORE_12);
        // チャレンジ目標2
      } else if (groupId == 2) {
        retFirstScore =
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_2_FIRST_SCORE_12);
        // チャレンジ目標3
      } else if (groupId == 3) {
        retFirstScore =
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_3_FIRST_SCORE_12);
        // チャレンジ目標4
      } else if (groupId == 4) {
        retFirstScore =
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_1) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_2) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_3) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_4) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_5) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_6) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_7) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_8) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_9) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_10) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_11) +
          convertInitScoreVal(item.CHG_GOAL_4_FIRST_SCORE_12);
      }
      return retFirstScore;
    },
  },
};
</script>
