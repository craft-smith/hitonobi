<template>
  <div class="sheet padding-10mm">
    <div align="center">
      <h3>[{{ periodName }}] Hitonobi人事考課</h3>
    </div>
    <table border="0">
      <tr>
        <td width="300" align="left">所属部署 : {{ departmentName }}</td>
        <td width="10" rowspan="2">&nbsp;</td>
        <td width="500" rowspan="2" align="center">
          <table
            border="0"
            cellpadding="0"
            cellspacing="0"
            class="table_style"
            style="border-bottom: none"
          >
            <tr>
              <th colspan="5">職級</th>
            </tr>
            <tr v-if="isUserRankTop" style="border-bottom: solid 1px #000000">
              <td class="rank_padding rank_td_select">{{ userRankNameTop }}</td>
              <td class="rank_padding">{{ userRankNameM }}</td>
              <td class="rank_padding">{{ userRankNameS }}</td>
              <td class="rank_padding">{{ userRankNameJ }}</td>
              <td class="rank_padding">{{ userRankNameE }}</td>
            </tr>
            <tr v-if="isUserRankM" style="border-bottom: solid 1px #000000">
              <td class="rank_padding">{{ userRankNameTop }}</td>
              <td class="rank_padding rank_td_select">{{ userRankNameM }}</td>
              <td class="rank_padding">{{ userRankNameS }}</td>
              <td class="rank_padding">{{ userRankNameJ }}</td>
              <td class="rank_padding">{{ userRankNameE }}</td>
            </tr>
            <tr v-if="isUserRankS" style="border-bottom: solid 1px #000000">
              <td class="rank_padding">{{ userRankNameTop }}</td>
              <td class="rank_padding">{{ userRankNameM }}</td>
              <td class="rank_padding rank_td_select">{{ userRankNameS }}</td>
              <td class="rank_padding">{{ userRankNameJ }}</td>
              <td class="rank_padding">{{ userRankNameE }}</td>
            </tr>
            <tr v-if="isUserRankJ" style="border-bottom: solid 1px #000000">
              <td class="rank_padding">{{ userRankNameTop }}</td>
              <td class="rank_padding">{{ userRankNameM }}</td>
              <td class="rank_padding">{{ userRankNameS }}</td>
              <td class="rank_padding rank_td_select">{{ userRankNameJ }}</td>
              <td class="rank_padding">{{ userRankNameE }}</td>
            </tr>
            <tr v-if="isUserRankE" style="border-bottom: solid 1px #000000">
              <td class="rank_padding">{{ userRankNameTop }}</td>
              <td class="rank_padding">{{ userRankNameM }}</td>
              <td class="rank_padding">{{ userRankNameS }}</td>
              <td class="rank_padding">{{ userRankNameJ }}</td>
              <td class="rank_padding rank_td_select">{{ userRankNameE }}</td>
            </tr>
          </table>
        </td>
        <td width="10" rowspan="2">&nbsp;</td>
        <td
          v-if="isTemplate"
          width="300"
          align="right"
          style="padding-right: 60px"
        >
          最終更新日 : {{ lastUpdateDate }}
        </td>
        <td v-if="!isTemplate" width="300" align="right">
          最終更新日 : {{ lastUpdateDate }}
        </td>
      </tr>
      <tr>
        <td align="left">氏名 : {{ userName }}</td>
        <td v-if="isTemplate" align="right" style="padding-right: 60px">
          最終面談日 : {{ lastInterviewDate }}
        </td>
        <td v-if="!isTemplate" align="right">
          最終面談日 : {{ lastInterviewDate }}
        </td>
      </tr>
    </table>
    <v-divider></v-divider>
    <v-row v-if="evalStatus == '7'">
      <v-col cols="12" class="pt-5 pb-0 pl-5 pr-0 mb-n2">
        <p>Hitonobiの評価は以下となります。</p>
      </v-col>
    </v-row>
    <v-row v-if="evalStatus == '7' && humanPowerRate > 0">
      <v-col cols="12" class="pt-0 pb-3 pl-5 pr-0">
        <h2>
          {{ humanPowerScore
          }}<small
            >点({{ humanPowerTitle }} : {{ humanPowerRate }}点満点)</small
          >
          + {{ challengePowerScore
          }}<small
            >点({{ challengeGoalTitle }} : {{ challengeGoalRate }}点満点)</small
          >
          = <strong style="color: red">{{ evaluationScore }}</strong
          ><small style="padding-right: 30px">点(100点満点)</small>
          <small>評価：</small
          ><strong style="color: red; text-align: left">{{
            rankSettingNameUser
          }}</strong>
        </h2>
      </v-col>
    </v-row>
    <v-row v-if="evalStatus == '7' && humanPowerRate == 0">
      <v-col cols="12" class="pt-0 pb-3 pl-5 pr-0">
        <h2>
          <strong style="color: red">{{ evaluationScore }}</strong
          ><small style="padding-right: 30px"> 点(100点満点)</small>
          <small>評価：</small
          ><strong style="color: red; text-align: left">{{
            rankSettingNameUser
          }}</strong>
        </h2>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-2 pb-0 pl-3 pr-0">
        <h3>・{{ totalGoal1Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-3 pr-6">
            <small
              ><p v-html="totalGoal1Content" class="total_content new_line"></p
            ></small>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0 mt-n3">
        <h3>・{{ totalGoal2Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-3 pr-6">
            <small
              ><p v-html="totalGoal2Content" class="total_content new_line"></p
            ></small>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0 mt-n3">
        <h3>・{{ totalGoal3Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-3 pr-6">
            <small
              ><p v-html="totalGoal3Content" class="total_content new_line"></p
            ></small>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <div v-if="isShowAct">
      <v-row>
        <v-col class="pt-0 pb-2 pl-3 pr-5 mt-n2 mb-n1">
          <h3>・{{ humanPowerTitle }}</h3>
        </v-col>
      </v-row>
      <v-row class="text-right pt-0 pb-0 pl-0 pr-8 mt-n6 mb-n3">
        <v-col class="pa-0">
          <p>
            <small>{{ actExample }}</small>
          </p>
        </v-col>
      </v-row>
      <table
        border="0"
        cellpadding="0"
        cellspacing="0"
        class="table_style new_line"
        style="border-bottom: none"
      >
        <tr style="border-right: solid 1px #000000">
          <th rowspan="2" width="64px">項目</th>
          <th rowspan="2" width="335px">内容</th>
          <th colspan="2">{{ evalMonthOnly1 }}</th>
          <th colspan="2">{{ evalMonthOnly2 }}</th>
          <th colspan="2">{{ evalMonthOnly3 }}</th>
          <th colspan="2">{{ evalMonthOnly4 }}</th>
          <th colspan="2">{{ evalMonthOnly5 }}</th>
          <th colspan="2">{{ evalMonthOnly6 }}</th>
          <th colspan="2">{{ evalMonthOnly7 }}</th>
          <th colspan="2">{{ evalMonthOnly8 }}</th>
          <th colspan="2">{{ evalMonthOnly9 }}</th>
          <th colspan="2">{{ evalMonthOnly10 }}</th>
          <th colspan="2">{{ evalMonthOnly11 }}</th>
          <th colspan="2">{{ evalMonthOnly12 }}</th>
          <th colspan="2">合計<br />({{ actEmtGoalVal }}点満点)</th>
          <th rowspan="2" width="64px">2次評価</th>
          <th rowspan="2" width="50px">ウェイト</th>
          <th rowspan="2" width="64px">評価点数<br />(小数点第2より切捨)</th>
        </tr>
        <tr>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
          <th width="28px">自己</th>
          <th width="28px">一次</th>
        </tr>
        <!-- 行動要素1 -->
        <tr v-if="isShowActEmt1Name && isShowActEmt1Content2">
          <td rowspan="2" align="center">{{ actEmt1Name }}</td>
          <td><p v-html="actEmt1Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt1_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt1_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt1Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt1Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt1Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt1Name && !isShowActEmt1Content2">
          <td align="center">{{ actEmt1Name }}</td>
          <td><p v-html="actEmt1Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt1_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt1_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt1_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt1_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt1Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt1Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt1Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt1Name && isShowActEmt1Content2">
          <td><p v-html="actEmt1Content2" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt1_2[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt1_2[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt1_2[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt1_2[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt1Goal2SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt1Weight2 }}</td>
          <td class="num_padding" align="right">{{ actEmt1Goal2CalcScore }}</td>
        </tr>
        <!-- 行動要素2 -->
        <tr v-if="isShowActEmt2Name && isShowActEmt2Content2">
          <td rowspan="2" align="center">{{ actEmt2Name }}</td>
          <td><p v-html="actEmt2Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_12'] }}</td>
          <td align="right">{{ itemsActEmt2_1[0]['ACT_SCORE_TOTAL'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt2_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt2Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt2Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt2Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt2Name && !isShowActEmt2Content2">
          <td align="center">{{ actEmt2Name }}</td>
          <td><p v-html="actEmt2Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt2_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt2_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt2_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt2_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt2Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt2Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt2Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt2Name && isShowActEmt2Content2">
          <td><p v-html="actEmt2Content2" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt2_2[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt2_2[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt2_2[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt2_2[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt2Goal2SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt2Weight2 }}</td>
          <td class="num_padding" align="right">{{ actEmt2Goal2CalcScore }}</td>
        </tr>
        <!-- 行動要素3 -->
        <tr v-if="isShowActEmt3Name && isShowActEmt3Content2">
          <td rowspan="2" align="center">{{ actEmt3Name }}</td>
          <td><p v-html="actEmt3Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt3_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt3_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt3Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt3Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt3Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt3Name && !isShowActEmt3Content2">
          <td align="center">{{ actEmt3Name }}</td>
          <td><p v-html="actEmt3Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt3_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt3_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt3_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt3_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt3Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt3Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt3Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt3Name && isShowActEmt3Content2">
          <td><p v-html="actEmt3Content2" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt3_2[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt3_2[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt3_2[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt3_2[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt3Goal2SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt3Weight2 }}</td>
          <td class="num_padding" align="right">{{ actEmt3Goal2CalcScore }}</td>
        </tr>
        <!-- 行動要素4 -->
        <tr v-if="isShowActEmt4Name && isShowActEmt4Content2">
          <td rowspan="2" align="center">{{ actEmt4Name }}</td>
          <td><p v-html="actEmt4Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt4_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt4_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt4Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt4Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt4Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt4Name && !isShowActEmt4Content2">
          <td align="center">{{ actEmt4Name }}</td>
          <td><p v-html="actEmt4Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt4_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt4_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt4_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt4_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt4Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt4Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt4Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt4Name && isShowActEmt4Content2">
          <td><p v-html="actEmt4Content2" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt4_2[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt4_2[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt4_2[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt4_2[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt4Goal2SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt4Weight2 }}</td>
          <td class="num_padding" align="right">{{ actEmt4Goal2CalcScore }}</td>
        </tr>
        <!-- 行動要素5 -->
        <tr v-if="isShowActEmt5Name && isShowActEmt5Content2">
          <td rowspan="2" align="center">{{ actEmt5Name }}</td>
          <td><p v-html="actEmt5Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt5_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt5_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt5Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt5Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt5Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt5Name && !isShowActEmt5Content2">
          <td align="center">{{ actEmt5Name }}</td>
          <td><p v-html="actEmt5Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt5_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt5_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt5_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt5_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt5Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt5Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt5Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt5Name && isShowActEmt5Content2">
          <td><p v-html="actEmt5Content2" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt5_2[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt5_2[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt5_2[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt5_2[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt5Goal2SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt5Weight2 }}</td>
          <td class="num_padding" align="right">{{ actEmt5Goal2CalcScore }}</td>
        </tr>
        <!-- 行動要素6 -->
        <tr v-if="isShowActEmt6Name && isShowActEmt6Content2">
          <td rowspan="2" align="center">{{ actEmt6Name }}</td>
          <td><p v-html="actEmt6Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt6_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt6_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt6Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt6Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt6Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt6Name && !isShowActEmt6Content2">
          <td align="center">{{ actEmt6Name }}</td>
          <td><p v-html="actEmt6Content1" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt6_1[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt6_1[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt6_1[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt6_1[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt6Goal1SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt6Weight1 }}</td>
          <td class="num_padding" align="right">{{ actEmt6Goal1CalcScore }}</td>
        </tr>
        <tr v-if="isShowActEmt6Name && isShowActEmt6Content2">
          <td><p v-html="actEmt6Content2" class="mb-n3"></p></td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_1'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_2'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_3'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_4'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_5'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_6'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_7'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_8'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_9'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_10'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_11'] }}</td>
          <td align="center">{{ itemsActEmt6_2[0]['ACT_SCORE_12'] }}</td>
          <td align="center">{{ itemsActEmt6_2[1]['ACT_SCORE_12'] }}</td>
          <td class="num_padding" align="right">
            {{ itemsActEmt6_2[0]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ itemsActEmt6_2[1]['ACT_SCORE_TOTAL'] }}
          </td>
          <td class="num_padding" align="right">
            {{ actEmt6Goal2SecondScore }}
          </td>
          <td class="num_padding" align="right">{{ actEmt6Weight2 }}</td>
          <td class="num_padding" align="right">{{ actEmt6Goal2CalcScore }}</td>
        </tr>
        <tr>
          <td colspan="28" style="border-left: none"></td>
          <td
            colspan="2"
            align="center"
            style="border-bottom: solid 1px #000000"
          >
            合計<br />({{ humanPowerRate }}点満点)
          </td>
          <td
            align="right"
            class="num_padding"
            style="border-bottom: solid 1px #000000"
          >
            <strong>{{ humanPowerScore }}</strong>
          </td>
        </tr>
      </table>
    </div>
    <v-row>
      <v-col class="pt-2 pb-2 pl-3 pr-5">
        <h3>・{{ challengeGoalTitle }}</h3>
      </v-col>
    </v-row>
    <v-row class="text-right pt-0 pb-0 pl-0 pr-8 mt-n6 mb-n3">
      <v-col class="pa-0">
        <small
          ><p v-html="chgExample" style="padding: 0px 0px 0px 0px"></p
        ></small>
      </v-col>
    </v-row>
    <table
      border="0"
      cellpadding="0"
      cellspacing="0"
      class="table_style new_line"
      style="border-bottom: none"
    >
      <tr>
        <th width="417px">先月の個別目標・タスク</th>
        <th width="54px">{{ evalMonthOnly1 }}</th>
        <th width="54px">{{ evalMonthOnly2 }}</th>
        <th width="54px">{{ evalMonthOnly3 }}</th>
        <th width="54px">{{ evalMonthOnly4 }}</th>
        <th width="54px">{{ evalMonthOnly5 }}</th>
        <th width="54px">{{ evalMonthOnly6 }}</th>
        <th width="54px">{{ evalMonthOnly7 }}</th>
        <th width="54px">{{ evalMonthOnly8 }}</th>
        <th width="54px">{{ evalMonthOnly9 }}</th>
        <th width="54px">{{ evalMonthOnly10 }}</th>
        <th width="54px">{{ evalMonthOnly11 }}</th>
        <th width="54px">{{ evalMonthOnly12 }}</th>
        <th width="54px">最終</th>
        <th width="54px">目標数</th>
        <th width="64px">2次評価</th>
        <th width="53px">ウェイト</th>
        <th width="64px">評価点数<br />(小数点第2より切捨)</th>
      </tr>
      <tr>
        <td><p v-html="chgContent1" class="mb-n3"></p></td>
        <td class="num_padding" align="right">{{ chgGoal1Score1 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score2 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score3 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score4 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score5 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score6 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score7 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score8 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score9 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score10 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score11 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Score12 }}</td>
        <td class="num_padding" align="right">{{ chgGoal1Total }}</td>
        <td class="num_padding" align="right">{{ chgGoalGoalVal1 }}</td>
        <td class="num_padding" align="right">{{ chgGoalSecondScore1 }}</td>
        <td class="num_padding" align="right">{{ chgWeight1 }}</td>
        <td class="num_padding" align="right">{{ chgGoalCalcScore1 }}</td>
      </tr>
      <tr>
        <td><p v-html="chgContent2" class="mb-n3"></p></td>
        <td class="num_padding" align="right">{{ chgGoal2Score1 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score2 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score3 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score4 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score5 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score6 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score7 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score8 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score9 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score10 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score11 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Score12 }}</td>
        <td class="num_padding" align="right">{{ chgGoal2Total }}</td>
        <td class="num_padding" align="right">{{ chgGoalGoalVal2 }}</td>
        <td class="num_padding" align="right">{{ chgGoalSecondScore2 }}</td>
        <td class="num_padding" align="right">{{ chgWeight2 }}</td>
        <td class="num_padding" align="right">{{ chgGoalCalcScore2 }}</td>
      </tr>
      <tr>
        <td><p v-html="chgContent3" class="mb-n3"></p></td>
        <td class="num_padding" align="right">{{ chgGoal3Score1 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score2 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score3 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score4 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score5 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score6 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score7 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score8 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score9 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score10 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score11 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Score12 }}</td>
        <td class="num_padding" align="right">{{ chgGoal3Total }}</td>
        <td class="num_padding" align="right">{{ chgGoalGoalVal3 }}</td>
        <td class="num_padding" align="right">{{ chgGoalSecondScore3 }}</td>
        <td class="num_padding" align="right">{{ chgWeight3 }}</td>
        <td class="num_padding" align="right">{{ chgGoalCalcScore3 }}</td>
      </tr>
      <tr>
        <td><p v-html="chgContent4" class="mb-n3"></p></td>
        <td class="num_padding" align="right">{{ chgGoal4Score1 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score2 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score3 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score4 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score5 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score6 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score7 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score8 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score9 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score10 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score11 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Score12 }}</td>
        <td class="num_padding" align="right">{{ chgGoal4Total }}</td>
        <td class="num_padding" align="right">{{ chgGoalGoalVal4 }}</td>
        <td class="num_padding" align="right">{{ chgGoalSecondScore4 }}</td>
        <td class="num_padding" align="right">{{ chgWeight4 }}</td>
        <td class="num_padding" align="right">{{ chgGoalCalcScore4 }}</td>
      </tr>
      <tr>
        <td colspan="15" style="border-left: none"></td>
        <td colspan="2" align="center" style="border-bottom: solid 1px #000000">
          合計<br />({{ challengeGoalRate }}点満点)
        </td>
        <td
          align="right"
          class="num_padding"
          style="border-bottom: solid 1px #000000"
        >
          <strong>{{ challengePowerScore }}</strong>
        </td>
      </tr>
      <tr style="border-right: none">
        <td colspan="17" height="5px" style="border: none"></td>
      </tr>
      <tr>
        <td colspan="15" style="border: none"></td>
        <td colspan="2" align="center" style="border-bottom: solid 1px #000000">
          合計<br />(100点満点)
        </td>
        <td
          align="right"
          class="num_padding"
          style="border-bottom: solid 1px #000000"
        >
          <strong style="color: red">{{ evaluationScore }}</strong>
        </td>
      </tr>
    </table>
    <div class="pagebreak"></div>
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-5">
        <h3>・{{ commentTitle }}</h3>
      </v-col>
    </v-row>
    <table
      border="0"
      cellpadding="0"
      cellspacing="0"
      class="table_style new_line"
      style="border-bottom: none"
    >
      <tr>
        <th>評価年月</th>
        <th colspan="2">自己</th>
        <th colspan="2">管理者</th>
      </tr>
      <!-- 1カ月目 -->
      <tr v-if="isTaskContent1">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth1 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content1 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content1 }}</td>
      </tr>
      <tr v-if="isTaskContent1">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content1 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content1 }}</td>
      </tr>
      <tr v-if="isTaskContent1" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content1 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content1 }}</td>
      </tr>
      <!-- 2カ月目 -->
      <tr v-if="isTaskContent2">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth2 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content2 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content2 }}</td>
      </tr>
      <tr v-if="isTaskContent2">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content2 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content2 }}</td>
      </tr>
      <tr v-if="isTaskContent2" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content2 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content2 }}</td>
      </tr>
      <!-- 3カ月目 -->
      <tr v-if="isTaskContent3">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth3 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content3 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content3 }}</td>
      </tr>
      <tr v-if="isTaskContent3">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content3 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content3 }}</td>
      </tr>
      <tr v-if="isTaskContent3" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content3 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content3 }}</td>
      </tr>
      <!-- 4カ月目 -->
      <tr v-if="isTaskContent4">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth4 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content4 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content4 }}</td>
      </tr>
      <tr v-if="isTaskContent4">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content4 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content4 }}</td>
      </tr>
      <tr v-if="isTaskContent4" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content4 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content4 }}</td>
      </tr>
      <!-- 5カ月目 -->
      <tr v-if="isTaskContent5">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth5 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content5 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content5 }}</td>
      </tr>
      <tr v-if="isTaskContent5">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content5 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content5 }}</td>
      </tr>
      <tr v-if="isTaskContent5" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content5 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content5 }}</td>
      </tr>
      <!-- 6カ月目 -->
      <tr v-if="isTaskContent6">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth6 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content6 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content6 }}</td>
      </tr>
      <tr v-if="isTaskContent6">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content6 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content6 }}</td>
      </tr>
      <tr v-if="isTaskContent6" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content6 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content6 }}</td>
      </tr>
      <!-- 7カ月目 -->
      <tr v-if="isTaskContent7">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth7 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content7 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content7 }}</td>
      </tr>
      <tr v-if="isTaskContent7">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content7 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content7 }}</td>
      </tr>
      <tr v-if="isTaskContent7" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content7 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content7 }}</td>
      </tr>
      <!-- 8カ月目 -->
      <tr v-if="isTaskContent8">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth8 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content8 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content8 }}</td>
      </tr>
      <tr v-if="isTaskContent8">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content8 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content8 }}</td>
      </tr>
      <tr v-if="isTaskContent8" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content8 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content8 }}</td>
      </tr>
      <!-- 9カ月目 -->
      <tr v-if="isTaskContent9">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth9 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content9 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content9 }}</td>
      </tr>
      <tr v-if="isTaskContent9">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content9 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content9 }}</td>
      </tr>
      <tr v-if="isTaskContent9" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content9 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content9 }}</td>
      </tr>
      <!-- 10カ月目 -->
      <tr v-if="isTaskContent10">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth10 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content10 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content10 }}</td>
      </tr>
      <tr v-if="isTaskContent10">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content10 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content10 }}</td>
      </tr>
      <tr v-if="isTaskContent10" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content10 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content10 }}</td>
      </tr>
      <!-- 11カ月目 -->
      <tr v-if="isTaskContent11">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth11 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content11 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content11 }}</td>
      </tr>
      <tr v-if="isTaskContent11">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content11 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content11 }}</td>
      </tr>
      <tr v-if="isTaskContent11" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content11 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content11 }}</td>
      </tr>
      <!-- 12カ月目 -->
      <tr v-if="isTaskContent12">
        <td rowspan="3" width="60px" align="center">{{ evalYearMonth12 }}</td>
        <td width="125px">{{ taskSelfTitle1 }}</td>
        <td width="440px">{{ taskSelf1Content12 }}</td>
        <td width="125px">{{ taskManageTitle1 }}</td>
        <td width="440px">{{ taskFirst1Content12 }}</td>
      </tr>
      <tr v-if="isTaskContent12">
        <td>{{ taskSelfTitle2 }}</td>
        <td>{{ taskSelf2Content12 }}</td>
        <td>{{ taskManageTitle2 }}</td>
        <td>{{ taskFirst2Content12 }}</td>
      </tr>
      <tr v-if="isTaskContent12" style="border-bottom: solid 1px #000000">
        <td>{{ taskSelfTitle3 }}</td>
        <td>{{ taskSelf3Content12 }}</td>
        <td>{{ taskManageTitle3 }}</td>
        <td>{{ taskFirst3Content12 }}</td>
      </tr>
    </table>
    <!-- 期末評価コメント -->
    <v-row>
      <v-col class="pt-3 pb-0 pl-3 pr-0">
        <h3>・期末評価コメント ＜考課者コメント アドバイス、次期への課題＞</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-3 pr-6">
            <small class="new_line"
              ><p v-html="evalComment" class="comment_content"></p
            ></small>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
  </div>
