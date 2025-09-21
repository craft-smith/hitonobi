export default [
  // 基本設定画面
  {
    name: 'BasicSetting',
    path: 'manages',
    component: () => import('@/views/manages/Top.vue'),
  },

  // スタッフ管理画面
  {
    name: 'StaffSetting',
    path: 'manages/staff',
    component: () => import('@/views/manages/StaffSetting.vue'),
  },

  // スタッフ等級管理画面
  {
    name: 'StaffGradeSetting',
    path: 'manages/staffGrade/:staffId',
    props: (route) => ({
      staffId: String(route.params.staffId),
    }),
    component: () => import('@/views/manages/StaffGradeSetting.vue'),
  },

  // 年度設定画面
  {
    name: 'PeriodSetting',
    path: 'manages/period',
    component: () => import('@/views/manages/PeriodSetting.vue'),
  },

  // スタッフ評価設定画面
  {
    name: 'StaffEvaluationSetting',
    path: 'manages/staffEvaluation',
    component: () => import('@/views/manages/StaffEvaluationSetting.vue'),
  },

  // 等級評価設定画面
  {
    name: 'GradeEvaluationSetting',
    path: 'manages/gradeEvaluation',
    component: () => import('@/views/manages/GradeEvaluationSetting.vue'),
  },

  // 年度設定項目画面
  {
    name: 'PeriodPartSetting',
    path: 'manages/period/:periodId',
    props: (route) => ({ periodId: String(route.params.periodId) }),
    component: () => import('@/views/manages/PeriodPartSetting.vue'),
  },

  // スタッフ評価項目設定画面
  {
    name: 'StaffEvaluationPartSetting',
    path: 'manages/staffEvaluation/:goalId/:userId',
    props: (route) => ({
      goalId: String(route.params.goalId),
      userId: String(route.params.userId),
      periodStatus: String(route.params.periodStatus),
    }),
    component: () => import('@/views/manages/StaffEvaluationPartSetting.vue'),
  },

  // 等級評価項目設定画面
  {
    name: 'GradeEvaluationPartSetting',
    path: 'manages/gradeEvaluation/:goalId/:gradeId/:periodId',
    props: (route) => ({
      goalId: String(route.params.goalId),
      gradeId: String(route.params.gradeId),
      periodId: String(route.params.periodId),
    }),
    component: () => import('@/views/manages/GradeEvaluationPartSetting.vue'),
  },

  // 昇給・昇格データ出力画面
  {
    name: 'Salary',
    path: 'manages/salary',
    component: () => import('@/views/manages/Salary.vue'),
  },
];
