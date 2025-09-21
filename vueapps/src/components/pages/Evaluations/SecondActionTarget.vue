<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ humanPowerTitle }}</template>
    </PageHeader>
    <v-row class="text-right pt-0 pb-0 pl-0 pr-8 mt-n6 mb-n3">
      <v-col class="pa-0">
        <p><small>※評価点数は小数点第2桁より切捨</small></p>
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
          no-data-text="行動内容は見つかりませんでした。行動内容を設定してください。"
        >
          <template v-slot:[`item.ACT_EMT_CONTENT`]="{ item }">
            <p
              style="padding: 16px 5px 0px 0px"
              v-html="item.ACT_EMT_CONTENT"
            ></p>
          </template>
          <template #[`group.header`]="{ group, headers, toggle, isOpen }">
            <td colspan="7">
              <v-btn @click="toggle" x-small icon :ref="group">
                <v-icon v-if="isOpen">mdi-minus</v-icon>
                <v-icon v-else>mdi-plus</v-icon>
              </v-btn>
              {{ group }}
            </td>
            <td :colspan="headers.length"></td>
          </template>
        </v-data-table>
      </v-col>
    </v-row>
    <v-row class="text-right pt-0 pb-0 pl-0 pr-3">
      <v-col>
        <p>
          <span style="margin-right: 10px"
            ><small>合計( </small>{{ humanPowerRate
            }}<small>点満点 )</small></span
          ><span style="margin-right: 10px"
            ><strong style="color: red">{{ humanPowerScore }}</strong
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
    <ActionDetailEdit ref="edit" @edit="getEvaluationItems" />
    <DialogMessage ref="dialog" />
  </div>
</template>

