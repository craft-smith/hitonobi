export default [
  // 集計表示一覧
  {
    name: 'SumList',
    path: 'sumList',
    component: () => import('@/views/user/sum/SumList.vue'),
  },

  // 集計詳細画面
  {
    name: 'SumDetail',
    path: 'sumDetail/:periodId',
    props: (route) => ({
      periodId: String(route.params.periodId),
      periodName: String(route.params.periodName),
    }),
    component: () => import('@/views/user/sum/SumDetail.vue'),
  },

  // 集計表示一覧（個人別）
  {
    name: 'SumPerson',
    path: 'sumPerson',
    component: () => import('@/views/user/sum/SumPerson.vue'),
  },
];
