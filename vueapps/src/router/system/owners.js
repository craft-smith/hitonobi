export default [
  // 組織管理画面 /system/owners
  {
    name: 'OwnerTop',
    path: 'ownerTop',
    component: () => import('@/views/system/OwnerTop.vue'),
  },

  // 一括登録画面 /system/bulkEntry
  {
    name: 'BulkEntry',
    path: 'bulkEntry',
    component: () => import('@/views/system/BulkEntry.vue'),
  },

  // ログイン情報設定画面 /system/loginInfo
  {
    name: 'LoginInfo',
    path: 'loginInfo',
    component: () => import('@/views/system/LoginInfo.vue'),
  },
];
