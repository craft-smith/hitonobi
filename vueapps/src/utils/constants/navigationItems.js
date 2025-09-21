export const SYSTEM = [
  { name: '組織管理', routingName: 'OwnerTop' },
  { name: '一括登録', routingName: 'BulkEntry' },
  { name: 'ログイン情報設定', routingName: 'LoginInfo' },
];

export const MANAGES_PURASU = [
  { name: '基本設定', routingName: 'BasicSetting' },
  { name: 'スタッフ管理', routingName: 'StaffSetting' },
];

export const MANAGES_JINJI_TOP = [
  { name: '基本設定', routingName: 'BasicSetting' },
  { name: 'スタッフ管理', routingName: 'StaffSetting' },
  { name: '年度設定', routingName: 'PeriodSetting' },
  { name: 'スタッフ評価設定', routingName: 'StaffEvaluationSetting' },
  { name: '等級評価設定', routingName: 'GradeEvaluationSetting' },
  { name: '昇格・昇給データ出力', routingName: 'Salary' },
];

export const MANAGES_JINJI_M = [
  { name: '年度設定', routingName: 'PeriodSetting' },
  { name: 'スタッフ評価設定', routingName: 'StaffEvaluationSetting' },
  { name: '等級評価設定', routingName: 'GradeEvaluationSetting' },
];

export const MANAGES_JINJI_S = [
  { name: 'スタッフ評価設定', routingName: 'StaffEvaluationSetting' },
  { name: '等級評価設定', routingName: 'GradeEvaluationSetting' },
];

export const MANAGES_JINJI_J = [
  { name: 'スタッフ評価設定', routingName: 'StaffEvaluationSetting' },
  { name: '等級評価設定', routingName: 'GradeEvaluationSetting' },
];

export const EVALUATION_TOP = [
  { name: '評価状況', routingName: 'Evaluation' },
  { name: '一次評価入力', routingName: 'FirstEvaluation' },
  { name: '二次評価入力', routingName: 'SecondEvaluation' },
];

export const EVALUATION_M = [
  { name: '評価状況', routingName: 'Evaluation' },
  { name: '自己評価入力', routingName: 'SelfEvaluation' },
  { name: '一次評価入力', routingName: 'FirstEvaluation' },
  { name: '二次評価入力', routingName: 'SecondEvaluation' },
];

export const EVALUATION_S = [
  { name: '評価状況', routingName: 'Evaluation' },
  { name: '自己評価入力', routingName: 'SelfEvaluation' },
  { name: '一次評価入力', routingName: 'FirstEvaluation' },
];

export const EVALUATION_J = [
  { name: '評価状況', routingName: 'Evaluation' },
  { name: '自己評価入力', routingName: 'SelfEvaluation' },
  { name: '一次評価入力', routingName: 'FirstEvaluation' },
];

export const EVALUATION_OTHER = [
  { name: '評価状況', routingName: 'Evaluation' },
  { name: '自己評価入力', routingName: 'SelfEvaluation' },
];

export const ENCOURAGEMENTS = [
  { name: 'トップ', routingName: 'EncouragementsTop' },
  { name: 'プラスの氣を送る', routingName: 'EncouragementsSend' },
  { name: '受信BOX', routingName: 'EncouragementsRecieveList' },
  { name: '送信BOX', routingName: 'EncouragementsSendList' },
  { name: '返信BOX', routingName: 'EncouragementsReplyList' },
];

export const OTHERS = [
  { name: 'ユーザー設定', routingName: 'UserSettings' },
  { name: 'ログアウト', routingName: 'Logout' },
];

export const OTHERS_OWNER = [{ name: 'ログアウト', routingName: 'Logout' }];

export const SUM = [
  { name: '集計表示一覧', routingName: 'SumList' },
  { name: '集計表示一覧（個人別）', routingName: 'SumPerson' },
];

export const SIDE_MENU_OWNER = [
  {
    name: 'システム',
    icon: 'mdi-bank ',
    innerLists: SYSTEM,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS_OWNER,
  },
];

export const SIDE_MENU_PURASU_TOP = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_PURASU,
  },
  {
    name: 'プラスの氣',
    icon: 'mdi-forum',
    innerLists: ENCOURAGEMENTS,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_PURASU_OTHER = [
  {
    name: 'プラスの氣',
    icon: 'mdi-forum',
    innerLists: ENCOURAGEMENTS,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_JINJI_TOP = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_JINJI_TOP,
  },
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_TOP,
  },
  {
    name: '集計表示',
    icon: 'mdi-file-account ',
    innerLists: SUM,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_JINJI_M = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_JINJI_M,
  },
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_M,
  },
  {
    name: '集計表示',
    icon: 'mdi-file-account ',
    innerLists: SUM,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_JINJI_S = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_JINJI_S,
  },
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_S,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_JINJI_J = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_JINJI_J,
  },
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_S,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_JINJI_OTHER = [
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_OTHER,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_ALL_TOP = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_JINJI_TOP,
  },
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_TOP,
  },
  {
    name: 'プラスの氣',
    icon: 'mdi-forum',
    innerLists: ENCOURAGEMENTS,
  },
  {
    name: '集計表示',
    icon: 'mdi-file-account ',
    innerLists: SUM,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_ALL_M = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_JINJI_M,
  },
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_M,
  },
  {
    name: 'プラスの氣',
    icon: 'mdi-forum',
    innerLists: ENCOURAGEMENTS,
  },
  {
    name: '集計表示',
    icon: 'mdi-file-account ',
    innerLists: SUM,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_ALL_S = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_JINJI_S,
  },
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_S,
  },
  {
    name: 'プラスの氣',
    icon: 'mdi-forum',
    innerLists: ENCOURAGEMENTS,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_ALL_J = [
  {
    name: '管理',
    icon: 'mdi-account-tie ',
    innerLists: MANAGES_JINJI_J,
  },
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_J,
  },
  {
    name: 'プラスの氣',
    icon: 'mdi-forum',
    innerLists: ENCOURAGEMENTS,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];

export const SIDE_MENU_ALL_OTHER = [
  {
    name: '評価',
    icon: 'mdi-star-settings ',
    innerLists: EVALUATION_OTHER,
  },
  {
    name: 'プラスの氣',
    icon: 'mdi-forum',
    innerLists: ENCOURAGEMENTS,
  },
  {
    name: 'その他',
    icon: 'mdi-application-cog-outline ',
    innerLists: OTHERS,
  },
];
