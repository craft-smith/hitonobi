export default [
  // 評価トップ画面
  {
    name: 'Evaluation',
    path: 'evaluation',
    component: () => import('@/views/user/evaluation/Top.vue'),
  },

  // 自己評価画面
  {
    name: 'SelfEvaluation',
    path: 'selfEvaluation',
    component: () => import('@/views/user/evaluation/SelfEvaluation.vue'),
  },

  // 自己評価詳細画面
  {
    name: 'SelfEvaluationDetail',
    path: 'selfEvaluationDetail/:goalId/:userId/:completeNo/:entryKind',
    props: (route) => ({
      goalId: String(route.params.goalId),
      userId: String(route.params.userId),
      completeNo: String(route.params.completeNo),
      entryKind: String(route.params.entryKind),
    }),
    component: () => import('@/views/user/evaluation/SelfEvaluationDetail.vue'),
  },
  // 評価閲覧画面
  {
    name: 'EvaluationView',
    path: 'evaluationView/:goalId/:userId/:periodId/:evalKind',
    props: (route) => ({
      goalId: String(route.params.goalId),
      userId: String(route.params.userId),
      periodId: String(route.params.periodId),
      evalKind: String(route.params.evalKind),
    }),
    component: () => import('@/views/user/evaluation/EvaluationView.vue'),
  },

  // 一次評価画面
  {
    name: 'FirstEvaluation',
    path: 'firstEvaluation',
    component: () => import('@/views/user/evaluation/FirstEvaluation.vue'),
  },

  // 一次評価詳細画面
  {
    name: 'FirstEvaluationDetail',
    path: 'firstEvaluationDetail/:goalId/:userId/:completeNo/:entryKind',
    props: (route) => ({
      goalId: String(route.params.goalId),
      userId: String(route.params.userId),
      completeNo: String(route.params.completeNo),
      entryKind: String(route.params.entryKind),
    }),
    component: () =>
      import('@/views/user/evaluation/FirstEvaluationDetail.vue'),
  },

  // 二次評価画面
  {
    name: 'SecondEvaluation',
    path: 'secondEvaluation',
    component: () => import('@/views/user/evaluation/SecondEvaluation.vue'),
  },

  // 二次評価詳細画面
  {
    name: 'SecondEvaluationDetail',
    path: 'secondEvaluationDetail/:goalId/:userId/:entryKind',
    props: (route) => ({
      goalId: String(route.params.goalId),
      userId: String(route.params.userId),
      entryKind: String(route.params.entryKind),
    }),
    component: () =>
      import('@/views/user/evaluation/SecondEvaluationDetail.vue'),
  },
];
