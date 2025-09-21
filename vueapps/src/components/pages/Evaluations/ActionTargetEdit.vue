<template>
  <v-dialog v-model="dialog" scrollable max-width="600">
    <v-card>
      <v-card-title>
        {{ humanPowerTitle }}評価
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
              <v-col cols="3" class="pt-2 pb-0 pl-1 pr-0">
                <v-select
                  label="自己評価1"
                  v-model="actSelfScore1Element"
                  item-text="label"
                  item-value="value"
                  :items="actSelfScore1Elements"
                  @input="actSelfScore1Select"
                  v-bind:disabled="!isSelf"
                  return-object
                />
              </v-col>
              <v-col cols="9" class="pt-8 pb-0 pl-3 pr-0">
                <p>{{ actSelfExample1 }}</p>
              </v-col>
            </v-row>
            <v-row v-if="isFirst">
              <v-col cols="3" class="pt-0 pb-0 pl-1 pr-0">
                <v-select
                  label="一次評価1"
                  v-model="actFirstScore1Element"
                  item-text="label"
                  item-value="value"
                  :items="actFirstScore1Elements"
                  @input="actFirstScore1Select"
                  return-object
                />
              </v-col>
              <v-col cols="9" class="pt-6 pb-0 pl-3 pr-0">
                <p>{{ actFirstExample1 }}</p>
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
              <v-col cols="3" class="pt-2 pb-0 pl-1 pr-0">
                <v-select
                  label="自己評価2"
                  v-model="actSelfScore2Element"
                  item-text="label"
                  item-value="value"
                  :items="actSelfScore2Elements"
                  @input="actSelfScore2Select"
                  v-bind:disabled="!isSelf"
                  return-object
                />
              </v-col>
              <v-col cols="9" class="pt-8 pb-0 pl-3 pr-0">
                <p>{{ actSelfExample2 }}</p>
              </v-col>
            </v-row>
            <v-row v-if="isFirst">
              <v-col cols="3" class="pt-0 pb-0 pl-1 pr-0">
                <v-select
                  label="一次評価2"
                  v-model="actFirstScore2Element"
                  item-text="label"
                  item-value="value"
                  :items="actFirstScore2Elements"
                  @input="actFirstScore2Select"
                  return-object
                />
              </v-col>
              <v-col cols="9" class="pt-6 pb-0 pl-3 pr-0">
                <p>{{ actFirstExample2 }}</p>
              </v-col>
            </v-row>
            <v-row>
              <v-col>
                <Button @click="erntry_confirm" color="primary"
                  >評価設定</Button
                >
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
        <DialogMessage ref="dialog" />
      </v-card-text>
    </v-card>
  </v-dialog>
</template>

<script>
import ConfirmDialog from '@/components/Common/ConfirmMessage.vue';
import config from '../../../const.js';