<script>
import ActionDetailEdit from './SecondActionTargetEdit.vue';
import message from '../../../message.js';
import axios from 'axios';
import config from '../../../const.js';
import moment from 'moment';
import {
  getSessionStorageItem,
  convertInitScoreVal,
  calcActEvlScoreMathFloor,
  totalActEvlScoreMathFloor,
} from '../../../common.js';
export default {
  components: { ActionDetailEdit },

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
    periodId: {
      type: [String, String],
      required: true,
    },
  },

  data() {
    return {
      loading: false,
      confirm: false,
      humanPowerTitle: null,
      evalStatus: '',
      isEdit: false,
      userInfo: {},
      items: [],
      EvaluationSymbolLabels: [],

      actEmt1Goal1EvalScore: 0,
      actEmt1Goal2EvalScore: 0,
      actEmt2Goal1EvalScore: 0,
      actEmt2Goal2EvalScore: 0,
      actEmt3Goal1EvalScore: 0,
      actEmt3Goal2EvalScore: 0,
      actEmt4Goal1EvalScore: 0,
      actEmt4Goal2EvalScore: 0,
      actEmt5Goal1EvalScore: 0,
      actEmt5Goal2EvalScore: 0,
      actEmt6Goal1EvalScore: 0,
      actEmt6Goal2EvalScore: 0,

      // 人間力比率
      humanPowerRate: 0,
      // 行動要素目標値
      actEmtGoalVal: 0,
      // 人間力合計
      humanPowerScore: 0,

      headers: [
        {
          text: '表示順',
          align: 'left',
          value: 'ORDER',
          groupable: false,
        },
        {
          text: '行動内容',
          align: 'left',
          value: 'ACT_EMT_CONTENT',
          groupable: false,
          width: '38%',
        },
        {
          text: '自己評価計',
          align: 'right',
          value: 'SELF_SCORE_TOTAL',
          groupable: false,
          width: '10%',
        },
        {
          text: '一次評価計',
          align: 'right',
          value: 'FIRST_SCORE_TOTAL',
          groupable: false,
          width: '10%',
        },
        {
          text: '二次評価',
          align: 'right',
          value: 'SECOND_SCORE',
          groupable: false,
          width: '10%',
        },
        {
          text: 'ウェイト',
          align: 'right',
          value: 'ACT_EMT_WEIGHT_SHOW',
          groupable: false,
          width: '10%',
        },
        {
          text: '評価点数',
          align: 'right',
          value: 'EVAL_SCORE_SHOW',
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

    // データ取得処理
    this.getEvaluationItems();
    // 2025.3.15 初期処理で状態を更新するのを中止
    /*
    if (this.entryKind == config.ENTRY_KIND_ENTRY) {
      // 新規登録の場合、評価状態更新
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
    updateEvalStatusInfo() {
      // ローディング画像表示
      this.loading = true;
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
          // ローディング画像終了
          this.loading = false;

          let msgStr = '';
          if (response.status != 200) {
            msgStr = '評価状態の更新が失敗しました。';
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
      var actEmtId = '';
      var actEmtName = '';
      var actEmtContent1 = '';
      var actEmtContent2 = '';
      var selfScoreTotal1 = 0;
      var selfScoreTotal2 = 0;
      var firstScoreTotal1 = 0;
      var firstScoreTotal2 = 0;
      var secondScoreTotal1 = 0;
      var secondScoreTotal2 = 0;
      var actEmtWeight1 = 0;
      var actEmtWeight2 = 0;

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
            selfScoreTotal1 = this.items[i].SELF_SCORE_TOTAL;
            firstScoreTotal1 = this.items[i].FIRST_SCORE_TOTAL;
            secondScoreTotal1 = this.items[i].SECOND_SCORE;
            actEmtWeight1 = this.items[i].ACT_EMT_WEIGHT;
          } else {
            actEmtContent2 = this.items[i].ACT_EMT_CONTENT;
            selfScoreTotal2 = this.items[i].SELF_SCORE_TOTAL;
            firstScoreTotal2 = this.items[i].FIRST_SCORE_TOTAL;
            secondScoreTotal2 = this.items[i].SECOND_SCORE;
            actEmtWeight2 = this.items[i].ACT_EMT_WEIGHT;
          }
        }
      }

      this.$refs.edit.open(
        this.goalId,
        this.userId,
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
        this.actEmtGoalVal,
        this.humanPowerTitle,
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

          // 人間力タイトル
          this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;
          // 人間力比率
          this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
          // 行動要素目標値
          this.actEmtGoalVal = Number(response.data[0].ACT_EMT_GOAL_VAL);

          // 状態
          this.evalStatus = response.data[0].EVAL_STATUS;

          // 活性制御
          if (
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SECOND_WAIT ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_SECOND_DURING ||
            response.data[0].EVAL_STATUS == config.EVAL_STATUS_COMPLETE
          ) {
            // 5:二次評価待ち、6:二次評価中の場合、7:完了のみ編集許可
            this.isEdit = true;
          } else {
            // 上記以外は、編集不可
            this.isEdit = false;
          }

          this.items = [];
          // 評価点合計の初期化
          this.humanPowerScore = 0;

          // 目標データ取得
          // 行動要素1-1
          if (response.data[0].ACT_EMT_1_CONTENT1 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt1Goal1EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_1_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_1_WEIGHT1
            );

            var actEmt1_1 = {
              GROUP_ID: 1,
              ORDER: 1,
              ACT_EMT_ID: response.data[0].ACT_EMT_1_ID,
              ACT_EMT_NAME:
                1 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_1_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_1_CONTENT1,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_1_GOAL1_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_1_WEIGHT1),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_1_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt1Goal1EvalScore,
              EVAL_SCORE_SHOW: this.actEmt1Goal1EvalScore.toFixed(1),
            };
            this.items.push(actEmt1_1);
          }
          // 行動要素1-2
          if (response.data[0].ACT_EMT_1_CONTENT2 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt1Goal2EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_1_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_1_WEIGHT2
            );

            var actEmt1_2 = {
              GROUP_ID: 1,
              ORDER: 2,
              ACT_EMT_ID: response.data[0].ACT_EMT_1_ID,
              ACT_EMT_NAME:
                1 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_1_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_1_CONTENT2,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_1_GOAL2_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_1_WEIGHT2),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_1_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt1Goal2EvalScore,
              EVAL_SCORE_SHOW: this.actEmt1Goal2EvalScore.toFixed(1),
            };
            this.items.push(actEmt1_2);
          }

          // 行動要素2-1
          if (response.data[0].ACT_EMT_2_CONTENT1 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt2Goal1EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_2_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_2_WEIGHT1
            );

            var actEmt2_1 = {
              GROUP_ID: 2,
              ORDER: 1,
              ACT_EMT_ID: response.data[0].ACT_EMT_2_ID,
              ACT_EMT_NAME:
                2 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_2_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_2_CONTENT1,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_2_GOAL1_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_2_WEIGHT1),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_2_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt2Goal1EvalScore,
              EVAL_SCORE_SHOW: this.actEmt2Goal1EvalScore.toFixed(1),
            };
            this.items.push(actEmt2_1);
          }
          // 行動要素2-2
          if (response.data[0].ACT_EMT_2_CONTENT2 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt2Goal2EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_2_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_2_WEIGHT2
            );

            var actEmt2_2 = {
              GROUP_ID: 2,
              ORDER: 2,
              ACT_EMT_ID: response.data[0].ACT_EMT_2_ID,
              ACT_EMT_NAME:
                2 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_2_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_2_CONTENT2,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_2_GOAL2_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_2_WEIGHT2),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_2_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt2Goal2EvalScore,
              EVAL_SCORE_SHOW: this.actEmt2Goal2EvalScore.toFixed(1),
            };
            this.items.push(actEmt2_2);
          }
          // 行動要素3-1
          if (response.data[0].ACT_EMT_3_CONTENT1 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt3Goal1EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_3_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_3_WEIGHT1
            );

            var actEmt3_1 = {
              GROUP_ID: 3,
              ORDER: 1,
              ACT_EMT_ID: response.data[0].ACT_EMT_3_ID,
              ACT_EMT_NAME:
                3 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_3_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_3_CONTENT1,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_3_GOAL1_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_3_WEIGHT1),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_3_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt3Goal1EvalScore,
              EVAL_SCORE_SHOW: this.actEmt3Goal1EvalScore.toFixed(1),
            };
            this.items.push(actEmt3_1);
          }
          // 行動要素3-2
          if (response.data[0].ACT_EMT_3_CONTENT2 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt3Goal2EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_3_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_3_WEIGHT2
            );

            var actEmt3_2 = {
              GROUP_ID: 3,
              ORDER: 2,
              ACT_EMT_ID: response.data[0].ACT_EMT_3_ID,
              ACT_EMT_NAME:
                3 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_3_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_3_CONTENT2,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_3_GOAL2_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_3_WEIGHT2),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_3_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt3Goal2EvalScore,
              EVAL_SCORE_SHOW: this.actEmt3Goal2EvalScore.toFixed(1),
            };
            this.items.push(actEmt3_2);
          }

          // 行動要素4-1
          if (response.data[0].ACT_EMT_4_CONTENT1 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt4Goal1EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_4_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_4_WEIGHT1
            );

            var actEmt4_1 = {
              GROUP_ID: 4,
              ORDER: 1,
              ACT_EMT_ID: response.data[0].ACT_EMT_4_ID,
              ACT_EMT_NAME:
                4 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_4_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_4_CONTENT1,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_4_GOAL1_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_4_WEIGHT1),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_4_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt4Goal1EvalScore,
              EVAL_SCORE_SHOW: this.actEmt4Goal1EvalScore.toFixed(1),
            };
            this.items.push(actEmt4_1);
          }
          // 行動要素4-2
          if (response.data[0].ACT_EMT_4_CONTENT2 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt4Goal2EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_4_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_4_WEIGHT2
            );

            var actEmt4_2 = {
              GROUP_ID: 4,
              ORDER: 2,
              ACT_EMT_ID: response.data[0].ACT_EMT_4_ID,
              ACT_EMT_NAME:
                4 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_4_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_4_CONTENT2,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_4_GOAL2_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_4_WEIGHT2),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_4_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt4Goal2EvalScore,
              EVAL_SCORE_SHOW: this.actEmt4Goal2EvalScore.toFixed(1),
            };
            this.items.push(actEmt4_2);
          }

          // 行動要素5-1
          if (response.data[0].ACT_EMT_5_CONTENT1 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt5Goal1EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_5_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_5_WEIGHT1
            );

            var actEmt5_1 = {
              GROUP_ID: 5,
              ORDER: 1,
              ACT_EMT_ID: response.data[0].ACT_EMT_5_ID,
              ACT_EMT_NAME:
                5 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_5_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_5_CONTENT1,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_5_GOAL1_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_5_WEIGHT1),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_5_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt5Goal1EvalScore,
              EVAL_SCORE_SHOW: this.actEmt5Goal1EvalScore.toFixed(1),
            };
            this.items.push(actEmt5_1);
          }
          // 行動要素5-2
          if (response.data[0].ACT_EMT_5_CONTENT2 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt5Goal2EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_5_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_5_WEIGHT2
            );

            var actEmt5_2 = {
              GROUP_ID: 5,
              ORDER: 2,
              ACT_EMT_ID: response.data[0].ACT_EMT_5_ID,
              ACT_EMT_NAME:
                5 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_5_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_5_CONTENT2,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_5_GOAL2_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_5_WEIGHT2),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_5_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt5Goal2EvalScore,
              EVAL_SCORE_SHOW: this.actEmt5Goal2EvalScore.toFixed(1),
            };
            this.items.push(actEmt5_2);
          }

          // 行動要素6-1
          if (response.data[0].ACT_EMT_6_CONTENT1 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt6Goal1EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_6_GOAL1_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_6_WEIGHT1
            );

            var actEmt6_1 = {
              GROUP_ID: 6,
              ORDER: 1,
              ACT_EMT_ID: response.data[0].ACT_EMT_6_ID,
              ACT_EMT_NAME:
                6 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_6_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_6_CONTENT1,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_6_GOAL1_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_6_WEIGHT1),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_6_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt6Goal1EvalScore,
              EVAL_SCORE_SHOW: this.actEmt6Goal1EvalScore.toFixed(1),
            };
            this.items.push(actEmt6_1);
          }
          // 行動要素6-2
          if (response.data[0].ACT_EMT_6_CONTENT2 != config.GOAL_EMPTY_STRING) {
            // 評価点計算
            this.actEmt6Goal2EvalScore = calcActEvlScoreMathFloor(
              response.data[0].ACT_EMT_6_GOAL2_SECOND_SCORE,
              this.actEmtGoalVal,
              response.data[0].ACT_EMT_6_WEIGHT2
            );

            var actEmt6_2 = {
              GROUP_ID: 6,
              ORDER: 2,
              ACT_EMT_ID: response.data[0].ACT_EMT_6_ID,
              ACT_EMT_NAME:
                6 +
                config.ACT_EMT_NAME_ADD_STR +
                response.data[0].ACT_EMT_6_NAME,
              ACT_EMT_CONTENT: response.data[0].ACT_EMT_6_CONTENT2,
              SELF_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL
              ),
              FIRST_SCORE_TOTAL: Number(
                response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL
              ),
              SECOND_SCORE: Number(
                convertInitScoreVal(
                  response.data[0].ACT_EMT_6_GOAL2_SECOND_SCORE
                )
              ),
              ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_6_WEIGHT2),
              ACT_EMT_WEIGHT_SHOW: Number(
                response.data[0].ACT_EMT_6_WEIGHT1
              ).toFixed(1),
              EVAL_SCORE: this.actEmt6Goal2EvalScore,
              EVAL_SCORE_SHOW: this.actEmt6Goal2EvalScore.toFixed(1),
            };
            this.items.push(actEmt6_2);
          }

          // 人間力評価点数合計
          this.humanPowerScore = totalActEvlScoreMathFloor(
            this.actEmt1Goal1EvalScore,
            this.actEmt1Goal2EvalScore,
            this.actEmt2Goal1EvalScore,
            this.actEmt2Goal2EvalScore,
            this.actEmt3Goal1EvalScore,
            this.actEmt3Goal2EvalScore,
            this.actEmt4Goal1EvalScore,
            this.actEmt4Goal2EvalScore,
            this.actEmt5Goal1EvalScore,
            this.actEmt5Goal2EvalScore,
            this.actEmt6Goal1EvalScore,
            this.actEmt6Goal2EvalScore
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
    getTotalSelf(items) {
      let total = 0;
      total = items.reduce((prev, current) => {
        return prev + current.SELF_SCORE_TOTAL;
      }, 0);
      return total;
    },
    getTotalFirst(items) {
      let total = 0;
      total = items.reduce((prev, current) => {
        return prev + current.FIRST_SCORE_TOTAL;
      }, 0);
      return total;
    },
    getTotalSecond(items) {
      let total = 0;
      total = items.reduce((prev, current) => {
        return prev + current.SECOND_SCORE;
      }, 0);
      return total;
    },
    getTotalWeight(items) {
      let total = 0;
      total = items.reduce((prev, current) => {
        return prev + current.ACT_EMT_WEIGHT;
      }, 0);
      return total.toFixed(1);
    },
    getTotalEvalScore(items) {
      let total = 0;
      total = items.reduce((prev, current) => {
        return prev + current.EVAL_SCORE;
      }, 0);
      return total.toFixed(1);
    },
  },
};
</script>