</template>

<script>
import {
  getSessionStorageItem,
  makeReplaceTitleStr,
  convertStr,
  convertInitScoreVal,
  makeActHeader,
  makeActEmt,
  makeActEmtTemplate,
  makeChgHeader,
  makeChgEmt,
  makeMonthFormatStr,
  makeYearMonthFormatStr,
  makeMonthOnlyFormatStr,
  makeDateFormatStr,
  makeEvalMonth,
  calcActEvlScoreMathFloor,
  totalActEvlScoreMathFloor,
  calcChgEvlScoreMathFloor,
  totalChgEvlScoreMathFloor,
  makeActTotalScore,
  calcAvarageScoreMathFloor,
  calcAvarageScoreMathFloorUsePrint,
} from '../../../common.js';
import axios from 'axios';
import config from '../../../const.js';
import message from '../../../message.js';
export default {
  data() {
    return {
      loading: false,
      goalIdDbUse: '',
      userIdDbUse: '',
      periodIdDbUse: '',
      gradeIdDbUse: '',
      userName: 'データなし',
      periodName: 'データなし',
      evalRoundGuide: '※評価点数は小数点第2桁より切捨',

      departmentName: '',
      userRankName: '',
      lastInterviewDate: '',
      lastUpdateDate: '',

      evalStatus: '',
      evalNum: 0,

      // 振り返りと課題
      commentTitle: '',

      taskSelfTitle1: '',
      taskSelfTitle2: '',
      taskSelfTitle3: '',

      taskManageTitle1: '',
      taskManageTitle2: '',
      taskManageTitle3: '',

      evalMonth1: '',
      evalMonth2: '',
      evalMonth3: '',
      evalMonth4: '',
      evalMonth5: '',
      evalMonth6: '',
      evalMonth7: '',
      evalMonth8: '',
      evalMonth9: '',
      evalMonth10: '',
      evalMonth11: '',
      evalMonth12: '',

      evalYearMonth1: '',
      evalYearMonth2: '',
      evalYearMonth3: '',
      evalYearMonth4: '',
      evalYearMonth5: '',
      evalYearMonth6: '',
      evalYearMonth7: '',
      evalYearMonth8: '',
      evalYearMonth9: '',
      evalYearMonth10: '',
      evalYearMonth11: '',
      evalYearMonth12: '',

      evalMonthOnly1: '',
      evalMonthOnly2: '',
      evalMonthOnly3: '',
      evalMonthOnly4: '',
      evalMonthOnly5: '',
      evalMonthOnly6: '',
      evalMonthOnly7: '',
      evalMonthOnly8: '',
      evalMonthOnly9: '',
      evalMonthOnly10: '',
      evalMonthOnly11: '',
      evalMonthOnly12: '',

      taskSelf1Content1: '',
      taskSelf1Content2: '',
      taskSelf1Content3: '',
      taskSelf1Content4: '',
      taskSelf1Content5: '',
      taskSelf1Content6: '',
      taskSelf1Content7: '',
      taskSelf1Content8: '',
      taskSelf1Content9: '',
      taskSelf1Content10: '',
      taskSelf1Content11: '',
      taskSelf1Content12: '',

      taskSelf2Content1: '',
      taskSelf2Content2: '',
      taskSelf2Content3: '',
      taskSelf2Content4: '',
      taskSelf2Content5: '',
      taskSelf2Content6: '',
      taskSelf2Content7: '',
      taskSelf2Content8: '',
      taskSelf2Content9: '',
      taskSelf2Content10: '',
      taskSelf2Content11: '',
      taskSelf2Content12: '',

      taskSelf3Content1: '',
      taskSelf3Content2: '',
      taskSelf3Content3: '',
      taskSelf3Content4: '',
      taskSelf3Content5: '',
      taskSelf3Content6: '',
      taskSelf3Content7: '',
      taskSelf3Content8: '',
      taskSelf3Content9: '',
      taskSelf3Content10: '',
      taskSelf3Content11: '',
      taskSelf3Content12: '',

      taskFirst1Content1: '',
      taskFirst1Content2: '',
      taskFirst1Content3: '',
      taskFirst1Content4: '',
      taskFirst1Content5: '',
      taskFirst1Content6: '',
      taskFirst1Content7: '',
      taskFirst1Content8: '',
      taskFirst1Content9: '',
      taskFirst1Content10: '',
      taskFirst1Content11: '',
      taskFirst1Content12: '',

      taskFirst2Content1: '',
      taskFirst2Content2: '',
      taskFirst2Content3: '',
      taskFirst2Content4: '',
      taskFirst2Content5: '',
      taskFirst2Content6: '',
      taskFirst2Content7: '',
      taskFirst2Content8: '',
      taskFirst2Content9: '',
      taskFirst2Content10: '',
      taskFirst2Content11: '',
      taskFirst2Content12: '',

      taskFirst3Content1: '',
      taskFirst3Content2: '',
      taskFirst3Content3: '',
      taskFirst3Content4: '',
      taskFirst3Content5: '',
      taskFirst3Content6: '',
      taskFirst3Content7: '',
      taskFirst3Content8: '',
      taskFirst3Content9: '',
      taskFirst3Content10: '',
      taskFirst3Content11: '',
      taskFirst3Content12: '',

      // 期末評価コメント
      evalComment: '',

      // 評価記号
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
      actExample: '',
      chgExample: '',

      // 総合目標
      totalTargetTitle: '',

      totalGoal1Title: '',
      totalGoal2Title: '',
      totalGoal3Title: '',

      totalGoal1Content: '',
      totalGoal2Content: '',
      totalGoal3Content: '',

      humanPowerRate: 0,
      challengeGoalRate: 0,
      actEmtGoalVal: 0,

      humanPowerScore: 0, // 人間力合計
      challengePowerScore: 0, // チャレンジ合計
      evaluationScore: 0, // 評価点数

      // 人間力目標
      humanPowerTitle: '',

      headersActEmt: [],
      itemsActEmt1_1: [],
      itemsActEmt1_2: [],
      itemsActEmt2_1: [],
      itemsActEmt2_2: [],
      itemsActEmt3_1: [],
      itemsActEmt3_2: [],
      itemsActEmt4_1: [],
      itemsActEmt4_2: [],
      itemsActEmt5_1: [],
      itemsActEmt5_2: [],
      itemsActEmt6_1: [],
      itemsActEmt6_2: [],
      itemsActSummary: [],
      headersActSummary: [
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
          text: '自己評価',
          align: 'right',
          value: 'SELF_SCORE_TOTAL',
          groupable: false,
          width: '9%',
        },
        {
          text: '一次評価',
          align: 'right',
          value: 'FIRST_SCORE_TOTAL',
          groupable: false,
          width: '9%',
        },
        {
          text: '二次評価',
          align: 'right',
          value: 'SECOND_SCORE',
          groupable: false,
          width: '9%',
        },
        {
          text: '目標数',
          align: 'right',
          value: 'ACT_EMT_GOAL_VAL',
          width: '9%',
        },
        {
          text: 'ウェイト',
          align: 'right',
          value: 'ACT_EMT_WEIGHT_SHOW',
          groupable: false,
          width: '9%',
        },
        {
          text: '評価点数',
          align: 'right',
          value: 'EVAL_SCORE_SHOW',
          groupable: false,
          width: '9%',
        },
        {
          text: '行動要素',
          align: 'right',
          value: 'ACT_EMT_NAME',
          isOpen: true,
        },
      ],

      isShowAct: false,
      isShowActEmt1Name: false,
      isShowActEmt2Name: false,
      isShowActEmt3Name: false,
      isShowActEmt4Name: false,
      isShowActEmt5Name: false,
      isShowActEmt6Name: false,

      isShowActEmt1Content1: false,
      isShowActEmt1Content2: false,
      isShowActEmt2Content1: false,
      isShowActEmt2Content2: false,
      isShowActEmt3Content1: false,
      isShowActEmt3Content2: false,
      isShowActEmt4Content1: false,
      isShowActEmt4Content2: false,
      isShowActEmt5Content1: false,
      isShowActEmt5Content2: false,
      isShowActEmt6Content1: false,
      isShowActEmt6Content2: false,

      actEmt1Name: '',
      actEmt2Name: '',
      actEmt3Name: '',
      actEmt4Name: '',
      actEmt5Name: '',
      actEmt6Name: '',

      actEmt1Content1: '',
      actEmt1Content2: '',
      actEmt2Content1: '',
      actEmt2Content2: '',
      actEmt3Content1: '',
      actEmt3Content2: '',
      actEmt4Content1: '',
      actEmt4Content2: '',
      actEmt5Content1: '',
      actEmt5Content2: '',
      actEmt6Content1: '',
      actEmt6Content2: '',

      actEmt1Weight1: 0,
      actEmt1Weight2: 0,
      actEmt2Weight1: 0,
      actEmt2Weight2: 0,
      actEmt3Weight1: 0,
      actEmt3Weight2: 0,
      actEmt4Weight1: 0,
      actEmt4Weight2: 0,
      actEmt5Weight1: 0,
      actEmt5Weight2: 0,
      actEmt6Weight1: 0,
      actEmt6Weight2: 0,

      actEmt1Goal1SecondScore: 0,
      actEmt1Goal2SecondScore: 0,
      actEmt2Goal1SecondScore: 0,
      actEmt2Goal2SecondScore: 0,
      actEmt3Goal1SecondScore: 0,
      actEmt3Goal2SecondScore: 0,
      actEmt4Goal1SecondScore: 0,
      actEmt4Goal2SecondScore: 0,
      actEmt5Goal1SecondScore: 0,
      actEmt5Goal2SecondScore: 0,
      actEmt6Goal1SecondScore: 0,
      actEmt6Goal2SecondScore: 0,

      actEmt1Goal1CalcScore: 0,
      actEmt1Goal2CalcScore: 0,
      actEmt2Goal1CalcScore: 0,
      actEmt2Goal2CalcScore: 0,
      actEmt3Goal1CalcScore: 0,
      actEmt3Goal2CalcScore: 0,
      actEmt4Goal1CalcScore: 0,
      actEmt4Goal2CalcScore: 0,
      actEmt5Goal1CalcScore: 0,
      actEmt5Goal2CalcScore: 0,
      actEmt6Goal1CalcScore: 0,
      actEmt6Goal2CalcScore: 0,

      // チャレンジ目標
      challengeGoalTitle: '',

      headersChgEmt: [],
      itemsChgEmt1: [],
      itemsChgEmt2: [],
      itemsChgEmt3: [],
      itemsChgEmt4: [],
      itemsChgSummary: [],
      headersChgSummary: [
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

      chgContent1: '',
      chgContent2: '',
      chgContent3: '',
      chgContent4: '',

      chgGoalGoalVal1: 0,
      chgGoalGoalVal2: 0,
      chgGoalGoalVal3: 0,
      chgGoalGoalVal4: 0,

      chgGoalSecondScore1: 0,
      chgGoalSecondScore2: 0,
      chgGoalSecondScore3: 0,
      chgGoalSecondScore4: 0,

      chgWeight1: 0,
      chgWeight2: 0,
      chgWeight3: 0,
      chgWeight4: 0,

      chgGoalCalcScore1: 0,
      chgGoalCalcScore2: 0,
      chgGoalCalcScore3: 0,
      chgGoalCalcScore4: 0,

      // チャレンジ目標評価平均値(自己評価と一次評価の平均)
      chgGoal1Score1: '',
      chgGoal1Score2: '',
      chgGoal1Score3: '',
      chgGoal1Score4: '',
      chgGoal1Score5: '',
      chgGoal1Score6: '',
      chgGoal1Score7: '',
      chgGoal1Score8: '',
      chgGoal1Score9: '',
      chgGoal1Score10: '',
      chgGoal1Score11: '',
      chgGoal1Score12: '',

      chgGoal2Score1: '',
      chgGoal2Score2: '',
      chgGoal2Score3: '',
      chgGoal2Score4: '',
      chgGoal2Score5: '',
      chgGoal2Score6: '',
      chgGoal2Score7: '',
      chgGoal2Score8: '',
      chgGoal2Score9: '',
      chgGoal2Score10: '',
      chgGoal2Score11: '',
      chgGoal2Score12: '',

      chgGoal3Score1: '',
      chgGoal3Score2: '',
      chgGoal3Score3: '',
      chgGoal3Score4: '',
      chgGoal3Score5: '',
      chgGoal3Score6: '',
      chgGoal3Score7: '',
      chgGoal3Score8: '',
      chgGoal3Score9: '',
      chgGoal3Score10: '',
      chgGoal3Score11: '',
      chgGoal3Score12: '',

      chgGoal4Score1: '',
      chgGoal4Score2: '',
      chgGoal4Score3: '',
      chgGoal4Score4: '',
      chgGoal4Score5: '',
      chgGoal4Score6: '',
      chgGoal4Score7: '',
      chgGoal4Score8: '',
      chgGoal4Score9: '',
      chgGoal4Score10: '',
      chgGoal4Score11: '',
      chgGoal4Score12: '',

      chgGoal1SelfTotal: 0,
      chgGoal2SelfTotal: 0,
      chgGoal3SelfTotal: 0,
      chgGoal4SelfTotal: 0,

      chgGoal1FirstTotal: 0,
      chgGoal2FirstTotal: 0,
      chgGoal3FirstTotal: 0,
      chgGoal4FirstTotal: 0,

      chgGoal1Total: 0,
      chgGoal2Total: 0,
      chgGoal3Total: 0,
      chgGoal4Total: 0,

      // 職級
      userRankNameTop: '',
      userRankNameM: '',
      userRankNameS: '',
      userRankNameJ: '',
      userRankNameE: '',

      isUserRankTop: false,
      isUserRankM: false,
      isUserRankS: false,
      isUserRankJ: false,
      isUserRankE: false,

      isTaskContent1: false,
      isTaskContent2: false,
      isTaskContent3: false,
      isTaskContent4: false,
      isTaskContent5: false,
      isTaskContent6: false,
      isTaskContent7: false,
      isTaskContent8: false,
      isTaskContent9: false,
      isTaskContent10: false,
      isTaskContent11: false,
      isTaskContent12: false,

      message: config.EXEC_COMPLETE,

      //----- 年度情報（帳票空枠で使用）
      periodStartDate: '',
      periodEndDate: '',
      goalInterval: 0,
      eval_month_1: config.EVAL_MONTH_INIT_VAL,
      eval_month_2: config.EVAL_MONTH_INIT_VAL,
      eval_month_3: config.EVAL_MONTH_INIT_VAL,
      eval_month_4: config.EVAL_MONTH_INIT_VAL,
      eval_month_5: config.EVAL_MONTH_INIT_VAL,
      eval_month_6: config.EVAL_MONTH_INIT_VAL,
      eval_month_7: config.EVAL_MONTH_INIT_VAL,
      eval_month_8: config.EVAL_MONTH_INIT_VAL,
      eval_month_9: config.EVAL_MONTH_INIT_VAL,
      eval_month_10: config.EVAL_MONTH_INIT_VAL,
      eval_month_11: config.EVAL_MONTH_INIT_VAL,
      eval_month_12: config.EVAL_MONTH_INIT_VAL,

      // 帳票空枠で使用
      isTemplate: false,

      //----- ランク表示に使用
      // ランク設定表示制御
      isRankSetting: false,
      // ランク設定名称
      rankSettingNameUser: '',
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
    periodId: {
      type: [String, String],
      required: true,
    },
    gradeId: {
      type: [String, String],
      required: true,
    },
  },

  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    this.goalIdDbUse = this.goalId;
    this.userIdDbUse = this.userId;
    this.periodIdDbUse = this.periodId;
    this.gradeIdDbUse = this.gradeId;

    // 評価情報取得
    this.get_symbol();
  },
  methods: {
    sendMessage() {
      this.$emit('catchMessage', this.message);
    },
    getGoalGradeItems() {
      this.loading = true;

      if (this.userInfo == null) {
        this.$refs.dialog.open(
          'error',
          message.MSG_ERROR_SESSION + message.MSG_ERROR_SESSION_DETAIL
        );
        this.loading = false;
        return;
      }

      axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/goal/grade/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.goalIdDbUse +
            '/' +
            this.gradeIdDbUse
        )
        .then((response) => {
          // 評価データ取得
          const items = response.data[0];
          if (items == null) {
            this.$refs.dialog.open('info', message.MSG_INFO_EVALUATION_NO_DATA);
            return;
          }

          this.userName = this.userInfo.USER_NAME;
          this.periodName = items.PERIOD_NAME;

          // ##### 評価情報 #####
          // 状態(0:準備中)
          this.evalStatus = config.EVAL_STATUS_BEFORE;
          // 評価回数
          this.evalNum = 0;
          // 所属部署
          this.departmentName = response.data[0].DEPARTMENT_NAME;
          // 職級名称設定、初期化
          this.userRankNameTop = this.userInfo.USER_RANK_NAME_1;
          this.userRankNameM = this.userInfo.USER_RANK_NAME_2;
          this.userRankNameS = this.userInfo.USER_RANK_NAME_3;
          this.userRankNameJ = this.userInfo.USER_RANK_NAME_4;
          this.userRankNameE = this.userInfo.USER_RANK_NAME_5;
          this.isUserRankTop = false;
          this.isUserRankM = false;
          this.isUserRankS = false;
          this.isUserRankJ = false;
          this.isUserRankE = false;

          // 職級
          var userRank = response.data[0].USER_RANK;
          if (userRank == config.USER_RANK_TOP) {
            this.userRankName = this.userInfo.USER_RANK_NAME_1;
            this.isUserRankTop = true;
          } else if (userRank == config.USER_RANK_M) {
            this.userRankName = this.userInfo.USER_RANK_NAME_2;
            this.isUserRankM = true;
          } else if (userRank == config.USER_RANK_S) {
            this.userRankName = this.userInfo.USER_RANK_NAME_3;
            this.isUserRankS = true;
          } else if (userRank == config.USER_RANK_J) {
            this.userRankName = this.userInfo.USER_RANK_NAME_4;
            this.isUserRankJ = true;
          } else {
            this.userRankName = this.userInfo.USER_RANK_NAME_5;
            this.isUserRankE = true;
          }

          // 最終更新日
          this.lastUpdateDate = '';
          // 最終面談日
          this.lastInterviewDate = '';

          // ##### 総合目標 #####
          this.totalTargetTitle = response.data[0].TOTAL_TARGET_TITLE;

          this.totalGoal1Title = makeReplaceTitleStr(
            response.data[0].TOTAL_GOAL_TITLE_1,
            this.periodStartDate,
            this.periodEndDate
          );
          this.totalGoal2Title = makeReplaceTitleStr(
            response.data[0].TOTAL_GOAL_TITLE_2,
            this.periodStartDate,
            this.periodEndDate
          );
          this.totalGoal3Title = makeReplaceTitleStr(
            response.data[0].TOTAL_GOAL_TITLE_3,
            this.periodStartDate,
            this.periodEndDate
          );
          this.totalGoal1Content =
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE;
          this.totalGoal2Content =
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE;
          this.totalGoal3Content =
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE;

          // ##### 期末評価コメント #####
          this.evalComment =
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE +
            '\n' +
            config.TEMPLATE_SPACE;
          // ##### 振り返りと課題 #####
          this.commentTitle = response.data[0].COMMENT_TITLE;
          // ##### 自己課題
          this.taskSelfTitle1 = response.data[0].TASK_SELF_TITLE_1;
          this.taskSelfTitle2 = response.data[0].TASK_SELF_TITLE_2;
          this.taskSelfTitle3 = response.data[0].TASK_SELF_TITLE_3;
          // ##### 管理課題
          this.taskManageTitle1 = response.data[0].TASK_MANAGE_TITLE_1;
          this.taskManageTitle2 = response.data[0].TASK_MANAGE_TITLE_2;
          this.taskManageTitle3 = response.data[0].TASK_MANAGE_TITLE_3;

          // ##### 自己・管理課題の表示非表示制御
          this.isTaskContent1 = false;
          this.isTaskContent2 = false;
          this.isTaskContent3 = false;
          this.isTaskContent4 = false;
          this.isTaskContent5 = false;
          this.isTaskContent6 = false;
          this.isTaskContent7 = false;
          this.isTaskContent8 = false;
          this.isTaskContent9 = false;
          this.isTaskContent10 = false;
          this.isTaskContent11 = false;
          this.isTaskContent12 = false;

          if (this.eval_month_1 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent1 = true;
          }
          if (this.eval_month_2 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent2 = true;
          }
          if (this.eval_month_3 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent3 = true;
          }
          if (this.eval_month_4 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent4 = true;
          }
          if (this.eval_month_5 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent5 = true;
          }
          if (this.eval_month_6 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent6 = true;
          }
          if (this.eval_month_7 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent7 = true;
          }
          if (this.eval_month_8 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent8 = true;
          }
          if (this.eval_month_9 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent9 = true;
          }
          if (this.eval_month_10 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent10 = true;
          }
          if (this.eval_month_11 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent11 = true;
          }
          if (this.eval_month_12 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent12 = true;
          }

          // ##### 処理年月
          this.evalMonth1 = this.eval_month_1;
          this.evalMonthOnly1 = '　　';
          if (this.eval_month_1 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth1 = makeMonthFormatStr(
              this.eval_month_1,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly1 = makeMonthOnlyFormatStr(
              this.eval_month_1,
              config.MONTH_WAREKI
            );
            this.evalYearMonth1 = makeYearMonthFormatStr(
              this.eval_month_1,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth2 = this.eval_month_2;
          this.evalMonthOnly2 = '　　';
          if (this.eval_month_2 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth2 = makeMonthFormatStr(
              this.eval_month_2,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly2 = makeMonthOnlyFormatStr(
              this.eval_month_2,
              config.MONTH_WAREKI
            );
            this.evalYearMonth2 = makeYearMonthFormatStr(
              this.eval_month_2,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth3 = this.eval_month_3;
          this.evalMonthOnly3 = '　　';
          if (this.eval_month_3 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth3 = makeMonthFormatStr(
              this.eval_month_3,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly3 = makeMonthOnlyFormatStr(
              this.eval_month_3,
              config.MONTH_WAREKI
            );
            this.evalYearMonth3 = makeYearMonthFormatStr(
              this.eval_month_3,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth4 = this.eval_month_4;
          this.evalMonthOnly4 = '　　';
          if (this.eval_month_4 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth4 = makeMonthFormatStr(
              this.eval_month_4,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly4 = makeMonthOnlyFormatStr(
              this.eval_month_4,
              config.MONTH_WAREKI
            );
            this.evalYearMonth4 = makeYearMonthFormatStr(
              this.eval_month_4,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth5 = this.eval_month_5;
          this.evalMonthOnly5 = '　　';
          if (this.eval_month_5 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth5 = makeMonthFormatStr(
              this.eval_month_5,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly5 = makeMonthOnlyFormatStr(
              this.eval_month_5,
              config.MONTH_WAREKI
            );
            this.evalYearMonth5 = makeYearMonthFormatStr(
              this.eval_month_5,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth6 = this.eval_month_6;
          this.evalMonthOnly6 = '　　';
          if (this.eval_month_6 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth6 = makeMonthFormatStr(
              this.eval_month_6,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly6 = makeMonthOnlyFormatStr(
              this.eval_month_6,
              config.MONTH_WAREKI
            );
            this.evalYearMonth6 = makeYearMonthFormatStr(
              this.eval_month_6,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth7 = this.eval_month_7;
          this.evalMonthOnly7 = '　　';
          if (this.eval_month_7 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth7 = makeMonthFormatStr(
              this.eval_month_7,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly7 = makeMonthOnlyFormatStr(
              this.eval_month_7,
              config.MONTH_WAREKI
            );
            this.evalYearMonth7 = makeYearMonthFormatStr(
              this.eval_month_7,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth8 = this.eval_month_8;
          this.evalMonthOnly8 = '　　';
          if (this.eval_month_8 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth8 = makeMonthFormatStr(
              this.eval_month_8,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly8 = makeMonthOnlyFormatStr(
              this.eval_month_8,
              config.MONTH_WAREKI
            );
            this.evalYearMonth8 = makeYearMonthFormatStr(
              this.eval_month_8,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth9 = this.eval_month_9;
          this.evalMonthOnly9 = '　　';
          if (this.eval_month_9 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth9 = makeMonthFormatStr(
              this.eval_month_9,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly9 = makeMonthOnlyFormatStr(
              this.eval_month_9,
              config.MONTH_WAREKI
            );
            this.evalYearMonth9 = makeYearMonthFormatStr(
              this.eval_month_9,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth10 = this.eval_month_10;
          this.evalMonthOnly10 = '　　';
          if (this.eval_month_10 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth10 = makeMonthFormatStr(
              this.eval_month_10,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly10 = makeMonthOnlyFormatStr(
              this.eval_month_10,
              config.MONTH_WAREKI
            );
            this.evalYearMonth10 = makeYearMonthFormatStr(
              this.eval_month_10,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth11 = this.eval_month_11;
          this.evalMonthOnly11 = '　　';
          if (this.eval_month_11 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth11 = makeMonthFormatStr(
              this.eval_month_11,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly11 = makeMonthOnlyFormatStr(
              this.eval_month_11,
              config.MONTH_WAREKI
            );
            this.evalYearMonth11 = makeYearMonthFormatStr(
              this.eval_month_11,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth12 = this.eval_month_12;
          this.evalMonthOnly12 = '　　';
          if (this.eval_month_12 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth12 = makeMonthFormatStr(
              this.eval_month_12,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly12 = makeMonthOnlyFormatStr(
              this.eval_month_12,
              config.MONTH_WAREKI
            );
            this.evalYearMonth12 = makeYearMonthFormatStr(
              this.eval_month_12,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          // ##### チャレンジ目標 #####
          this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          this.chgExample = response.data[0].CHALLENGE_GOAL_GUIDE;
          this.challengeGoalRate = Number(response.data[0].CHALLENGE_GOAL_RATE);

          //##### チャレンジ目標1
          this.chgContent1 = response.data[0].CHG_GOAL_1_CONTENT;
          if (this.chgContent1 != config.GOAL_EMPTY_STRING) {
            this.isShowChgContent1 = true;
          } else {
            this.isShowChgContent1 = false;
          }
          // 最終
          this.chgGoal1Total = '';
          // 目標数
          this.chgGoalGoalVal1 = Number(response.data[0].CHG_GOAL_1_GOAL_VAL);
          // 二次評価設定
          this.chgGoalSecondScore1 = '';
          // ウェイト
          this.chgWeight1 = Number(response.data[0].CHG_GOAL_1_WEIGHT);
          // 評価点数
          this.chgGoalCalcScore1 = '';

          //##### チャレンジ目標2
          this.chgContent2 = response.data[0].CHG_GOAL_2_CONTENT;
          if (this.chgContent2 != config.GOAL_EMPTY_STRING) {
            this.isShowChgContent2 = true;
          } else {
            this.isShowChgContent2 = false;
          }
          // 最終
          this.chgGoal2Total = '';
          // 目標数
          this.chgGoalGoalVal2 = Number(response.data[0].CHG_GOAL_2_GOAL_VAL);
          // 二次評価設定
          this.chgGoalSecondScore2 = '';
          // ウェイト
          this.chgWeight2 = Number(response.data[0].CHG_GOAL_2_WEIGHT);
          // 評価点数
          this.chgGoalCalcScore2 = '';

          //##### チャレンジ目標3
          this.chgContent3 = response.data[0].CHG_GOAL_3_CONTENT;
          if (this.chgContent3 != config.GOAL_EMPTY_STRING) {
            this.isShowChgContent3 = true;
          } else {
            this.isShowChgContent3 = false;
          }
          // 最終
          this.chgGoal3Total = '';
          // 目標数
          this.chgGoalGoalVal3 = Number(response.data[0].CHG_GOAL_3_GOAL_VAL);
          // 二次評価設定
          this.chgGoalSecondScore3 = '';
          // ウェイト
          this.chgWeight3 = Number(response.data[0].CHG_GOAL_3_WEIGHT);
          // 評価点数
          this.chgGoalCalcScore3 = '';

          //##### チャレンジ目標4
          this.chgContent4 = response.data[0].CHG_GOAL_4_CONTENT;
          if (this.chgContent4 != config.GOAL_EMPTY_STRING) {
            this.isShowChgContent4 = true;
          } else {
            this.isShowChgContent4 = false;
          }
          // 最終
          this.chgGoal4Total = '';
          // 目標数
          this.chgGoalGoalVal4 = Number(response.data[0].CHG_GOAL_4_GOAL_VAL);
          // 二次評価設定
          this.chgGoalSecondScore4 = '';
          // ウェイト
          this.chgWeight4 = Number(response.data[0].CHG_GOAL_4_WEIGHT);
          // 評価点数
          this.chgGoalCalcScore4 = '';

          // ##### 人間力 #####
          this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);
          this.actEmtGoalVal = Number(response.data[0].ACT_EMT_GOAL_VAL); // 行動要素目標値
          if (this.humanPowerRate > 0) {
            // 人間力データ表示
            this.isShowAct = true;
            this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;

            //##### 行動内容サマリ START #####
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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_1_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_1_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt1_1);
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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_1_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_1_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt1_2);
            }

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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_2_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_2_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt2_1);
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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_2_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_2_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt2_2);
            }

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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_3_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_3_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt3_1);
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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_3_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_3_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt3_2);
            }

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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_4_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_4_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt4_1);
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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_4_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_4_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt4_2);
            }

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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_5_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_5_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt5_1);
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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_5_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_5_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt5_2);
            }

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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_6_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_6_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt6_1);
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
                SELF_SCORE_TOTAL: '',
                FIRST_SCORE_TOTAL: '',
                SECOND_SCORE: '',
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_6_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_6_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: '',
                EVAL_SCORE_SHOW: '',
              };
              this.itemsActSummary.push(actEmt6_2);
            }
            //##### 行動内容サマリ END #####

            //##### 行動内容詳細 START #####
            //##### 行動要素1
            if (response.data[0].ACT_EMT_1_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt1Name = true;
              this.actEmt1Name = response.data[0].ACT_EMT_1_NAME;

              // 行動内容1-1
              if (
                response.data[0].ACT_EMT_1_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt1Content1 = true;
                this.actEmt1Content1 = response.data[0].ACT_EMT_1_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt1_1 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt1Goal1SecondScore = '';
                // ウェイト
                this.actEmt1Weight1 = Number(
                  response.data[0].ACT_EMT_1_WEIGHT1
                );
                // 評価点数
                this.actEmt1Goal1CalcScore = '';
              } else {
                this.isShowActEmt1Content1 = false;
              }
              // 行動内容1-2
              if (
                response.data[0].ACT_EMT_1_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt1Content2 = true;
                this.actEmt1Content2 = response.data[0].ACT_EMT_1_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt1_2 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt1Goal2SecondScore = '';
                // ウェイト
                this.actEmt1Weight2 = Number(
                  response.data[0].ACT_EMT_1_WEIGHT2
                );
                // 評価点数
                this.actEmt1Goal2CalcScore = '';
              } else {
                this.isShowActEmt1Content2 = false;
              }
            } else {
              this.isShowActEmt1Name = false;
            }

            //##### 行動要素2
            if (response.data[0].ACT_EMT_2_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt2Name = true;
              this.actEmt2Name = response.data[0].ACT_EMT_2_NAME;

              // 行動内容2-1
              if (
                response.data[0].ACT_EMT_2_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt2Content1 = true;
                this.actEmt2Content1 = response.data[0].ACT_EMT_2_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt2_1 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt2Goal1SecondScore = '';
                // ウェイト
                this.actEmt2Weight1 = Number(
                  response.data[0].ACT_EMT_2_WEIGHT1
                );
                // 評価点数
                this.actEmt2Goal1CalcScore = '';
              } else {
                this.isShowActEmt2Content1 = false;
              }
              // 行動内容2-2
              if (
                response.data[0].ACT_EMT_2_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt2Content2 = true;
                this.actEmt2Content2 = response.data[0].ACT_EMT_2_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt2_2 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt2Goal2SecondScore = '';
                // ウェイト
                this.actEmt2Weight2 = Number(
                  response.data[0].ACT_EMT_2_WEIGHT2
                );
                // 評価点数
                this.actEmt2Goal2CalcScore = '';
              } else {
                this.isShowActEmt2Content2 = false;
              }
            } else {
              this.isShowActEmt2Name = false;
            }

            //##### 行動要素3
            if (response.data[0].ACT_EMT_3_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt3Name = true;
              this.actEmt3Name = response.data[0].ACT_EMT_3_NAME;

              // 行動内容3-1
              if (
                response.data[0].ACT_EMT_3_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt3Content1 = true;
                this.actEmt3Content1 = response.data[0].ACT_EMT_3_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt3_1 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt3Goal1SecondScore = '';
                // ウェイト
                this.actEmt3Weight1 = Number(
                  response.data[0].ACT_EMT_3_WEIGHT1
                );
                // 評価点数
                this.actEmt3Goal1CalcScore = '';
              } else {
                this.isShowActEmt3Content1 = false;
              }
              // 行動内容3-2
              if (
                response.data[0].ACT_EMT_3_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt3Content2 = true;
                this.actEmt3Content2 = response.data[0].ACT_EMT_3_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt3_2 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt3Goal2SecondScore = '';
                // ウェイト
                this.actEmt3Weight2 = Number(
                  response.data[0].ACT_EMT_3_WEIGHT2
                );
                // 評価点数
                this.actEmt3Goal2CalcScore = '';
              } else {
                this.isShowActEmt3Content2 = false;
              }
            } else {
              this.isShowActEmt3Name = false;
            }

            //##### 行動要素4
            if (response.data[0].ACT_EMT_4_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt4Name = true;
              this.actEmt4Name = response.data[0].ACT_EMT_4_NAME;

              // 行動内容4-1
              if (
                response.data[0].ACT_EMT_4_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt4Content1 = true;
                this.actEmt4Content1 = response.data[0].ACT_EMT_4_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt4_1 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt4Goal1SecondScore = '';
                // ウェイト
                this.actEmt4Weight1 = Number(
                  response.data[0].ACT_EMT_4_WEIGHT1
                );
                // 評価点数
                this.actEmt4Goal1CalcScore = '';
              } else {
                this.isShowActEmt4Content1 = false;
              }
              // 行動内容4-2
              if (
                response.data[0].ACT_EMT_4_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt4Content2 = true;
                this.actEmt4Content2 = response.data[0].ACT_EMT_4_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt4_2 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt4Goal2SecondScore = '';
                // ウェイト
                this.actEmt4Weight2 = Number(
                  response.data[0].ACT_EMT_4_WEIGHT2
                );
                // 評価点数
                this.actEmt4Goal2CalcScore = '';
              } else {
                this.isShowActEmt4Content2 = false;
              }
            } else {
              this.isShowActEmt4Name = false;
            }

            //##### 行動要素5
            if (response.data[0].ACT_EMT_5_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt5Name = true;
              this.actEmt5Name = response.data[0].ACT_EMT_5_NAME;

              // 行動内容5-1
              if (
                response.data[0].ACT_EMT_5_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt5Content1 = true;
                this.actEmt5Content1 = response.data[0].ACT_EMT_5_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt5_1 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt5Goal1SecondScore = '';
                // ウェイト
                this.actEmt5Weight1 = Number(
                  response.data[0].ACT_EMT_5_WEIGHT1
                );
                // 評価点数
                this.actEmt5Goal1CalcScore = '';
              } else {
                this.isShowActEmt5Content1 = false;
              }
              // 行動内容5-2
              if (
                response.data[0].ACT_EMT_5_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt5Content2 = true;
                this.actEmt5Content2 = response.data[0].ACT_EMT_5_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt5_2 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt5Goal2SecondScore = '';
                // ウェイト
                this.actEmt5Weight2 = Number(
                  response.data[0].ACT_EMT_5_WEIGHT2
                );
                // 評価点数
                this.actEmt5Goal2CalcScore = '';
              } else {
                this.isShowActEmt5Content2 = false;
              }
            } else {
              this.isShowActEmt5Name = false;
            }

            //##### 行動要素6
            if (response.data[0].ACT_EMT_6_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt6Name = true;
              this.actEmt6Name = response.data[0].ACT_EMT_6_NAME;

              // 行動内容6-1
              if (
                response.data[0].ACT_EMT_6_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt6Content1 = true;
                this.actEmt6Content1 = response.data[0].ACT_EMT_6_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt6_1 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt6Goal1SecondScore = '';
                // ウェイト
                this.actEmt6Weight1 = Number(
                  response.data[0].ACT_EMT_6_WEIGHT1
                );
                // 評価点数
                this.actEmt6Goal1CalcScore = '';
              } else {
                this.isShowActEmt6Content1 = false;
              }
              // 行動内容6-2
              if (
                response.data[0].ACT_EMT_6_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt6Content2 = true;
                this.actEmt6Content2 = response.data[0].ACT_EMT_6_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt6_2 = makeActEmtTemplate(
                  this.eval_month_1,
                  this.eval_month_2,
                  this.eval_month_3,
                  this.eval_month_4,
                  this.eval_month_5,
                  this.eval_month_6,
                  this.eval_month_7,
                  this.eval_month_8,
                  this.eval_month_9,
                  this.eval_month_10,
                  this.eval_month_11,
                  this.eval_month_12
                );

                // 二次評価設定
                this.actEmt6Goal2SecondScore = '';
                // ウェイト
                this.actEmt6Weight2 = Number(
                  response.data[0].ACT_EMT_6_WEIGHT2
                );
                // 評価点数
                this.actEmt6Goal2CalcScore = '';
              } else {
                this.isShowActEmt6Content2 = false;
              }
            } else {
              this.isShowActEmt6Name = false;
            }
          }

          // 親コンポーネントにメッセージ表示
          this.sendMessage();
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
    getEvaluationItems() {
      this.loading = true;

      if (this.userInfo == null) {
        this.$refs.dialog.open(
          'error',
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

          this.userName = items.USER_NAME;
          this.periodName = items.PERIOD_NAME;

          // ##### 評価情報 #####
          // 状態
          this.evalStatus = response.data[0].EVAL_STATUS;
          // 評価回数
          this.evalNum = Number(response.data[0].EVAL_NUM);
          // 所属部署
          this.departmentName = response.data[0].DEPARTMENT_NAME;
          // 職級名称設定、初期化
          this.userRankNameTop = this.userInfo.USER_RANK_NAME_1;
          this.userRankNameM = this.userInfo.USER_RANK_NAME_2;
          this.userRankNameS = this.userInfo.USER_RANK_NAME_3;
          this.userRankNameJ = this.userInfo.USER_RANK_NAME_4;
          this.userRankNameE = this.userInfo.USER_RANK_NAME_5;
          this.isUserRankTop = false;
          this.isUserRankM = false;
          this.isUserRankS = false;
          this.isUserRankJ = false;
          this.isUserRankE = false;

          // 職級
          var userRank = response.data[0].USER_RANK;
          if (userRank == config.USER_RANK_TOP) {
            this.userRankName = this.userInfo.USER_RANK_NAME_1;
            this.isUserRankTop = true;
          } else if (userRank == config.USER_RANK_M) {
            this.userRankName = this.userInfo.USER_RANK_NAME_2;
            this.isUserRankM = true;
          } else if (userRank == config.USER_RANK_S) {
            this.userRankName = this.userInfo.USER_RANK_NAME_3;
            this.isUserRankS = true;
          } else if (userRank == config.USER_RANK_J) {
            this.userRankName = this.userInfo.USER_RANK_NAME_4;
            this.isUserRankJ = true;
          } else {
            this.userRankName = this.userInfo.USER_RANK_NAME_5;
            this.isUserRankE = true;
          }
          // 最終更新日
          var lastUpdate = response.data[0].UPDATED_AT;
          lastUpdate = lastUpdate.substring(0, 8);

          this.lastUpdateDate = makeDateFormatStr(lastUpdate, '/', '/', '');
          // 最終面談日
          this.lastInterviewDate = '未実施';
          var lastInterview = response.data[0].LAST_INTERVIEW_DATE;
          if (lastInterview != config.GOAL_EMPTY_STRING) {
            this.lastInterviewDate = makeDateFormatStr(
              lastInterview,
              '/',
              '/',
              ''
            );
          }

          // ##### 総合目標 #####
          this.totalTargetTitle = response.data[0].TOTAL_TARGET_TITLE;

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

          // ##### 期末評価コメント #####
          this.evalComment = response.data[0].EVAL_COMMENT;

          // ##### 振り返りと課題 #####
          this.commentTitle = response.data[0].COMMENT_TITLE;

          // ##### 自己課題
          this.taskSelfTitle1 = response.data[0].TASK_SELF_TITLE_1;
          this.taskSelfTitle2 = response.data[0].TASK_SELF_TITLE_2;
          this.taskSelfTitle3 = response.data[0].TASK_SELF_TITLE_3;
          // ##### 管理課題
          this.taskManageTitle1 = response.data[0].TASK_MANAGE_TITLE_1;
          this.taskManageTitle2 = response.data[0].TASK_MANAGE_TITLE_2;
          this.taskManageTitle3 = response.data[0].TASK_MANAGE_TITLE_3;

          // ##### 自己・管理課題の表示非表示制御
          this.isTaskContent1 = false;
          this.isTaskContent2 = false;
          this.isTaskContent3 = false;
          this.isTaskContent4 = false;
          this.isTaskContent5 = false;
          this.isTaskContent6 = false;
          this.isTaskContent7 = false;
          this.isTaskContent8 = false;
          this.isTaskContent9 = false;
          this.isTaskContent10 = false;
          this.isTaskContent11 = false;
          this.isTaskContent12 = false;

          if (response.data[0].EVAL_MONTH_1 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent1 = true;
          }
          if (response.data[0].EVAL_MONTH_2 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent2 = true;
          }
          if (response.data[0].EVAL_MONTH_3 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent3 = true;
          }
          if (response.data[0].EVAL_MONTH_4 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent4 = true;
          }
          if (response.data[0].EVAL_MONTH_5 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent5 = true;
          }
          if (response.data[0].EVAL_MONTH_6 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent6 = true;
          }
          if (response.data[0].EVAL_MONTH_7 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent7 = true;
          }
          if (response.data[0].EVAL_MONTH_8 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent8 = true;
          }
          if (response.data[0].EVAL_MONTH_9 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent9 = true;
          }
          if (response.data[0].EVAL_MONTH_10 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent10 = true;
          }
          if (response.data[0].EVAL_MONTH_11 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent11 = true;
          }
          if (response.data[0].EVAL_MONTH_12 != config.EVAL_MONTH_INIT_VAL) {
            this.isTaskContent12 = true;
          }

          // ##### 処理年月
          this.evalMonth1 = response.data[0].EVAL_MONTH_1;
          this.evalMonthOnly1 = '　　';
          if (response.data[0].EVAL_MONTH_1 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth1 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_1,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly1 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_1,
              config.MONTH_WAREKI
            );
            this.evalYearMonth1 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_1,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth2 = response.data[0].EVAL_MONTH_2;
          this.evalMonthOnly2 = '　　';
          if (response.data[0].EVAL_MONTH_2 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth2 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_2,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly2 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_2,
              config.MONTH_WAREKI
            );
            this.evalYearMonth2 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_2,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth3 = response.data[0].EVAL_MONTH_3;
          this.evalMonthOnly3 = '　　';
          if (response.data[0].EVAL_MONTH_3 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth3 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_3,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly3 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_3,
              config.MONTH_WAREKI
            );
            this.evalYearMonth3 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_3,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth4 = response.data[0].EVAL_MONTH_4;
          this.evalMonthOnly4 = '　　';
          if (response.data[0].EVAL_MONTH_4 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth4 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_4,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly4 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_4,
              config.MONTH_WAREKI
            );
            this.evalYearMonth4 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_4,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth5 = response.data[0].EVAL_MONTH_5;
          this.evalMonthOnly5 = '　　';
          if (response.data[0].EVAL_MONTH_5 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth5 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_5,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly5 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_5,
              config.MONTH_WAREKI
            );
            this.evalYearMonth5 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_5,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth6 = response.data[0].EVAL_MONTH_6;
          this.evalMonthOnly6 = '　　';
          if (response.data[0].EVAL_MONTH_6 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth6 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_6,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly6 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_6,
              config.MONTH_WAREKI
            );
            this.evalYearMonth6 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_6,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth7 = response.data[0].EVAL_MONTH_7;
          this.evalMonthOnly7 = '　　';
          if (response.data[0].EVAL_MONTH_7 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth7 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_7,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly7 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_7,
              config.MONTH_WAREKI
            );
            this.evalYearMonth7 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_7,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth8 = response.data[0].EVAL_MONTH_8;
          this.evalMonthOnly8 = '　　';
          if (response.data[0].EVAL_MONTH_8 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth8 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_8,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly8 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_8,
              config.MONTH_WAREKI
            );
            this.evalYearMonth8 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_8,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth9 = response.data[0].EVAL_MONTH_9;
          this.evalMonthOnly9 = '　　';
          if (response.data[0].EVAL_MONTH_9 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth9 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_9,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly9 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_9,
              config.MONTH_WAREKI
            );
            this.evalYearMonth9 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_9,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth10 = response.data[0].EVAL_MONTH_10;
          this.evalMonthOnly10 = '　　';
          if (response.data[0].EVAL_MONTH_10 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth10 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_10,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly10 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_10,
              config.MONTH_WAREKI
            );
            this.evalYearMonth10 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_10,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth11 = response.data[0].EVAL_MONTH_11;
          this.evalMonthOnly11 = '　　';
          if (response.data[0].EVAL_MONTH_11 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth11 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_11,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly11 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_11,
              config.MONTH_WAREKI
            );
            this.evalYearMonth11 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_11,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth12 = response.data[0].EVAL_MONTH_12;
          this.evalMonthOnly12 = '　　';
          if (response.data[0].EVAL_MONTH_12 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth12 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_12,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
            this.evalMonthOnly12 = makeMonthOnlyFormatStr(
              response.data[0].EVAL_MONTH_12,
              config.MONTH_WAREKI
            );
            this.evalYearMonth12 = makeYearMonthFormatStr(
              response.data[0].EVAL_MONTH_12,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          // ##### 自己振り返り1
          this.taskSelf1Content1 = response.data[0].TASK_SELF_1_CONTENT_1;
          this.taskSelf1Content2 = response.data[0].TASK_SELF_1_CONTENT_2;
          this.taskSelf1Content3 = response.data[0].TASK_SELF_1_CONTENT_3;
          this.taskSelf1Content4 = response.data[0].TASK_SELF_1_CONTENT_4;
          this.taskSelf1Content5 = response.data[0].TASK_SELF_1_CONTENT_5;
          this.taskSelf1Content6 = response.data[0].TASK_SELF_1_CONTENT_6;
          this.taskSelf1Content7 = response.data[0].TASK_SELF_1_CONTENT_7;
          this.taskSelf1Content8 = response.data[0].TASK_SELF_1_CONTENT_8;
          this.taskSelf1Content9 = response.data[0].TASK_SELF_1_CONTENT_9;
          this.taskSelf1Content10 = response.data[0].TASK_SELF_1_CONTENT_10;
          this.taskSelf1Content11 = response.data[0].TASK_SELF_1_CONTENT_12;
          this.taskSelf1Content12 = response.data[0].TASK_SELF_1_CONTENT_12;

          // ##### 自己振り返り2
          this.taskSelf2Content1 = response.data[0].TASK_SELF_2_CONTENT_1;
          this.taskSelf2Content2 = response.data[0].TASK_SELF_2_CONTENT_2;
          this.taskSelf2Content3 = response.data[0].TASK_SELF_2_CONTENT_3;
          this.taskSelf2Content4 = response.data[0].TASK_SELF_2_CONTENT_4;
          this.taskSelf2Content5 = response.data[0].TASK_SELF_2_CONTENT_5;
          this.taskSelf2Content6 = response.data[0].TASK_SELF_2_CONTENT_6;
          this.taskSelf2Content7 = response.data[0].TASK_SELF_2_CONTENT_7;
          this.taskSelf2Content8 = response.data[0].TASK_SELF_2_CONTENT_8;
          this.taskSelf2Content9 = response.data[0].TASK_SELF_2_CONTENT_9;
          this.taskSelf2Content10 = response.data[0].TASK_SELF_2_CONTENT_10;
          this.taskSelf2Content11 = response.data[0].TASK_SELF_2_CONTENT_11;
          this.taskSelf2Content12 = response.data[0].TASK_SELF_2_CONTENT_12;

          // ##### 自己振り返り3
          this.taskSelf3Content1 = response.data[0].TASK_SELF_3_CONTENT_1;
          this.taskSelf3Content2 = response.data[0].TASK_SELF_3_CONTENT_2;
          this.taskSelf3Content3 = response.data[0].TASK_SELF_3_CONTENT_3;
          this.taskSelf3Content4 = response.data[0].TASK_SELF_3_CONTENT_4;
          this.taskSelf3Content5 = response.data[0].TASK_SELF_3_CONTENT_5;
          this.taskSelf3Content6 = response.data[0].TASK_SELF_3_CONTENT_6;
          this.taskSelf3Content7 = response.data[0].TASK_SELF_3_CONTENT_7;
          this.taskSelf3Content8 = response.data[0].TASK_SELF_3_CONTENT_8;
          this.taskSelf3Content9 = response.data[0].TASK_SELF_3_CONTENT_9;
          this.taskSelf3Content10 = response.data[0].TASK_SELF_3_CONTENT_10;
          this.taskSelf3Content11 = response.data[0].TASK_SELF_3_CONTENT_11;
          this.taskSelf3Content12 = response.data[0].TASK_SELF_3_CONTENT_12;

          // ##### 管理者振り返り1
          this.taskFirst1Content1 = response.data[0].TASK_MANAGE_1_CONTENT_1;
          this.taskFirst1Content2 = response.data[0].TASK_MANAGE_1_CONTENT_2;
          this.taskFirst1Content3 = response.data[0].TASK_MANAGE_1_CONTENT_3;
          this.taskFirst1Content4 = response.data[0].TASK_MANAGE_1_CONTENT_4;
          this.taskFirst1Content5 = response.data[0].TASK_MANAGE_1_CONTENT_5;
          this.taskFirst1Content6 = response.data[0].TASK_MANAGE_1_CONTENT_6;
          this.taskFirst1Content7 = response.data[0].TASK_MANAGE_1_CONTENT_7;
          this.taskFirst1Content8 = response.data[0].TASK_MANAGE_1_CONTENT_8;
          this.taskFirst1Content9 = response.data[0].TASK_MANAGE_1_CONTENT_9;
          this.taskFirst1Content10 = response.data[0].TASK_MANAGE_1_CONTENT_10;
          this.taskFirst1Content11 = response.data[0].TASK_MANAGE_1_CONTENT_11;
          this.taskFirst1Content12 = response.data[0].TASK_MANAGE_1_CONTENT_12;

          // ##### 管理者振り返り2
          this.taskFirst2Content1 = response.data[0].TASK_MANAGE_2_CONTENT_1;
          this.taskFirst2Content2 = response.data[0].TASK_MANAGE_2_CONTENT_2;
          this.taskFirst2Content3 = response.data[0].TASK_MANAGE_2_CONTENT_3;
          this.taskFirst2Content4 = response.data[0].TASK_MANAGE_2_CONTENT_4;
          this.taskFirst2Content5 = response.data[0].TASK_MANAGE_2_CONTENT_5;
          this.taskFirst2Content6 = response.data[0].TASK_MANAGE_2_CONTENT_6;
          this.taskFirst2Content7 = response.data[0].TASK_MANAGE_2_CONTENT_7;
          this.taskFirst2Content8 = response.data[0].TASK_MANAGE_2_CONTENT_8;
          this.taskFirst2Content9 = response.data[0].TASK_MANAGE_2_CONTENT_9;
          this.taskFirst2Content10 = response.data[0].TASK_MANAGE_2_CONTENT_10;
          this.taskFirst2Content11 = response.data[0].TASK_MANAGE_2_CONTENT_11;
          this.taskFirst2Content12 = response.data[0].TASK_MANAGE_2_CONTENT_12;

          // ##### 管理者振り返り3
          this.taskFirst3Content1 = response.data[0].TASK_MANAGE_3_CONTENT_1;
          this.taskFirst3Content2 = response.data[0].TASK_MANAGE_3_CONTENT_2;
          this.taskFirst3Content3 = response.data[0].TASK_MANAGE_3_CONTENT_3;
          this.taskFirst3Content4 = response.data[0].TASK_MANAGE_3_CONTENT_4;
          this.taskFirst3Content5 = response.data[0].TASK_MANAGE_3_CONTENT_5;
          this.taskFirst3Content6 = response.data[0].TASK_MANAGE_3_CONTENT_6;
          this.taskFirst3Content7 = response.data[0].TASK_MANAGE_3_CONTENT_7;
          this.taskFirst3Content8 = response.data[0].TASK_MANAGE_3_CONTENT_8;
          this.taskFirst3Content9 = response.data[0].TASK_MANAGE_3_CONTENT_9;
          this.taskFirst3Content10 = response.data[0].TASK_MANAGE_3_CONTENT_10;
          this.taskFirst3Content11 = response.data[0].TASK_MANAGE_3_CONTENT_11;
          this.taskFirst3Content12 = response.data[0].TASK_MANAGE_3_CONTENT_12;

          // ##### チャレンジ目標 #####
          this.challengeGoalTitle = response.data[0].CHALLENGE_GOAL_TITLE;
          this.chgExample = response.data[0].CHALLENGE_GOAL_GUIDE;
          this.challengeGoalRate = Number(response.data[0].CHALLENGE_GOAL_RATE);
          this.challengePowerScore = Number(
            response.data[0].CHALLENGE_GOAL_SCORE
          );

          //##### チャレンジ目標 サマリ start #####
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
                makeActTotalScore(
                  response.data[0].CHG_GOAL_1_SELF_SCORE_1,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_2,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_3,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_4,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_5,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_6,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_7,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_8,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_9,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_10,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_11,
                  response.data[0].CHG_GOAL_1_SELF_SCORE_12,
                  this.evalNum
                )
              ),
              CHG_FIRST_SCORE_TOTAL: Number(
                makeActTotalScore(
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_1,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_2,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_3,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_4,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_5,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_6,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_7,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_8,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_9,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_10,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_11,
                  response.data[0].CHG_GOAL_1_FIRST_SCORE_12,
                  this.evalNum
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

            this.itemsChgSummary.push(chgGoal1);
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
                makeActTotalScore(
                  response.data[0].CHG_GOAL_2_SELF_SCORE_1,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_2,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_3,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_4,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_5,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_6,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_7,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_8,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_9,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_10,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_11,
                  response.data[0].CHG_GOAL_2_SELF_SCORE_12,
                  this.evalNum
                )
              ),
              CHG_FIRST_SCORE_TOTAL: Number(
                makeActTotalScore(
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_1,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_2,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_3,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_4,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_5,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_6,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_7,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_8,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_9,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_10,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_11,
                  response.data[0].CHG_GOAL_2_FIRST_SCORE_12,
                  this.evalNum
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

            this.itemsChgSummary.push(chgGoal2);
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
                makeActTotalScore(
                  response.data[0].CHG_GOAL_3_SELF_SCORE_1,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_2,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_3,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_4,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_5,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_6,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_7,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_8,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_9,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_10,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_11,
                  response.data[0].CHG_GOAL_3_SELF_SCORE_12,
                  this.evalNum
                )
              ),
              CHG_FIRST_SCORE_TOTAL: Number(
                makeActTotalScore(
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_1,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_2,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_3,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_4,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_5,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_6,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_7,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_8,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_9,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_10,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_11,
                  response.data[0].CHG_GOAL_3_FIRST_SCORE_12,
                  this.evalNum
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

            this.itemsChgSummary.push(chgGoal3);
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
                makeActTotalScore(
                  response.data[0].CHG_GOAL_4_SELF_SCORE_1,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_2,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_3,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_4,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_5,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_6,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_7,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_8,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_9,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_10,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_11,
                  response.data[0].CHG_GOAL_4_SELF_SCORE_12,
                  this.evalNum
                )
              ),
              CHG_FIRST_SCORE_TOTAL: Number(
                makeActTotalScore(
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_1,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_2,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_3,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_4,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_5,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_6,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_7,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_8,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_9,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_10,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_11,
                  response.data[0].CHG_GOAL_4_FIRST_SCORE_12,
                  this.evalNum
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

            this.itemsChgSummary.push(chgGoal4);
          }
          //##### チャレンジ目標 サマリ end #####

          //##### チャレンジ目標 詳細 start #####
          // チャレンジ目標ヘッダー作成
          this.headersChgEmt = makeChgHeader(response.data[0]);

          //##### チャレンジ目標1
          this.chgContent1 = response.data[0].CHG_GOAL_1_CONTENT;
          // 自己・一次評価設定
          this.itemsChgEmt1 = makeChgEmt(
            response.data[0],
            response.data[0].CHG_GOAL_1_SELF_SCORE_1,
            response.data[0].CHG_GOAL_1_SELF_SCORE_2,
            response.data[0].CHG_GOAL_1_SELF_SCORE_3,
            response.data[0].CHG_GOAL_1_SELF_SCORE_4,
            response.data[0].CHG_GOAL_1_SELF_SCORE_5,
            response.data[0].CHG_GOAL_1_SELF_SCORE_6,
            response.data[0].CHG_GOAL_1_SELF_SCORE_7,
            response.data[0].CHG_GOAL_1_SELF_SCORE_8,
            response.data[0].CHG_GOAL_1_SELF_SCORE_9,
            response.data[0].CHG_GOAL_1_SELF_SCORE_10,
            response.data[0].CHG_GOAL_1_SELF_SCORE_11,
            response.data[0].CHG_GOAL_1_SELF_SCORE_12,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_12
          );

          // 二次評価設定
          this.chgGoalSecondScore1 = Number(
            convertInitScoreVal(response.data[0].CHG_GOAL_1_SECOND_SCORE_TOTAL)
          );
          // ウェイト
          this.chgWeight1 = Number(response.data[0].CHG_GOAL_1_WEIGHT);
          // 目標数
          this.chgGoalGoalVal1 = Number(response.data[0].CHG_GOAL_1_GOAL_VAL);
          // 評価点数
          this.chgGoalCalcScore1 = calcChgEvlScoreMathFloor(
            this.chgGoalSecondScore1,
            this.chgGoalGoalVal1,
            this.chgWeight1
          );

          // 自己評価合計
          this.chgGoal1SelfTotal = makeActTotalScore(
            response.data[0].CHG_GOAL_1_SELF_SCORE_1,
            response.data[0].CHG_GOAL_1_SELF_SCORE_2,
            response.data[0].CHG_GOAL_1_SELF_SCORE_3,
            response.data[0].CHG_GOAL_1_SELF_SCORE_4,
            response.data[0].CHG_GOAL_1_SELF_SCORE_5,
            response.data[0].CHG_GOAL_1_SELF_SCORE_6,
            response.data[0].CHG_GOAL_1_SELF_SCORE_7,
            response.data[0].CHG_GOAL_1_SELF_SCORE_8,
            response.data[0].CHG_GOAL_1_SELF_SCORE_9,
            response.data[0].CHG_GOAL_1_SELF_SCORE_10,
            response.data[0].CHG_GOAL_1_SELF_SCORE_11,
            response.data[0].CHG_GOAL_1_SELF_SCORE_12,
            this.evalNum
          );

          // 一次評価合計
          this.chgGoal1FirstTotal = makeActTotalScore(
            response.data[0].CHG_GOAL_1_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_1_FIRST_SCORE_12,
            this.evalNum
          );

          // 評価点数平均（(自己評価 + 一次評価) / 2)
          this.chgGoal1Score1 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_1),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_1),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_1
          );
          this.chgGoal1Score2 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_2),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_2),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_2
          );
          this.chgGoal1Score3 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_3),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_3),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_3
          );
          this.chgGoal1Score4 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_4),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_4),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_4
          );
          this.chgGoal1Score5 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_5),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_5),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_5
          );
          this.chgGoal1Score6 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_6),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_6),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_6
          );
          this.chgGoal1Score7 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_7),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_7),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_7
          );
          this.chgGoal1Score8 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_8),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_8),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_8
          );
          this.chgGoal1Score9 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_9),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_9),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_9
          );
          this.chgGoal1Score10 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_10),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_10),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_10
          );
          this.chgGoal1Score11 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_11),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_11),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_11
          );
          this.chgGoal1Score12 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_1_SELF_SCORE_12),
            Number(response.data[0].CHG_GOAL_1_FIRST_SCORE_12),
            this.chgGoalGoalVal1,
            response.data[0].EVAL_MONTH_12
          );

          this.chgGoal1Total = calcAvarageScoreMathFloor(
            this.chgGoal1SelfTotal,
            this.chgGoal1FirstTotal,
            this.chgGoal1GoalVal
          );

          //##### チャレンジ目標2
          this.chgContent2 = response.data[0].CHG_GOAL_2_CONTENT;
          // 自己・一次評価設定
          this.itemsChgEmt2 = makeChgEmt(
            response.data[0],
            response.data[0].CHG_GOAL_2_SELF_SCORE_1,
            response.data[0].CHG_GOAL_2_SELF_SCORE_2,
            response.data[0].CHG_GOAL_2_SELF_SCORE_3,
            response.data[0].CHG_GOAL_2_SELF_SCORE_4,
            response.data[0].CHG_GOAL_2_SELF_SCORE_5,
            response.data[0].CHG_GOAL_2_SELF_SCORE_6,
            response.data[0].CHG_GOAL_2_SELF_SCORE_7,
            response.data[0].CHG_GOAL_2_SELF_SCORE_8,
            response.data[0].CHG_GOAL_2_SELF_SCORE_9,
            response.data[0].CHG_GOAL_2_SELF_SCORE_10,
            response.data[0].CHG_GOAL_2_SELF_SCORE_11,
            response.data[0].CHG_GOAL_2_SELF_SCORE_12,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_12
          );

          // 二次評価設定
          this.chgGoalSecondScore2 = Number(
            convertInitScoreVal(response.data[0].CHG_GOAL_2_SECOND_SCORE_TOTAL)
          );
          // ウェイト
          this.chgWeight2 = Number(response.data[0].CHG_GOAL_2_WEIGHT);
          // 目標数
          this.chgGoalGoalVal2 = Number(response.data[0].CHG_GOAL_2_GOAL_VAL);
          // 評価点数
          this.chgGoalCalcScore2 = calcChgEvlScoreMathFloor(
            this.chgGoalSecondScore2,
            this.chgGoalGoalVal2,
            this.chgWeight2
          );

          // 自己評価合計
          this.chgGoal2SelfTotal = makeActTotalScore(
            response.data[0].CHG_GOAL_2_SELF_SCORE_1,
            response.data[0].CHG_GOAL_2_SELF_SCORE_2,
            response.data[0].CHG_GOAL_2_SELF_SCORE_3,
            response.data[0].CHG_GOAL_2_SELF_SCORE_4,
            response.data[0].CHG_GOAL_2_SELF_SCORE_5,
            response.data[0].CHG_GOAL_2_SELF_SCORE_6,
            response.data[0].CHG_GOAL_2_SELF_SCORE_7,
            response.data[0].CHG_GOAL_2_SELF_SCORE_8,
            response.data[0].CHG_GOAL_2_SELF_SCORE_9,
            response.data[0].CHG_GOAL_2_SELF_SCORE_10,
            response.data[0].CHG_GOAL_2_SELF_SCORE_11,
            response.data[0].CHG_GOAL_2_SELF_SCORE_12,
            this.evalNum
          );

          // 一次評価合計
          this.chgGoal2FirstTotal = makeActTotalScore(
            response.data[0].CHG_GOAL_2_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_2_FIRST_SCORE_12,
            this.evalNum
          );

          // 評価点数平均（(自己評価 + 一次評価) / 2)
          this.chgGoal2Score1 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_1),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_1),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_1
          );
          this.chgGoal2Score2 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_2),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_2),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_2
          );
          this.chgGoal2Score3 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_3),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_3),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_3
          );
          this.chgGoal2Score4 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_4),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_4),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_4
          );
          this.chgGoal2Score5 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_5),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_5),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_5
          );
          this.chgGoal2Score6 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_6),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_6),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_6
          );
          this.chgGoal2Score7 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_7),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_7),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_7
          );
          this.chgGoal2Score8 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_8),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_8),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_8
          );
          this.chgGoal2Score9 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_9),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_9),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_9
          );
          this.chgGoal2Score10 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_10),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_10),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_10
          );
          this.chgGoal2Score11 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_11),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_11),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_11
          );
          this.chgGoal2Score12 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_2_SELF_SCORE_12),
            Number(response.data[0].CHG_GOAL_2_FIRST_SCORE_12),
            this.chgGoalGoalVal2,
            response.data[0].EVAL_MONTH_12
          );

          this.chgGoal2Total = calcAvarageScoreMathFloor(
            this.chgGoal2SelfTotal,
            this.chgGoal2FirstTotal,
            this.chgGoal2GoalVal
          );

          //##### チャレンジ目標3
          this.chgContent3 = response.data[0].CHG_GOAL_3_CONTENT;
          // 自己・一次評価設定
          this.itemsChgEmt3 = makeChgEmt(
            response.data[0],
            response.data[0].CHG_GOAL_3_SELF_SCORE_1,
            response.data[0].CHG_GOAL_3_SELF_SCORE_2,
            response.data[0].CHG_GOAL_3_SELF_SCORE_3,
            response.data[0].CHG_GOAL_3_SELF_SCORE_4,
            response.data[0].CHG_GOAL_3_SELF_SCORE_5,
            response.data[0].CHG_GOAL_3_SELF_SCORE_6,
            response.data[0].CHG_GOAL_3_SELF_SCORE_7,
            response.data[0].CHG_GOAL_3_SELF_SCORE_8,
            response.data[0].CHG_GOAL_3_SELF_SCORE_9,
            response.data[0].CHG_GOAL_3_SELF_SCORE_10,
            response.data[0].CHG_GOAL_3_SELF_SCORE_11,
            response.data[0].CHG_GOAL_3_SELF_SCORE_12,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_12
          );

          // 二次評価設定
          this.chgGoalSecondScore3 = Number(
            convertInitScoreVal(response.data[0].CHG_GOAL_3_SECOND_SCORE_TOTAL)
          );
          // ウェイト
          this.chgWeight3 = Number(response.data[0].CHG_GOAL_3_WEIGHT);
          // 目標数
          this.chgGoalGoalVal3 = Number(response.data[0].CHG_GOAL_3_GOAL_VAL);
          // 評価点数
          this.chgGoalCalcScore3 = calcChgEvlScoreMathFloor(
            this.chgGoalSecondScore3,
            this.chgGoalGoalVal3,
            this.chgWeight3
          );

          // 自己評価合計
          this.chgGoal3SelfTotal = makeActTotalScore(
            response.data[0].CHG_GOAL_3_SELF_SCORE_1,
            response.data[0].CHG_GOAL_3_SELF_SCORE_2,
            response.data[0].CHG_GOAL_3_SELF_SCORE_3,
            response.data[0].CHG_GOAL_3_SELF_SCORE_4,
            response.data[0].CHG_GOAL_3_SELF_SCORE_5,
            response.data[0].CHG_GOAL_3_SELF_SCORE_6,
            response.data[0].CHG_GOAL_3_SELF_SCORE_7,
            response.data[0].CHG_GOAL_3_SELF_SCORE_8,
            response.data[0].CHG_GOAL_3_SELF_SCORE_9,
            response.data[0].CHG_GOAL_3_SELF_SCORE_10,
            response.data[0].CHG_GOAL_3_SELF_SCORE_11,
            response.data[0].CHG_GOAL_3_SELF_SCORE_12,
            this.evalNum
          );

          // 一次評価合計
          this.chgGoal3FirstTotal = makeActTotalScore(
            response.data[0].CHG_GOAL_3_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_3_FIRST_SCORE_12,
            this.evalNum
          );

          // 評価点数平均（(自己評価 + 一次評価) / 2)
          this.chgGoal3Score1 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_1),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_1),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_1
          );
          this.chgGoal3Score2 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_2),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_2),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_2
          );
          this.chgGoal3Score3 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_3),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_3),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_3
          );
          this.chgGoal3Score4 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_4),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_4),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_4
          );
          this.chgGoal3Score5 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_5),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_5),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_5
          );
          this.chgGoal3Score6 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_6),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_6),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_6
          );
          this.chgGoal3Score7 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_7),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_7),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_7
          );
          this.chgGoal3Score8 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_8),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_8),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_8
          );
          this.chgGoal3Score9 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_9),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_9),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_9
          );
          this.chgGoal3Score10 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_10),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_10),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_10
          );
          this.chgGoal3Score11 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_11),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_11),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_11
          );
          this.chgGoal3Score12 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_3_SELF_SCORE_12),
            Number(response.data[0].CHG_GOAL_3_FIRST_SCORE_12),
            this.chgGoalGoalVal3,
            response.data[0].EVAL_MONTH_12
          );

          this.chgGoal3Total = calcAvarageScoreMathFloor(
            this.chgGoal3SelfTotal,
            this.chgGoal3FirstTotal,
            this.chgGoal3GoalVal
          );

          //##### チャレンジ目標4
          this.chgContent4 = response.data[0].CHG_GOAL_4_CONTENT;
          // 自己・一次評価設定
          this.itemsChgEmt4 = makeChgEmt(
            response.data[0],
            response.data[0].CHG_GOAL_4_SELF_SCORE_1,
            response.data[0].CHG_GOAL_4_SELF_SCORE_2,
            response.data[0].CHG_GOAL_4_SELF_SCORE_3,
            response.data[0].CHG_GOAL_4_SELF_SCORE_4,
            response.data[0].CHG_GOAL_4_SELF_SCORE_5,
            response.data[0].CHG_GOAL_4_SELF_SCORE_6,
            response.data[0].CHG_GOAL_4_SELF_SCORE_7,
            response.data[0].CHG_GOAL_4_SELF_SCORE_8,
            response.data[0].CHG_GOAL_4_SELF_SCORE_9,
            response.data[0].CHG_GOAL_4_SELF_SCORE_10,
            response.data[0].CHG_GOAL_4_SELF_SCORE_11,
            response.data[0].CHG_GOAL_4_SELF_SCORE_12,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_12
          );

          // 二次評価設定
          this.chgGoalSecondScore4 = Number(
            convertInitScoreVal(response.data[0].CHG_GOAL_4_SECOND_SCORE_TOTAL)
          );
          // ウェイト
          this.chgWeight4 = Number(response.data[0].CHG_GOAL_4_WEIGHT);
          // 目標数
          this.chgGoalGoalVal4 = Number(response.data[0].CHG_GOAL_4_GOAL_VAL);
          // 評価点数
          this.chgGoalCalcScore4 = calcChgEvlScoreMathFloor(
            this.chgGoalSecondScore4,
            this.chgGoalGoalVal4,
            this.chgWeight4
          );

          // 自己評価合計
          this.chgGoal4SelfTotal = makeActTotalScore(
            response.data[0].CHG_GOAL_4_SELF_SCORE_1,
            response.data[0].CHG_GOAL_4_SELF_SCORE_2,
            response.data[0].CHG_GOAL_4_SELF_SCORE_3,
            response.data[0].CHG_GOAL_4_SELF_SCORE_4,
            response.data[0].CHG_GOAL_4_SELF_SCORE_5,
            response.data[0].CHG_GOAL_4_SELF_SCORE_6,
            response.data[0].CHG_GOAL_4_SELF_SCORE_7,
            response.data[0].CHG_GOAL_4_SELF_SCORE_8,
            response.data[0].CHG_GOAL_4_SELF_SCORE_9,
            response.data[0].CHG_GOAL_4_SELF_SCORE_10,
            response.data[0].CHG_GOAL_4_SELF_SCORE_11,
            response.data[0].CHG_GOAL_4_SELF_SCORE_12,
            this.evalNum
          );

          // 一次評価合計
          this.chgGoal4FirstTotal = makeActTotalScore(
            response.data[0].CHG_GOAL_4_FIRST_SCORE_1,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_2,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_3,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_4,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_5,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_6,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_7,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_8,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_9,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_10,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_11,
            response.data[0].CHG_GOAL_4_FIRST_SCORE_12,
            this.evalNum
          );

          // 評価点数平均（(自己評価 + 一次評価) / 2)
          this.chgGoal4Score1 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_1),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_1),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_1
          );
          this.chgGoal4Score2 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_2),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_2),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_2
          );
          this.chgGoal4Score3 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_3),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_3),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_3
          );
          this.chgGoal4Score4 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_4),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_4),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_4
          );
          this.chgGoal4Score5 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_5),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_5),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_5
          );
          this.chgGoal4Score6 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_6),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_6),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_6
          );
          this.chgGoal4Score7 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_7),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_7),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_7
          );
          this.chgGoal4Score8 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_8),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_8),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_8
          );
          this.chgGoal4Score9 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_9),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_9),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_9
          );
          this.chgGoal4Score10 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_10),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_10),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_10
          );
          this.chgGoal4Score11 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_11),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_11),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_11
          );
          this.chgGoal4Score12 = calcAvarageScoreMathFloorUsePrint(
            Number(response.data[0].CHG_GOAL_4_SELF_SCORE_12),
            Number(response.data[0].CHG_GOAL_4_FIRST_SCORE_12),
            this.chgGoalGoalVal4,
            response.data[0].EVAL_MONTH_12
          );

          this.chgGoal4Total = calcAvarageScoreMathFloor(
            this.chgGoal4SelfTotal,
            this.chgGoal4FirstTotal,
            this.chgGoal4GoalVal
          );

          // ##### チャレンジ評価合計
          this.challengePowerScore = totalChgEvlScoreMathFloor(
            this.chgGoalCalcScore1,
            this.chgGoalCalcScore2,
            this.chgGoalCalcScore3,
            this.chgGoalCalcScore4
          );
          //##### チャレンジ目標 詳細 END #####

          // ##### 人間力 #####
          this.humanPowerRate = Number(response.data[0].HUMAN_POWER_RATE);

          // ##### 評価点数合計算出
          this.evaluationScore =
            this.humanPowerScore + this.challengePowerScore;

          this.actEmtGoalVal = Number(response.data[0].ACT_EMT_GOAL_VAL); // 行動要素目標値
          if (this.humanPowerRate > 0) {
            // 人間力データ表示
            this.isShowAct = true;

            this.humanPowerTitle = response.data[0].HUMAN_POWER_TITLE;

            // 人間力ヘッダー作成
            this.headersActEmt = makeActHeader(response.data[0]);

            //##### 行動内容サマリ START #####
            // 行動要素1-1
            if (
              response.data[0].ACT_EMT_1_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_1_GOAL1_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_1_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_1_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: this.actEmt1Goal1EvalScore,
                EVAL_SCORE_SHOW: this.actEmt1Goal1EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt1_1);
            }
            // 行動要素1-2
            if (
              response.data[0].ACT_EMT_1_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_1_GOAL2_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_1_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_1_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: this.actEmt1Goal2EvalScore,
                EVAL_SCORE_SHOW: this.actEmt1Goal2EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt1_2);
            }

            // 行動要素2-1
            if (
              response.data[0].ACT_EMT_2_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_2_GOAL1_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_2_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_2_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: this.actEmt2Goal1EvalScore,
                EVAL_SCORE_SHOW: this.actEmt2Goal1EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt2_1);
            }
            // 行動要素2-2
            if (
              response.data[0].ACT_EMT_2_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_2_GOAL2_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_2_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_2_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: this.actEmt2Goal2EvalScore,
                EVAL_SCORE_SHOW: this.actEmt2Goal2EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt2_2);
            }
            // 行動要素3-1
            if (
              response.data[0].ACT_EMT_3_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_3_GOAL1_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_3_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_3_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: this.actEmt3Goal1EvalScore,
                EVAL_SCORE_SHOW: this.actEmt3Goal1EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt3_1);
            }
            // 行動要素3-2
            if (
              response.data[0].ACT_EMT_3_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_3_GOAL2_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_3_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_3_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: this.actEmt3Goal2EvalScore,
                EVAL_SCORE_SHOW: this.actEmt3Goal2EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt3_2);
            }

            // 行動要素4-1
            if (
              response.data[0].ACT_EMT_4_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_4_GOAL1_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_4_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_4_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: this.actEmt4Goal1EvalScore,
                EVAL_SCORE_SHOW: this.actEmt4Goal1EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt4_1);
            }
            // 行動要素4-2
            if (
              response.data[0].ACT_EMT_4_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_4_GOAL2_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_4_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_4_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: this.actEmt4Goal2EvalScore,
                EVAL_SCORE_SHOW: this.actEmt4Goal2EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt4_2);
            }

            // 行動要素5-1
            if (
              response.data[0].ACT_EMT_5_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_5_GOAL1_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_5_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_5_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: this.actEmt5Goal1EvalScore,
                EVAL_SCORE_SHOW: this.actEmt5Goal1EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt5_1);
            }
            // 行動要素5-2
            if (
              response.data[0].ACT_EMT_5_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_5_GOAL2_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_5_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_5_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: this.actEmt5Goal2EvalScore,
                EVAL_SCORE_SHOW: this.actEmt5Goal2EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt5_2);
            }

            // 行動要素6-1
            if (
              response.data[0].ACT_EMT_6_CONTENT1 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_6_GOAL1_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_6_WEIGHT1),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_6_WEIGHT1
                ).toFixed(1),
                EVAL_SCORE: this.actEmt6Goal1EvalScore,
                EVAL_SCORE_SHOW: this.actEmt6Goal1EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt6_1);
            }
            // 行動要素6-2
            if (
              response.data[0].ACT_EMT_6_CONTENT2 != config.GOAL_EMPTY_STRING
            ) {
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
                SELF_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_12,
                  this.evalNum
                ),
                FIRST_SCORE_TOTAL: makeActTotalScore(
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_12,
                  this.evalNum
                ),
                SECOND_SCORE: Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_6_GOAL2_SECOND_SCORE
                  )
                ),
                ACT_EMT_GOAL_VAL: Number(response.data[0].ACT_EMT_GOAL_VAL),
                ACT_EMT_WEIGHT: Number(response.data[0].ACT_EMT_6_WEIGHT2),
                ACT_EMT_WEIGHT_SHOW: Number(
                  response.data[0].ACT_EMT_6_WEIGHT2
                ).toFixed(1),
                EVAL_SCORE: this.actEmt6Goal2EvalScore,
                EVAL_SCORE_SHOW: this.actEmt6Goal2EvalScore.toFixed(1),
              };
              this.itemsActSummary.push(actEmt6_2);
            }
            //##### 行動内容サマリ END #####

            //##### 行動内容詳細 START #####
            //##### 行動要素1
            if (response.data[0].ACT_EMT_1_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt1Name = true;
              this.actEmt1Name = response.data[0].ACT_EMT_1_NAME;

              // 行動内容1-1
              if (
                response.data[0].ACT_EMT_1_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt1Content1 = true;
                this.actEmt1Content1 = response.data[0].ACT_EMT_1_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt1_1 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_1_GOAL1_SELF_SCORE_12,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_1_GOAL1_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt1Goal1SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_1_GOAL1_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt1Weight1 = Number(
                  response.data[0].ACT_EMT_1_WEIGHT1
                );
                // 評価点数
                this.actEmt1Goal1CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt1Goal1SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt1Weight1
                );
              } else {
                this.isShowActEmt1Content1 = false;
              }
              // 行動内容1-2
              if (
                response.data[0].ACT_EMT_1_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt1Content2 = true;
                this.actEmt1Content2 = response.data[0].ACT_EMT_1_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt1_2 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_1_GOAL2_SELF_SCORE_12,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_1_GOAL2_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt1Goal2SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_1_GOAL2_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt1Weight2 = Number(
                  response.data[0].ACT_EMT_1_WEIGHT2
                );
                // 評価点数
                this.actEmt1Goal2CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt1Goal2SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt1Weight2
                );
              } else {
                this.isShowActEmt1Content2 = false;
              }
            } else {
              this.isShowActEmt1Name = false;
            }
            //##### 行動要素2
            if (response.data[0].ACT_EMT_2_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt2Name = true;
              this.actEmt2Name = response.data[0].ACT_EMT_2_NAME;

              // 行動内容2-1
              if (
                response.data[0].ACT_EMT_2_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt2Content1 = true;
                this.actEmt2Content1 = response.data[0].ACT_EMT_2_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt2_1 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_2_GOAL1_SELF_SCORE_12,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_2_GOAL1_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt2Goal1SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_2_GOAL1_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt2Weight1 = Number(
                  response.data[0].ACT_EMT_2_WEIGHT1
                );
                // 評価点数
                this.actEmt2Goal1CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt2Goal1SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt2Weight1
                );
              } else {
                this.isShowActEmt2Content1 = false;
              }
              // 行動内容2-2
              if (
                response.data[0].ACT_EMT_2_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt2Content2 = true;
                this.actEmt2Content2 = response.data[0].ACT_EMT_2_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt2_2 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_2_GOAL2_SELF_SCORE_12,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_2_GOAL2_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt2Goal2SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_2_GOAL2_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt2Weight2 = Number(
                  response.data[0].ACT_EMT_2_WEIGHT2
                );
                // 評価点数
                this.actEmt2Goal2CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt2Goal2SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt2Weight2
                );
              } else {
                this.isShowActEmt2Content2 = false;
              }
            } else {
              this.isShowActEmt2Name = false;
            }
            //##### 行動要素3
            if (response.data[0].ACT_EMT_3_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt3Name = true;
              this.actEmt3Name = response.data[0].ACT_EMT_3_NAME;

              // 行動内容3-1
              if (
                response.data[0].ACT_EMT_3_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt3Content1 = true;
                this.actEmt3Content1 = response.data[0].ACT_EMT_3_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt3_1 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_3_GOAL1_SELF_SCORE_12,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_3_GOAL1_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt3Goal1SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_3_GOAL1_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt3Weight1 = Number(
                  response.data[0].ACT_EMT_3_WEIGHT1
                );
                // 評価点数
                this.actEmt3Goal1CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt3Goal1SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt3Weight1
                );
              } else {
                this.isShowActEmt3Content1 = false;
              }
              // 行動内容3-2
              if (
                response.data[0].ACT_EMT_3_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt3Content2 = true;
                this.actEmt3Content2 = response.data[0].ACT_EMT_3_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt3_2 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_3_GOAL2_SELF_SCORE_12,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_3_GOAL2_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt3Goal2SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_3_GOAL2_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt3Weight2 = Number(
                  response.data[0].ACT_EMT_3_WEIGHT2
                );
                // 評価点数
                this.actEmt3Goal2CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt3Goal2SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt3Weight2
                );
              } else {
                this.isShowActEmt3Content2 = false;
              }
            } else {
              this.isShowActEmt3Name = false;
            }
            //##### 行動要素4
            if (response.data[0].ACT_EMT_4_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt4Name = true;
              this.actEmt4Name = response.data[0].ACT_EMT_4_NAME;

              // 行動内容4-1
              if (
                response.data[0].ACT_EMT_4_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt4Content1 = true;
                this.actEmt4Content1 = response.data[0].ACT_EMT_4_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt4_1 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_4_GOAL1_SELF_SCORE_12,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_4_GOAL1_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt4Goal1SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_4_GOAL1_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt4Weight1 = Number(
                  response.data[0].ACT_EMT_4_WEIGHT1
                );
                // 評価点数
                this.actEmt4Goal1CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt4Goal1SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt4Weight1
                );
              } else {
                this.isShowActEmt4Content1 = false;
              }
              // 行動内容4-2
              if (
                response.data[0].ACT_EMT_4_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt4Content2 = true;
                this.actEmt4Content2 = response.data[0].ACT_EMT_4_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt4_2 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_4_GOAL2_SELF_SCORE_12,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_4_GOAL2_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt4Goal2SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_4_GOAL2_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt4Weight2 = Number(
                  response.data[0].ACT_EMT_4_WEIGHT2
                );
                // 評価点数
                this.actEmt4Goal2CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt4Goal2SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt4Weight2
                );
              } else {
                this.isShowActEmt4Content2 = false;
              }
            } else {
              this.isShowActEmt4Name = false;
            }
            //##### 行動要素5
            if (response.data[0].ACT_EMT_5_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt5Name = true;
              this.actEmt5Name = response.data[0].ACT_EMT_5_NAME;

              // 行動内容5-1
              if (
                response.data[0].ACT_EMT_5_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt5Content1 = true;
                this.actEmt5Content1 = response.data[0].ACT_EMT_5_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt5_1 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_5_GOAL1_SELF_SCORE_12,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_5_GOAL1_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt5Goal1SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_5_GOAL1_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt5Weight1 = Number(
                  response.data[0].ACT_EMT_5_WEIGHT1
                );
                // 評価点数
                this.actEmt5Goal1CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt5Goal1SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt5Weight1
                );
              } else {
                this.isShowActEmt5Content1 = false;
              }
              // 行動内容5-2
              if (
                response.data[0].ACT_EMT_5_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt5Content2 = true;
                this.actEmt5Content2 = response.data[0].ACT_EMT_5_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt5_2 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_5_GOAL2_SELF_SCORE_12,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_5_GOAL2_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt5Goal2SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_5_GOAL2_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt5Weight2 = Number(
                  response.data[0].ACT_EMT_5_WEIGHT2
                );
                // 評価点数
                this.actEmt5Goal2CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt5Goal2SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt5Weight2
                );
              } else {
                this.isShowActEmt5Content2 = false;
              }
            } else {
              this.isShowActEmt5Name = false;
            }
            //##### 行動要素6
            if (response.data[0].ACT_EMT_6_NAME != config.GOAL_EMPTY_STRING) {
              this.isShowActEmt6Name = true;
              this.actEmt6Name = response.data[0].ACT_EMT_6_NAME;

              // 行動内容6-1
              if (
                response.data[0].ACT_EMT_6_CONTENT1 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt6Content1 = true;
                this.actEmt6Content1 = response.data[0].ACT_EMT_6_CONTENT1;

                // 自己・一次評価設定
                this.itemsActEmt6_1 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_1,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_2,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_3,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_4,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_5,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_6,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_7,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_8,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_9,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_10,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_11,
                  response.data[0].ACT_EMT_6_GOAL1_SELF_SCORE_12,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_6_GOAL1_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt6Goal1SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_6_GOAL1_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt6Weight1 = Number(
                  response.data[0].ACT_EMT_6_WEIGHT1
                );
                // 評価点数
                this.actEmt6Goal1CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt6Goal1SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt6Weight1
                );
              } else {
                this.isShowActEmt6Content1 = false;
              }
              // 行動内容6-2
              if (
                response.data[0].ACT_EMT_6_CONTENT2 != config.GOAL_EMPTY_STRING
              ) {
                this.isShowActEmt6Content2 = true;
                this.actEmt6Content2 = response.data[0].ACT_EMT_6_CONTENT2;

                // 自己・一次評価設定
                this.itemsActEmt6_2 = makeActEmt(
                  response.data[0],
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_1,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_2,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_3,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_4,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_5,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_6,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_7,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_8,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_9,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_10,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_11,
                  response.data[0].ACT_EMT_6_GOAL2_SELF_SCORE_12,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_1,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_2,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_3,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_4,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_5,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_6,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_7,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_8,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_9,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_10,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_11,
                  response.data[0].ACT_EMT_6_GOAL2_FIRST_SCORE_12,
                  this.symbolPoint1,
                  this.symbolPoint2,
                  this.symbolPoint3,
                  this.symbolPoint4,
                  this.symbolPoint5,
                  this.symbolMark1,
                  this.symbolMark2,
                  this.symbolMark3,
                  this.symbolMark4,
                  this.symbolMark5
                );

                // 二次評価設定
                this.actEmt6Goal2SecondScore = Number(
                  convertInitScoreVal(
                    response.data[0].ACT_EMT_6_GOAL2_SECOND_SCORE
                  )
                );
                // ウェイト
                this.actEmt6Weight2 = Number(
                  response.data[0].ACT_EMT_6_WEIGHT2
                );
                // 評価点数
                this.actEmt6Goal2CalcScore = calcActEvlScoreMathFloor(
                  this.actEmt6Goal2SecondScore,
                  this.actEmtGoalVal,
                  this.actEmt6Weight2
                );
                //##### 行動内容詳細 END #####
              } else {
                this.isShowActEmt6Content2 = false;
              }
            } else {
              this.isShowActEmt6Name = false;
            }

            //##### 人間力評価点数合計
            this.humanPowerScore = totalActEvlScoreMathFloor(
              this.actEmt1Goal1CalcScore,
              this.actEmt1Goal2CalcScore,
              this.actEmt2Goal1CalcScore,
              this.actEmt2Goal2CalcScore,
              this.actEmt3Goal1CalcScore,
              this.actEmt3Goal2CalcScore,
              this.actEmt4Goal1CalcScore,
              this.actEmt4Goal2CalcScore,
              this.actEmt5Goal1CalcScore,
              this.actEmt5Goal2CalcScore,
              this.actEmt6Goal1CalcScore,
              this.actEmt6Goal2CalcScore
            );
          } else {
            // 人間力非表示
            this.isShowAct = false;
          }

          //##### 合計点数表示
          var localHumanPowerScore = this.humanPowerScore * 10;
          var localChallengePowerScore = this.challengePowerScore * 10;
          var localEvaluationScore =
            localHumanPowerScore + localChallengePowerScore;
          this.evaluationScore = Math.floor(localEvaluationScore) / 10;

          //##### 評価ランク取得処理
          this.getRankSetting();

          // 親コンポーネントにメッセージ表示
          this.sendMessage();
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
    async getRankSetting() {
      this.loading = true;

      // ユーザ情報取得
      let userInfo = getSessionStorageItem();

      // セッションチェック
      if (userInfo == null) {
        this.$refs.dialog.open(
          'error',
          message.MSG_ERROR_SESSION + message.MSG_ERROR_SESSION_DETAIL
        );
        this.loading = false;
        return;
      }

      await axios
        .get(
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/rank/' +
            userInfo.SESSION_ID +
            '/' +
            userInfo.USER_ID +
            '/' +
            userInfo.ORGANIZATION_KEY
        )
        .then((response) => {
          // ランク設定データ取得
          var rankName = 'ランク設定の該当なし';
          this.isRankSetting = false;
          for (var i = 0; i < response.data.length; i++) {
            var rankScoreStart = Number(response.data[i].RANK_SCORE_START) * 10;
            var rankScoreEnd = Number(response.data[i].RANK_SCORE_END) * 10;
            var finalScore = Number(this.evaluationScore) * 10;
            if (finalScore >= rankScoreStart && finalScore <= rankScoreEnd) {
              rankName = response.data[i].RANK_SETTING_NAME;
              // ランク名表示
              this.isRankSetting = true;
              break;
            }
          }
          // ランク名設定
          this.rankSettingNameUser = rankName;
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
      // ローディング画像終了
      this.loading = false;
    },
    async get_symbol() {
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
          config.CONNECT_EVALUATIONS_URL +
            '/Evaluations/manages/period/primary/' +
            this.userInfo.SESSION_ID +
            '/' +
            this.userInfo.USER_ID +
            '/' +
            this.periodIdDbUse
        )
        .then((response) => {
          // 年度情報取得
          this.periodStartDate = response.data[0].PERIOD_START_DATE;
          this.periodEndDate = response.data[0].PERIOD_END_DATE;
          this.goalInterval = Number(response.data[0].GOAL_INTERVAL);
          // 評価年月データ作成
          this.makeEvalMonthDto(
            this.periodStartDate,
            this.periodEndDate,
            this.goalInterval
          );

          // 評価記号データ取得
          const items = response.data[0];
          this.symbolMark1 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_1
          );
          this.symbolMark2 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_2
          );
          this.symbolMark3 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_3
          );
          this.symbolMark4 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_4
          );
          this.symbolMark5 = this.symbolMark4 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_MARK_5
          );

          this.symbolPoint1 = Number(items.SYMBOL_POINT_1);
          this.symbolPoint2 = Number(items.SYMBOL_POINT_2);
          this.symbolPoint3 = Number(items.SYMBOL_POINT_3);
          this.symbolPoint4 = Number(items.SYMBOL_POINT_4);
          this.symbolPoint5 = Number(items.SYMBOL_POINT_5);

          this.symbolExample1 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_1
          );
          this.symbolExample2 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_2
          );
          this.symbolExample3 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_3
          );
          this.symbolExample4 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_4
          );
          this.symbolExample5 = convertStr(
            config.EMPTY_STRING,
            '',
            items.SYMBOL_EXAMPLE_5
          );

          this.symbolExpiration1 = items.SYMBOL_EXPIRATION_1;
          this.symbolExpiration2 = items.SYMBOL_EXPIRATION_2;
          this.symbolExpiration3 = items.SYMBOL_EXPIRATION_3;
          this.symbolExpiration4 = items.SYMBOL_EXPIRATION_4;
          this.symbolExpiration5 = items.SYMBOL_EXPIRATION_5;

          // 凡例作成
          this.actExample = '';
          if (this.symbolExpiration1 == config.USE_IN) {
            this.actExample =
              this.actExample +
              this.symbolMark1 +
              ' (' +
              this.symbolExample1 +
              ') = ' +
              this.symbolPoint1 +
              '点 ';
          }
          if (this.symbolExpiration2 == config.USE_IN) {
            if (this.actExample) {
              this.actExample = this.actExample + '、';
            }
            this.actExample =
              this.actExample +
              this.symbolMark2 +
              ' (' +
              this.symbolExample2 +
              ') = ' +
              this.symbolPoint2 +
              '点 ';
          }
          if (this.symbolExpiration3 == config.USE_IN) {
            if (this.actExample) {
              this.actExample = this.actExample + '、';
            }
            this.actExample =
              this.actExample +
              this.symbolMark3 +
              ' (' +
              this.symbolExample3 +
              ') = ' +
              this.symbolPoint3 +
              '点 ';
          }
          if (this.symbolExpiration4 == config.USE_IN) {
            if (this.actExample) {
              this.actExample = this.actExample + '、';
            }
            this.actExample =
              this.actExample +
              this.symbolMark4 +
              ' (' +
              this.symbolExample4 +
              ') = ' +
              this.symbolPoint4 +
              '点 ';
          }
          if (this.symbolExpiration5 == config.USE_IN) {
            if (this.actExample) {
              this.actExample = this.actExample + '、';
            }
            this.actExample =
              this.actExample +
              this.symbolMark5 +
              ' (' +
              this.symbolExample5 +
              ') = ' +
              this.symbolPoint5 +
              '点 ';
          }

          if (this.userIdDbUse == config.TEMPLATE_USER_ID) {
            // 目標等級情報取得（帳票空枠）
            this.getGoalGradeItems();
            this.isTemplate = true; // テンプレート
          } else {
            // 評価情報取得
            this.getEvaluationItems();
            this.isTemplate = false; // 帳票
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
    makeEvalMonthDto(periodStartDate, periodEndDate, goalInterval) {
      let interval = goalInterval;
      // 評価年月1
      interval = interval - 1;
      this.eval_month_1 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月2
      interval = interval + goalInterval;
      this.eval_month_2 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月3
      interval = interval + goalInterval;
      this.eval_month_3 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月4
      interval = interval + goalInterval;
      this.eval_month_4 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月5
      interval = interval + goalInterval;
      this.eval_month_5 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月6
      interval = interval + goalInterval;
      this.eval_month_6 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月7
      interval = interval + goalInterval;
      this.eval_month_7 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月8
      interval = interval + goalInterval;
      this.eval_month_8 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月9
      interval = interval + goalInterval;
      this.eval_month_9 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月10
      interval = interval + goalInterval;
      this.eval_month_10 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月11
      interval = interval + goalInterval;
      this.eval_month_11 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
      //評価年月12
      interval = interval + goalInterval;
      this.eval_month_12 = makeEvalMonth(
        periodStartDate,
        periodEndDate,
        interval
      );
    },
  },
};
</script>
<style>
.total_content {
  border: 1px double;
  padding: 0px 0px 0px 0px;
}
.act_emt_content {
  border: 2px double #ff7f50;
  padding: 15px 10px 0px 10px;
}
.chg_emt_content {
  border: 2px double #ff69b4;
  padding: 15px 10px 0px 10px;
}
.task_content {
  border: 1px solid;
  padding: 5px 5px 5px 5px;
}
.comment_content {
  border: 1px double;
  padding: 10px 10px 10px 10px;
}
.new_line {
  white-space: pre-line;
}
.act_content {
  white-space: pre-wrap;
  padding: 0;
  margin-bottom: 0;
}
table.table_style {
  border-bottom: solid 1px #000000;
}
table.table_style td {
  border-top: solid 1px #000000;
  border-left: solid 1px #000000;
}
table.table_style th {
  border-top: solid 1px #000000;
  border-left: solid 1px #000000;
}
table.table_style tr {
  border-right: solid 1px #000000;
}
.num_padding {
  padding-right: 2px;
}
.rank_padding {
  padding-right: 2px;
  padding-left: 2px;
}
.rank_td_select {
  border-bottom: solid 1px #000000;
  background: #ffff00;
}
.pagebreak {
  break-after: page;
}
</style>
