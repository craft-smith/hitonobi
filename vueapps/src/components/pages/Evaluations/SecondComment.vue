<template>
  <div>
    <PageHeader>
      <template v-slot:header>{{ commentTitle }}</template>
    </PageHeader>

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

    <v-row class="text-center px-3">
      <v-col cols="6" md="4" lg="2">
        <Button @click="next()" color="primary">次へ</Button>
      </v-col>
    </v-row>
    <Loader :loading="loading" />
  </div>
</template>

<script>
import { getSessionStorageItem, makeMonthFormatStr } from '../../../common.js';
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
      hasAction: false,

      commentTitle: '',

      evalNoCurrentSelf: 0,
      evalNoCurrentFirst: 0,

      // 振り返りと課題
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
      this.$emit('change');
      this.$emit('next');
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
          this.commentTitle = response.data[0].COMMENT_TITLE;

          // 振り返り等タイトル設定
          this.taskSelfTitle1 = response.data[0].TASK_SELF_TITLE_1;
          this.taskSelfTitle2 = response.data[0].TASK_SELF_TITLE_2;
          this.taskSelfTitle3 = response.data[0].TASK_SELF_TITLE_3;

          this.taskManageTitle1 = response.data[0].TASK_MANAGE_TITLE_1;
          this.taskManageTitle2 = response.data[0].TASK_MANAGE_TITLE_2;
          this.taskManageTitle3 = response.data[0].TASK_MANAGE_TITLE_3;

          // 評価月設定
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

          // 振り返り等内容設定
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
          this.taskSelf1Content11 = response.data[0].TASK_SELF_1_CONTENT_11;
          this.taskSelf1Content12 = response.data[0].TASK_SELF_1_CONTENT_12;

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
.task_content {
  border: 1px solid;
  padding: 5px 5px 5px 5px;
}
.new_line {
  white-space: pre-line;
}
</style>
