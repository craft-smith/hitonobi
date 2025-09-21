<template>
  <v-container>
    <Breadcrumbs :crumbs="crumbs" />
    <PageHeader>
      <template v-slot:header>評価閲覧</template>
      <template v-slot:annotation
        >【{{ periodName }}】【<strong>{{ userName }}</strong
        >】 さんの評価情報を表示します</template
      >
    </PageHeader>
    <v-row>
      <v-col xl="6" lg="6" md="6" sm="12" xs="12" class="pt-0 pb-0 pl-8 pr-5">
        <small>所属部署 : </small
        ><span style="margin-right: 20px">{{ departmentName }}</span
        ><small>職級 : </small>{{ userRankName }}
      </v-col>
      <v-col
        xl="6"
        lg="6"
        md="6"
        sm="12"
        xs="12"
        class="pt-0 pb-0 pl-8 pr-5 text-right"
      >
        <span style="margin-right: 20px"
          ><small>最終更新日 : {{ lastUpdateDate }}</small></span
        ><small>最終面談日 : {{ lastInterviewDate }}</small>
      </v-col>
    </v-row>
    <v-divider></v-divider>
    <v-row v-if="evalStatus == '7'">
      <v-col cols="12" class="pt-5 pb-0 pl-5 pr-0 mb-n2">
        <p>評価点数の合計は以下となります。</p>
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
          ><small>点(100点満点)</small>
        </h2>
      </v-col>
    </v-row>
    <v-row v-if="evalStatus == '7' && humanPowerRate == 0">
      <v-col cols="12" class="pt-0 pb-3 pl-5 pr-0">
        <h2>
          <strong style="color: red">{{ evaluationScore }}</strong
          ><small> 点(100点満点)</small>
        </h2>
      </v-col>
    </v-row>
    <v-row v-if="evalStatus == '7'">
      <v-col cols="12" class="pt-0 pb-0 pl-5 pr-0 mb-n2">
        <p>Hitonobiの評価は以下となります。</p>
      </v-col>
      <v-col cols="12" class="pt-0 pb-3 pl-5 pr-0">
        <h2 align="left">
          <strong style="color: red; text-align: left">{{
            rankSettingNameUser
          }}</strong>
        </h2>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-2 pb-0 pl-3 pr-0">
        <h3>・{{ totalGoal1Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-5">
            <small
              ><p v-html="totalGoal1Content" class="total_content new_line"></p
            ></small>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0">
        <h3>・{{ totalGoal2Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-5">
            <small
              ><p v-html="totalGoal2Content" class="total_content new_line"></p
            ></small>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0">
        <h3>・{{ totalGoal3Title }}</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-5">
            <small
              ><p v-html="totalGoal3Content" class="total_content new_line"></p
            ></small>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <div v-if="isShowAct">
      <v-row>
        <v-col class="pt-0 pb-0 pl-3 pr-5">
          <h3>・{{ humanPowerTitle }}</h3>
        </v-col>
      </v-row>
      <v-row class="text-right pt-0 pb-0 pl-0 pr-8 mt-n6 mb-n3">
        <v-col class="pa-0">
          <p>
            <small>{{ evalRoundGuide }}</small>
          </p>
        </v-col>
      </v-row>

      <v-row>
        <v-col class="pt-0 pb-2 pl-5 pr-2">
          <v-data-table
            dense
            :headers="headersActSummary"
            :items="itemsActSummary"
            :items-per-page="-1"
            hide-default-footer
            group-by="ACT_EMT_NAME"
            group-desc:true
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
      <details>
        <summary
          style="
            margin-left: 10px;
            margin-right: 20px;
            margin-bottom: 5px;
            cursor: hand;
            cursor: pointer;
            color: #0080ff;
            text-align: right;
          "
        >
          <small>評価の詳細を見る</small>
        </summary>
        <!-- 行動要素1-->
        <div v-if="isShowActEmt1Name">
          <v-row>
            <v-col class="pt-2 pb-0 pl-5 pr-0 mb-n2">
              <strong
                ><p>{{ actEmt1Name }}</p></strong
              >
            </v-col>
          </v-row>
          <div v-if="isShowActEmt1Content1">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt1Content1"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt1_1"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt1Goal1SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt1Weight1 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt1Goal1CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
          <div v-if="isShowActEmt1Content2">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt1Content2"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt1_2"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt1Goal2SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt1Weight2 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt1Goal2CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
        </div>
        <!-- 行動要素2-->
        <div v-if="isShowActEmt2Name">
          <v-row>
            <v-col class="pt-2 pb-0 pl-5 pr-0 mb-n2">
              <strong
                ><p>{{ actEmt2Name }}</p></strong
              >
            </v-col>
          </v-row>
          <div v-if="isShowActEmt2Content1">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt2Content1"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt2_1"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt2Goal1SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt2Weight1 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt2Goal1CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
          <div v-if="isShowActEmt2Content2">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt2Content2"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt2_2"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt2Goal2SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt2Weight2 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt2Goal2CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
        </div>
        <!-- 行動要素3-->
        <div v-if="isShowActEmt3Name">
          <v-row>
            <v-col class="pt-2 pb-0 pl-5 pr-0 mb-n2">
              <strong
                ><p>{{ actEmt3Name }}</p></strong
              >
            </v-col>
          </v-row>
          <div v-if="isShowActEmt3Content1">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt3Content1"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt3_1"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt3Goal1SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt3Weight1 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt3Goal1CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
          <div v-if="isShowActEmt3Content2">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt3Content2"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt3_2"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt3Goal2SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt3Weight2 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt3Goal2CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
        </div>
        <!-- 行動要素4-->
        <div v-if="isShowActEmt4Name">
          <v-row>
            <v-col class="pt-2 pb-0 pl-5 pr-0 mb-n2">
              <strong
                ><p>{{ actEmt4Name }}</p></strong
              >
            </v-col>
          </v-row>
          <div v-if="isShowActEmt4Content1">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt4Content1"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt4_1"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt4Goal1SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt4Weight1 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt4Goal1CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
          <div v-if="isShowActEmt4Content2">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt4Content2"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt4_2"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt4Goal2SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt4Weight2 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt4Goal2CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
        </div>
        <!-- 行動要素5-->
        <div v-if="isShowActEmt5Name">
          <v-row>
            <v-col class="pt-2 pb-0 pl-5 pr-0 mb-n2">
              <strong
                ><p>{{ actEmt5Name }}</p></strong
              >
            </v-col>
          </v-row>
          <div v-if="isShowActEmt5Content1">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt5Content1"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt5_1"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt5Goal1SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt5Weight1 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt5Goal1CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
          <div v-if="isShowActEmt5Content2">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt5Content2"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt5_2"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt5Goal2SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt5Weight2 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt5Goal2CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
        </div>
        <!-- 行動要素6-->
        <div v-if="isShowActEmt6Name">
          <v-row>
            <v-col class="pt-2 pb-0 pl-5 pr-0 mb-n2">
              <strong
                ><p>{{ actEmt6Name }}</p></strong
              >
            </v-col>
          </v-row>
          <div v-if="isShowActEmt6Content1">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt6Content1"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt6_1"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt6Goal1SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt6Weight1 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt6Goal1CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
          <div v-if="isShowActEmt6Content2">
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-2">
                <small
                  ><p
                    v-html="actEmt6Content2"
                    class="act_emt_content"
                  ></p></small
              ></v-col>
            </v-row>
            <v-row>
              <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
                <p style="padding: 0px 0px 0px 0px">
                  <small>{{ actExample }}</small>
                </p>
              </v-col>
            </v-row>
            <v-row>
              <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
                <v-data-table
                  dense
                  disable-sort
                  :headers="headersActEmt"
                  :items="itemsActEmt6_2"
                  hide-default-footer
                  :loading="loading"
                  loading-text="読み込み中..."
                  no-data-text="行動目標は見つかりませんでした。"
                >
                </v-data-table>
              </v-col>
            </v-row>
            <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
              <v-col>
                <p>
                  <small> 二次評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt6Goal2SecondScore }}<small>点</small></span
                  ><small>ウェイト : </small
                  ><span style="margin-right: 20px">{{ actEmt6Weight2 }}</span
                  ><small>評価 : </small
                  ><span style="margin-right: 20px"
                    >{{ actEmt6Goal2CalcScore }}<small>点</small></span
                  >
                </p>
              </v-col>
            </v-row>
          </div>
        </div>
      </details>
      <v-divider></v-divider>
      <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
        <v-col>
          <p>
            <span style="margin-right: 20px"
              ><small>合計( </small>{{ humanPowerRate
              }}<small> 点満点) :</small></span
            ><span style="margin-right: 20px">
              <strong style="color: red">{{ humanPowerScore }}</strong>
              <small>点</small></span
            >
          </p></v-col
        >
      </v-row>
    </div>
    <!-- チャレンジ目標 -->
    <v-row>
      <v-col class="pt-0 pb-0 pl-3 pr-0">
        <h3>・{{ challengeGoalTitle }}</h3>
      </v-col>
    </v-row>
    <v-row class="text-right pt-0 pb-0 pl-0 pr-8 mt-n6 mb-n3">
      <v-col class="pa-0">
        <p>
          <small>{{ evalRoundGuide }}</small>
        </p>
      </v-col>
    </v-row>
    <v-row>
      <v-col class="pt-0 pb-2 pl-5 pr-2">
        <v-data-table
          dense
          :headers="headersChgSummary"
          :items="itemsChgSummary"
          hide-default-footer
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
    <details>
      <summary
        style="
          margin-left: 10px;
          margin-right: 20px;
          margin-bottom: 5px;
          cursor: hand;
          cursor: pointer;
          color: #0080ff;
          text-align: right;
        "
      >
        <small>評価の詳細を見る</small>
      </summary>
      <!-- 目標1 -->
      <div v-if="isShowChgContent1">
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-2">
            <small><p v-html="chgContent1" class="chg_emt_content"></p></small
          ></v-col>
        </v-row>
        <v-row>
          <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
            <small
              ><p v-html="chgExample" style="padding: 0px 0px 0px 0px"></p
            ></small>
          </v-col>
        </v-row>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
            <v-data-table
              dense
              disable-sort
              :headers="headersChgEmt"
              :items="itemsChgEmt1"
              hide-default-footer
              :loading="loading"
              loading-text="読み込み中..."
              no-data-text="チャレンジ目標は見つかりませんでした。"
            >
            </v-data-table>
          </v-col>
        </v-row>
        <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
          <v-col>
            <p>
              <small> 二次評価 : </small
              ><span style="margin-right: 20px"
                >{{ chgGoalSecondScore1 }}<small>点</small></span
              ><small>ウェイト : </small
              ><span style="margin-right: 20px">{{ chgWeight1 }}</span>
              <small>目標数 : </small
              ><span style="margin-right: 20px">{{ chgGoalGoalVal1 }}</span
              ><small>評価 : </small
              ><span style="margin-right: 20px"
                >{{ chgGoalCalcScore1 }}<small>点</small></span
              >
            </p>
          </v-col>
        </v-row>
      </div>
      <!-- 目標2 -->
      <div v-if="isShowChgContent2">
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-2">
            <small><p v-html="chgContent2" class="chg_emt_content"></p></small
          ></v-col>
        </v-row>
        <v-row>
          <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
            <small
              ><p v-html="chgExample" style="padding: 0px 0px 0px 0px"></p
            ></small>
          </v-col>
        </v-row>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
            <v-data-table
              dense
              disable-sort
              :headers="headersChgEmt"
              :items="itemsChgEmt2"
              hide-default-footer
              :loading="loading"
              loading-text="読み込み中..."
              no-data-text="チャレンジ目標は見つかりませんでした。"
            >
            </v-data-table>
          </v-col>
        </v-row>
        <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
          <v-col>
            <p>
              <small> 二次評価 : </small
              ><span style="margin-right: 20px"
                >{{ chgGoalSecondScore2 }}<small>点</small></span
              ><small>ウェイト : </small
              ><span style="margin-right: 20px">{{ chgWeight2 }}</span>
              <small>目標数 : </small
              ><span style="margin-right: 20px">{{ chgGoalGoalVal2 }}</span
              ><small>評価 : </small
              ><span style="margin-right: 20px"
                >{{ chgGoalCalcScore2 }}<small>点</small></span
              >
            </p>
          </v-col>
        </v-row>
      </div>
      <!-- 目標3 -->
      <div v-if="isShowChgContent3">
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-2">
            <small><p v-html="chgContent3" class="chg_emt_content"></p></small
          ></v-col>
        </v-row>
        <v-row>
          <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
            <small
              ><p v-html="chgExample" style="padding: 0px 0px 0px 0px"></p
            ></small>
          </v-col>
        </v-row>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
            <v-data-table
              dense
              disable-sort
              :headers="headersChgEmt"
              :items="itemsChgEmt3"
              hide-default-footer
              :loading="loading"
              loading-text="読み込み中..."
              no-data-text="チャレンジ目標は見つかりませんでした。"
            >
            </v-data-table>
          </v-col>
        </v-row>
        <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
          <v-col>
            <p>
              <small> 二次評価 : </small
              ><span style="margin-right: 20px"
                >{{ chgGoalSecondScore3 }}<small>点</small></span
              ><small>ウェイト : </small
              ><span style="margin-right: 20px">{{ chgWeight3 }}</span>
              <small>目標数 : </small
              ><span style="margin-right: 20px">{{ chgGoalGoalVal3 }}</span
              ><small>評価 : </small
              ><span style="margin-right: 20px"
                >{{ chgGoalCalcScore3 }}<small>点</small></span
              >
            </p>
          </v-col>
        </v-row>
      </div>
      <!-- 目標4 -->
      <div v-if="isShowChgContent4">
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-2">
            <small><p v-html="chgContent4" class="chg_emt_content"></p></small
          ></v-col>
        </v-row>
        <v-row>
          <v-col cols="9" class="pt-0 pb-0 pl-7 pr-0">
            <small
              ><p v-html="chgExample" style="padding: 0px 0px 0px 0px"></p
            ></small>
          </v-col>
        </v-row>
        <v-row>
          <v-col class="pt-0 pb-0 pl-5 pr-3 mt-n3 mb-n2">
            <v-data-table
              dense
              disable-sort
              :headers="headersChgEmt"
              :items="itemsChgEmt4"
              hide-default-footer
              :loading="loading"
              loading-text="読み込み中..."
              no-data-text="チャレンジ目標は見つかりませんでした。"
            >
            </v-data-table>
          </v-col>
        </v-row>
        <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
          <v-col>
            <p>
              <small> 二次評価 : </small
              ><span style="margin-right: 20px"
                >{{ chgGoalSecondScore4 }}<small>点</small></span
              ><small>ウェイト : </small
              ><span style="margin-right: 20px">{{ chgWeight4 }}</span>
              <small>目標数 : </small
              ><span style="margin-right: 20px">{{ chgGoalGoalVal4 }}</span
              ><small>評価 : </small
              ><span style="margin-right: 20px"
                >{{ chgGoalCalcScore4 }}<small>点</small></span
              >
            </p>
          </v-col>
        </v-row>
      </div>
    </details>
    <v-divider></v-divider>
    <v-row class="text-right pt-0 pb-0 pl-0 pr-0">
      <v-col>
        <p>
          <span style="margin-right: 20px"
            ><small>合計( </small>{{ challengeGoalRate
            }}<small> 点満点) :</small></span
          ><span style="margin-right: 20px">
            <strong style="color: red">{{ challengePowerScore }}</strong
            ><small>点</small></span
          >
        </p></v-col
      >
    </v-row>
    <v-divider v-if="isShowAct"></v-divider>
    <v-row v-if="isShowAct" class="text-right pt-0 pb-0 pl-0 pr-0">
      <v-col>
        <p>
          <span style="margin-right: 20px"
            ><small>合計( </small>100<small> 点満点) :</small></span
          ><span style="margin-right: 20px">
            <strong style="color: red">{{ evaluationScore }}</strong>
            <small>点</small></span
          >
        </p></v-col
      >
    </v-row>
    <!-- 振り返りと次月への取り組み課題 -->
    <v-row>
      <v-col class="pt-0 pb-3 pl-3 pr-0">
        <h3>・{{ commentTitle }}</h3>
      </v-col>
    </v-row>
    <!-- 1回目 -->
    <div v-if="evalMonth1 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth1 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content1 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content1 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content1 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content1 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content1 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content1 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 2回目 -->
    <div v-if="evalMonth2 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth2 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content2 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content2 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content2 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content2 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content2 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content2 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 3回目 -->
    <div v-if="evalMonth3 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth3 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content3 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content3 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content3 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content3 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content3 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content3 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 4回目 -->
    <div v-if="evalMonth4 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth4 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content4 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content4 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content4 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content4 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content4 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content4 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 5回目 -->
    <div v-if="evalMonth5 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth5 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content5 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content5 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content5 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content5 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content5 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content5 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 6回目 -->
    <div v-if="evalMonth6 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth6 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content6 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content6 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content6 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content6 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content6 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content6 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 7回目 -->
    <div v-if="evalMonth7 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth7 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content7 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content7 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content7 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content7 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content7 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content7 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 8回目 -->
    <div v-if="evalMonth8 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth8 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content8 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content8 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content8 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content8 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content8 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content8 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 9回目 -->
    <div v-if="evalMonth9 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth9 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content9 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content9 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content9 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content9 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content9 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content9 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 10回目 -->
    <div v-if="evalMonth10 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth10 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content10 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content10 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content10 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content10 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content10 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content10 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 11回目 -->
    <div v-if="evalMonth11 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth11 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content11 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content11 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf2Content11 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst2Content11 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content11 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content11 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 12回目 -->
    <div v-if="evalMonth12 != 999999">
      <v-row>
        <v-col class="pt-2 pb-0 pl-8 pr-0 mb-n2">
          <strong
            ><p>{{ evalMonth12 }}</p></strong
          >
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-2 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle1 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-0 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle1 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content12 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content12 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle2 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle2 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf1Content12 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst1Content12 }}</small>
          </v-card>
        </v-col>
      </v-row>
      <v-row>
        <v-col class="pt-0 pb-0 pl-7 pr-0 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【自己】{{ taskSelfTitle3 }}</small>
          </p>
        </v-col>
        <v-col class="pt-0 pb-0 pl-1 pr-3 mb-n5">
          <p style="padding: 0px 0px 0px 0px">
            <small>【管理者】{{ taskManageTitle3 }}</small>
          </p>
        </v-col>
      </v-row>
      <v-row class="pt-0 pb-0 pl-7 pr-3">
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskSelf3Content12 }}</small>
          </v-card>
        </v-col>
        <v-col class="pa-1 ma-1 task_content">
          <v-card color="#f9f2e8" outlined tile>
            <small class="new_line">{{ taskFirst3Content12 }}</small>
          </v-card>
        </v-col>
      </v-row>
    </div>
    <!-- 期末評価コメント -->
    <v-row>
      <v-col class="pt-5 pb-0 pl-3 pr-0">
        <h3>・期末評価コメント ＜考課者コメント アドバイス、次期への課題＞</h3>
        <v-row>
          <v-col class="pt-0 pb-0 pl-8 pr-7">
            <small class="new_line"
              ><p v-html="evalComment" class="comment_content"></p
            ></small>
          </v-col>
        </v-row>
      </v-col>
    </v-row>
    <Loader :loading="loading" />
    <DialogMessage ref="dialog" />
  </v-container>
