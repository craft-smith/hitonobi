export default [
  // プラスの氣トップ画面
  {
    name: 'EncouragementsTop',
    path: 'encouragements',
    component: () => import('@/views/user/encouragements/Top.vue'),
  },

  // プラスの氣ランキング画面
  {
    name: 'EncouragementsRanking',
    path: 'encouragements/ranking',
    component: () => import('@/views/user/encouragements/Ranking.vue'),
  },

  // プラスの氣を送る画面
  {
    name: 'EncouragementsSend',
    path: 'encouragements/send',
    component: () => import('@/views/user/encouragements/Send.vue'),
  },

  // プラスの氣受信者一覧
  {
    name: 'EncouragementsRecieveList',
    path: 'encouragements/recieveList',
    component: () => import('@/views/user/encouragements/RecieveList.vue'),
  },

  // プラスの氣送信者一覧
  {
    name: 'EncouragementsSendList',
    path: 'encouragements/sendList',
    component: () => import('@/views/user/encouragements/SendList.vue'),
  },

  // プラスの氣返信者一覧
  {
    name: 'EncouragementsReplyList',
    path: 'encouragements/replyList',
    component: () => import('@/views/user/encouragements/ReplyList.vue'),
  },
];