export default {
  components: {
    ConfirmDialog,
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
    goalId: '',
    userId: '',
    periodId: '',
    evalKind: '',
    actEmtId: '',
    actEmtName: '',
    actEmtContent1: '',
    actEmtContent2: '',
    actSelfScore1: '',
    actSelfScore2: '',
    actFirstScore1: '',
    actFirstScore2: '',
    actSelfExample1: '',
    actSelfExample2: '',
    actFirstExample1: '',
    actFirstExample2: '',
    isSelf: true,
    isFirst: true,
    actSelfScore1Elements: [],
    actSelfScore2Elements: [],
    actFirstScore1Elements: [],
    actFirstScore2Elements: [],
    actSelfScore1Element: { value: '', label: '' },
    actSelfScore2Element: { value: '', label: '' },
    actFirstScore1Element: { value: '', label: '' },
    actFirstScore2Element: { value: '', label: '' },

    evalNoCurrentSelf: 0,
    evalNoCurrentFirst: 0,
    evalStatus: '',

    symbolMark1: '',
    symbolMark2: '',
    symbolMark3: '',
    symbolMark4: '',
    symbolMark5: '',
    symbolPoint1: 0,
    symbolPoint2: 0,
    symbolPoint3: 0,
    symbolPoint4: 0,
    symbolPoint5: 0,
    symbolExample1: '',
    symbolExample2: '',
    symbolExample3: '',
    symbolExample4: '',
    symbolExample5: '',
    symbolExpiration1: '',
    symbolExpiration2: '',
    symbolExpiration3: '',
    symbolExpiration4: '',
    symbolExpiration5: '',
  }),
  methods: {
    open(
      goalId,
      userId,
      periodId,
      evalKind,
      groupId,
      actEmtId,
      actEmtName,
      actEmtContent1,
      actEmtContent2,
      actSelfScore1,
      actSelfScore2,
      actFirstScore1,
      actFirstScore2,
      evalNoCurrentSelf,
      evalNoCurrentFirst,
      evalStatus,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolExample1,
      symbolExample2,
      symbolExample3,
      symbolExample4,
      symbolExample5,
      symbolExpiration1,
      symbolExpiration2,
      symbolExpiration3,
      symbolExpiration4,
      symbolExpiration5,
      humanPowerTitle
    ) {
      // 初期化
      this.goalId = goalId;
      this.userId = userId;
      this.periodId = periodId;
      this.loading = false;

      this.humanPowerTitle = humanPowerTitle;
      this.humanPowerTitleMsg = humanPowerTitle + config.MESSAGE_EDIT;

      this.evalKind = evalKind;
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価
        this.isSelf = true;
        this.isFirst = false;
      } else if (this.evalKind == config.EVAL_KIND_FIRST) {
        // 一次評価
        this.isSelf = false;
        this.isFirst = true;
      }

      this.evalStatus = evalStatus;

      this.dialog = true;
      this.actSelfScore1Element = { label: '', value: '' };
      this.actSelfScore2Element = { label: '', value: '' };
      this.actFirstScore1Element = { label: '', value: '' };
      this.actFirstScore2Element = { label: '', value: '' };

      this.groupId = groupId;
      this.actEmtId = actEmtId;
      this.actEmtName = groupId + '. ' + actEmtName;
      this.actEmtContent1 = actEmtContent1;
      this.actEmtContent2 = actEmtContent2;
      this.actSelfScore1 = actSelfScore1;
      this.actSelfScore2 = actSelfScore2;
      this.actFirstScore1 = actFirstScore1;
      this.actFirstScore2 = actFirstScore2;

      this.actSelfScore1Element.value = actSelfScore1;
      this.actSelfScore2Element.value = actSelfScore2;
      this.actFirstScore1Element.value = actFirstScore1;
      this.actFirstScore2Element.value = actFirstScore2;

      this.evalNoCurrentSelf = evalNoCurrentSelf;
      this.evalNoCurrentFirst = evalNoCurrentFirst;

      // 評価記号設定
      this.symbolMark1 = symbolMark1;
      this.symbolMark2 = symbolMark2;
      this.symbolMark3 = symbolMark3;
      this.symbolMark4 = symbolMark4;
      this.symbolMark5 = symbolMark5;
      this.symbolPoint1 = symbolPoint1;
      this.symbolPoint2 = symbolPoint2;
      this.symbolPoint3 = symbolPoint3;
      this.symbolPoint4 = symbolPoint4;
      this.symbolPoint5 = symbolPoint5;
      this.symbolExample1 = symbolExample1;
      this.symbolExample2 = symbolExample2;
      this.symbolExample3 = symbolExample3;
      this.symbolExample4 = symbolExample4;
      this.symbolExample5 = symbolExample5;
      this.symbolExpiration1 = symbolExpiration1;
      this.symbolExpiration2 = symbolExpiration2;
      this.symbolExpiration3 = symbolExpiration3;
      this.symbolExpiration4 = symbolExpiration4;
      this.symbolExpiration5 = symbolExpiration5;

      this.settingPointElements();
      this.actSelfScore1Elements.value = actSelfScore1;
      this.actSelfScore2Elements.value = actSelfScore2;
      this.actFirstScore1Elements.value = actFirstScore1;
      this.actFirstScore2Elements.value = actFirstScore2;

      // 凡例設定
      this.actSelfExample1 = this.makeSymbolExample(actSelfScore1);
      this.actSelfExample2 = this.makeSymbolExample(actSelfScore2);
      this.actFirstExample1 = this.makeSymbolExample(actFirstScore1);
      this.actFirstExample2 = this.makeSymbolExample(actFirstScore2);

      return new Promise((resolve, reject) => {
        this.resolve = resolve;
        this.reject = reject;
      });
    },
    actSelfScore1Select() {
      var point = this.actSelfScore1Element.value;
      this.actSelfExample1 = this.makeSymbolExample(point);
    },
    actSelfScore2Select() {
      var point = this.actSelfScore2Element.value;
      this.actSelfExample2 = this.makeSymbolExample(point);
    },
    actFirstScore1Select() {
      var point = this.actFirstScore1Element.value;
      this.actFirstExample1 = this.makeSymbolExample(point);
    },
    actFirstScore2Select() {
      var point = this.actFirstScore2Element.value;
      this.actFirstExample2 = this.makeSymbolExample(point);
    },
    erntry_confirm() {
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価の場合
        if (this.actSelfScore1Element.value == config.GOAL_INIT_VAL) {
          this.$refs.dialog.open(
            'info',
            '自己評価1が選択されていません。自己評価1を選択して下さい。'
          );
          return;
        }
        if (
          this.actEmtContent2 &&
          this.actSelfScore2Element.value == config.GOAL_INIT_VAL
        ) {
          this.$refs.dialog.open(
            'info',
            '自己評価2が選択されていません。自己評価2を選択して下さい。'
          );
          return;
        }
      } else if (this.evalKind == config.EVAL_KIND_FIRST) {
        // 一次評価の場合
        if (this.actFirstScore1Element.value == config.GOAL_INIT_VAL) {
          this.$refs.dialog.open(
            'info',
            '一次評価1が選択されていません。一次評価1を選択して下さい。'
          );
          return;
        }
        if (
          this.actEmtContent2 &&
          this.actFirstScore2Element.value == config.GOAL_INIT_VAL
        ) {
          this.$refs.dialog.open(
            'info',
            '一次評価2が選択されていません。一次評価2を選択して下さい。'
          );
          return;
        }
      }

      // 評価設定
      this.editEvaluationInfo();
    },
    editEvaluationInfo() {
      // 評価設定
      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価の場合
        this.actSelfScore1 = this.actSelfScore1Element.value;
        // 自己評価中の場合、一次評価に自己評価と同じ値を設定
        if (
          this.evalStatus == config.EVAL_STATUS_SELF_WAIT ||
          this.evalStatus == config.EVAL_STATUS_SELF_DURING
        ) {
          this.actFirstScore1 = this.actSelfScore1;
        }

        if (this.actEmtContent2) {
          // 行動内容2が登録されている場合
          this.actSelfScore2 = this.actSelfScore2Element.value;
          // 自己評価中の場合、一次評価に自己評価と同じ値を設定
          if (
            this.evalStatus == config.EVAL_STATUS_SELF_WAIT ||
            this.evalStatus == config.EVAL_STATUS_SELF_DURING
          ) {
            this.actFirstScore2 = this.actSelfScore2;
          }
        } else {
          // 行動内容2が登録されていない場合
          this.actSelfScore2 = config.GOAL_INIT_VAL;
          this.actFirstScore2 = config.GOAL_INIT_VAL;
        }
      } else {
        // 一次評価の場合
        this.actSelfScore1 = this.actSelfScore1Element.value;
        this.actFirstScore1 = this.actFirstScore1Element.value;
        if (this.actEmtContent2) {
          // 行動内容2が登録されている場合
          this.actSelfScore2 = this.actSelfScore2Element.value;
          this.actFirstScore2 = this.actFirstScore2Element.value;
        } else {
          // 行動内容2が登録されていない場合
          this.actSelfScore2 = config.GOAL_INIT_VAL;
          this.actFirstScore2 = config.GOAL_INIT_VAL;
        }
      }

      // 設定値を親画面に渡す
      this.resolve(true);
      this.dialog = false;
      this.$emit(
        'edit',
        this.groupId,
        this.actSelfScore1,
        this.actSelfScore2,
        this.actFirstScore1,
        this.actFirstScore2
      );
    },

    makeSymbolExample(point) {
      var exampleStr = '';
      if (
        point == this.symbolPoint1 &&
        this.symbolExpiration1 == config.USE_IN
      ) {
        exampleStr =
          '(' + this.symbolExample1 + ') = ' + this.symbolPoint1 + '点';
      } else if (
        point == this.symbolPoint2 &&
        this.symbolExpiration2 == config.USE_IN
      ) {
        exampleStr =
          '(' + this.symbolExample2 + ') = ' + this.symbolPoint2 + '点';
      } else if (
        point == this.symbolPoint3 &&
        this.symbolExpiration3 == config.USE_IN
      ) {
        exampleStr =
          '(' + this.symbolExample3 + ') = ' + this.symbolPoint3 + '点';
      } else if (
        point == this.symbolPoint4 &&
        this.symbolExpiration4 == config.USE_IN
      ) {
        exampleStr =
          '(' + this.symbolExample4 + ') = ' + this.symbolPoint4 + '点';
      } else if (
        point == this.symbolPoint5 &&
        this.symbolExpiration5 == config.USE_IN
      ) {
        exampleStr =
          '(' + this.symbolExample5 + ') = ' + this.symbolPoint5 + '点';
      }
      return exampleStr;
    },
    settingPointElements() {
      // 評価記号1
      if (this.symbolExpiration1 == config.USE_IN) {
        var itemSelf1_1 = {
          label: this.symbolMark1,
          value: this.symbolPoint1,
        };
        var itemSelf1_2 = {
          label: this.symbolMark1,
          value: this.symbolPoint1,
        };
        var itemFirst1_1 = {
          label: this.symbolMark1,
          value: this.symbolPoint1,
        };
        var itemFirst1_2 = {
          label: this.symbolMark1,
          value: this.symbolPoint1,
        };
        this.actSelfScore1Elements.push(itemSelf1_1);
        this.actSelfScore2Elements.push(itemSelf1_2);
        this.actFirstScore1Elements.push(itemFirst1_1);
        this.actFirstScore2Elements.push(itemFirst1_2);
      }
      // 評価記号2
      if (this.symbolExpiration2 == config.USE_IN) {
        var itemSelf2_1 = {
          label: this.symbolMark2,
          value: this.symbolPoint2,
        };
        var itemSelf2_2 = {
          label: this.symbolMark2,
          value: this.symbolPoint2,
        };
        var itemFirst2_1 = {
          label: this.symbolMark2,
          value: this.symbolPoint2,
        };
        var itemFirst2_2 = {
          label: this.symbolMark2,
          value: this.symbolPoint2,
        };
        this.actSelfScore1Elements.push(itemSelf2_1);
        this.actSelfScore2Elements.push(itemSelf2_2);
        this.actFirstScore1Elements.push(itemFirst2_1);
        this.actFirstScore2Elements.push(itemFirst2_2);
      }
      // 評価記号3
      if (this.symbolExpiration3 == config.USE_IN) {
        var itemSelf3_1 = {
          label: this.symbolMark3,
          value: this.symbolPoint3,
        };
        var itemSelf3_2 = {
          label: this.symbolMark3,
          value: this.symbolPoint3,
        };
        var itemFirst3_1 = {
          label: this.symbolMark3,
          value: this.symbolPoint3,
        };
        var itemFirst3_2 = {
          label: this.symbolMark3,
          value: this.symbolPoint3,
        };
        this.actSelfScore1Elements.push(itemSelf3_1);
        this.actSelfScore2Elements.push(itemSelf3_2);
        this.actFirstScore1Elements.push(itemFirst3_1);
        this.actFirstScore2Elements.push(itemFirst3_2);
      }
      // 評価記号4
      if (this.symbolExpiration4 == config.USE_IN) {
        var itemSelf4_1 = {
          label: this.symbolMark4,
          value: this.symbolPoint4,
        };
        var itemSelf4_2 = {
          label: this.symbolMark4,
          value: this.symbolPoint4,
        };
        var itemFirst4_1 = {
          label: this.symbolMark4,
          value: this.symbolPoint4,
        };
        var itemFirst4_2 = {
          label: this.symbolMark4,
          value: this.symbolPoint4,
        };
        this.actSelfScore1Elements.push(itemSelf4_1);
        this.actSelfScore2Elements.push(itemSelf4_2);
        this.actFirstScore1Elements.push(itemFirst4_1);
        this.actFirstScore2Elements.push(itemFirst4_2);
      }
      // 評価記号5
      if (this.symbolExpiration5 == config.USE_IN) {
        var itemSelf5_1 = {
          label: this.symbolMark5,
          value: this.symbolPoint5,
        };
        var itemSelf5_2 = {
          label: this.symbolMark5,
          value: this.symbolPoint5,
        };
        var itemFirst5_1 = {
          label: this.symbolMark5,
          value: this.symbolPoint5,
        };
        var itemFirst5_2 = {
          label: this.symbolMark5,
          value: this.symbolPoint5,
        };
        this.actSelfScore1Elements.push(itemSelf5_1);
        this.actSelfScore2Elements.push(itemSelf5_2);
        this.actFirstScore1Elements.push(itemFirst5_1);
        this.actFirstScore2Elements.push(itemFirst5_2);
      }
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