</template>

<script>
import {
  getSessionStorageItem,
  makeReplaceTitleStr,
  convertStr,
  convertInitScoreVal,
  makeActHeader,
  makeActEmt,
  makeChgHeader,
  makeChgEmt,
  makeMonthFormatStr,
  makeDateFormatStr,
  calcActEvlScoreMathFloor,
  totalActEvlScoreMathFloor,
  calcChgEvlScoreMathFloor,
  totalChgEvlScoreMathFloor,
  makeActTotalScore,
} from '../../../common.js';
import axios from 'axios';
import config from '../../../const.js';
import message from '../../../message.js';
export default {
  data() {
    return {
      crumbs: [
        {
          name: '自己評価',
          route: 'SelfEvaluation',
        },
        {
          name: '評価閲覧',
          route: 'EvaluationView',
        },
      ],

      loading: false,
      goalIdDbUse: '',
      userIdDbUse: '',
      periodIdDbUse: '',
      userName: 'データなし',
      periodName: 'データなし',
      evalRoundGuide: '※評価点数は小数点第2桁より切捨',

      departmentName: '',
      userRankName: '',
      lastInterviewDate: '',
      lastUpdateDate: '',

      evalStatus: '',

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

      // ランク設定表示制御
      isRankSetting: false,
      // ランク設定名称
      rankSettingNameUser: '',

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

      isShowChgContent1: false,
      isShowChgContent2: false,
      isShowChgContent3: false,
      isShowChgContent4: false,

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
    evalKind: {
      type: [String, String],
      required: true,
    },
  },

  created() {
    const userInfo = getSessionStorageItem();
    this.userInfo = userInfo;

    this.goalIdDbUse = Buffer.from(this.goalId, 'base64').toString();
    this.userIdDbUse = Buffer.from(this.userId, 'base64').toString();
    this.periodIdDbUse = Buffer.from(this.periodId, 'base64').toString();

    if (this.evalKind == config.EVAL_KIND_SELF) {
      // 自己評価
      this.crumbs = [
        {
          name: '自己評価',
          route: 'SelfEvaluation',
        },
        {
          name: '評価閲覧',
          route: 'EvaluationView',
        },
      ];
    } else if (this.evalKind == config.EVAL_KIND_FIRST) {
      // 一次評価
      this.crumbs = [
        {
          name: '一次評価',
          route: 'FirstEvaluation',
        },
        {
          name: '評価閲覧',
          route: 'EvaluationView',
        },
      ];
    } else {
      // 二次評価
      this.crumbs = [
        {
          name: '二次評価',
          route: 'SecondEvaluation',
        },
        {
          name: '評価閲覧',
          route: 'EvaluationView',
        },
      ];
    }

    // 評価情報取得
    this.get_symbol();
  },

  methods: {
    open(goalId, userId, periodId, evalKind) {
      const userInfo = getSessionStorageItem();
      this.userInfo = userInfo;

      this.goalIdDbUse = goalId;
      this.userIdDbUse = userId;
      this.periodIdDbUse = periodId;
      this.evalKind = evalKind;

      if (this.evalKind == config.EVAL_KIND_SELF) {
        // 自己評価
        this.crumbs = [
          {
            name: '自己評価',
            route: 'SelfEvaluation',
          },
          {
            name: '評価閲覧',
            route: 'EvaluationView',
          },
        ];
      } else if (this.evalKind == config.EVAL_KIND_FIRST) {
        // 一次評価
        this.crumbs = [
          {
            name: '一次評価',
            route: 'FirstEvaluation',
          },
          {
            name: '評価閲覧',
            route: 'EvaluationView',
          },
        ];
      } else {
        // 二次評価
        this.crumbs = [
          {
            name: '二次評価',
            route: 'SecondEvaluation',
          },
          {
            name: '評価閲覧',
            route: 'EvaluationView',
          },
        ];
      }

      // 評価情報取得
      this.get_symbol();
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
          var evalNum = Number(response.data[0].EVAL_NUM);
          // 所属部署
          this.departmentName = response.data[0].DEPARTMENT_NAME;
          // 職級
          var userRank = response.data[0].USER_RANK;
          if (userRank == config.USER_RANK_TOP) {
            this.userRankName = this.userInfo.USER_RANK_NAME_1;
          } else if (userRank == config.USER_RANK_M) {
            this.userRankName = this.userInfo.USER_RANK_NAME_2;
          } else if (userRank == config.USER_RANK_S) {
            this.userRankName = this.userInfo.USER_RANK_NAME_3;
          } else if (userRank == config.USER_RANK_J) {
            this.userRankName = this.userInfo.USER_RANK_NAME_4;
          } else {
            this.userRankName = this.userInfo.USER_RANK_NAME_5;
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

          // ##### 処理年月
          this.evalMonth1 = response.data[0].EVAL_MONTH_1;
          if (response.data[0].EVAL_MONTH_1 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth1 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_1,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth2 = response.data[0].EVAL_MONTH_2;
          if (response.data[0].EVAL_MONTH_2 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth2 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_2,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth3 = response.data[0].EVAL_MONTH_3;
          if (response.data[0].EVAL_MONTH_3 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth3 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_3,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth4 = response.data[0].EVAL_MONTH_4;
          if (response.data[0].EVAL_MONTH_4 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth4 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_4,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth5 = response.data[0].EVAL_MONTH_5;
          if (response.data[0].EVAL_MONTH_5 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth5 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_5,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth6 = response.data[0].EVAL_MONTH_6;
          if (response.data[0].EVAL_MONTH_6 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth6 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_6,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth7 = response.data[0].EVAL_MONTH_7;
          if (response.data[0].EVAL_MONTH_7 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth7 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_7,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth8 = response.data[0].EVAL_MONTH_8;
          if (response.data[0].EVAL_MONTH_8 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth8 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_8,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth9 = response.data[0].EVAL_MONTH_9;
          if (response.data[0].EVAL_MONTH_9 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth9 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_9,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth10 = response.data[0].EVAL_MONTH_10;
          if (response.data[0].EVAL_MONTH_10 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth10 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_10,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth11 = response.data[0].EVAL_MONTH_11;
          if (response.data[0].EVAL_MONTH_11 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth11 = makeMonthFormatStr(
              response.data[0].EVAL_MONTH_11,
              config.YEAR_WAREKI,
              config.MONTH_WAREKI
            );
          }

          this.evalMonth12 = response.data[0].EVAL_MONTH_12;
          if (response.data[0].EVAL_MONTH_12 != config.EVAL_MONTH_INIT_VAL) {
            this.evalMonth12 = makeMonthFormatStr(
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
          if (this.chgContent1 != config.GOAL_EMPTY_STRING) {
            this.isShowChgContent1 = true;
          } else {
            this.isShowChgContent1 = false;
          }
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

          //##### チャレンジ目標2
          this.chgContent2 = response.data[0].CHG_GOAL_2_CONTENT;
          if (this.chgContent2 != config.GOAL_EMPTY_STRING) {
            this.isShowChgContent2 = true;
          } else {
            this.isShowChgContent2 = false;
          }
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

          //##### チャレンジ目標3
          this.chgContent3 = response.data[0].CHG_GOAL_3_CONTENT;
          if (this.chgContent3 != config.GOAL_EMPTY_STRING) {
            this.isShowChgContent3 = true;
          } else {
            this.isShowChgContent3 = false;
          }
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

          //##### チャレンジ目標4
          this.chgContent4 = response.data[0].CHG_GOAL_4_CONTENT;
          if (this.chgContent4 != config.GOAL_EMPTY_STRING) {
            this.isShowChgContent4 = true;
          } else {
            this.isShowChgContent4 = false;
          }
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
            var titleNo = 0;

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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
                  evalNum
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
              titleNo = titleNo + 1;
              this.actEmt1Name =
                titleNo + '. ' + response.data[0].ACT_EMT_1_NAME;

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
              titleNo = titleNo + 1;
              this.actEmt2Name =
                titleNo + '. ' + response.data[0].ACT_EMT_2_NAME;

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
              titleNo = titleNo + 1;
              this.actEmt3Name =
                titleNo + '. ' + response.data[0].ACT_EMT_3_NAME;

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
              titleNo = titleNo + 1;
              this.actEmt4Name =
                titleNo + '. ' + response.data[0].ACT_EMT_4_NAME;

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
              titleNo = titleNo + 1;
              this.actEmt5Name =
                titleNo + '. ' + response.data[0].ACT_EMT_5_NAME;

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
              titleNo = titleNo + 1;
              this.actEmt6Name =
                titleNo + '. ' + response.data[0].ACT_EMT_6_NAME;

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

          // ランク設定処理コール
          this.getRankSetting();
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

          // 評価情報取得
          this.getEvaluationItems();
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
</style>
