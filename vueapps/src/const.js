// Object.freezeを使用しないと外部で値を書き換えることが出来る
// Object.freezeはネストしたオブジェクトまで見ないので、Objectの中でObjectを宣言する場合、宣言するObjectにもObject.freezeをつける
export default {
  //---開発環境
  /*
  CONNECT_URL:
    'https://uvz4xmll6i.execute-api.ap-northeast-1.amazonaws.com/api',
  CONNECT_OWNER_URL:
    'https://spd5zqc8m4.execute-api.ap-northeast-1.amazonaws.com/api',
  CONNECT_EVALUATIONS_URL:
    'https://i8kaz3pm7l.execute-api.ap-northeast-1.amazonaws.com/api',
  S3_END_POINT:
    'http://www.meritrating.craftsmith.com.s3-website-ap-northeast-1.amazonaws.com',
  */
  //---本番環境
  CONNECT_URL:
    'https://cdu6ff0f64.execute-api.ap-northeast-1.amazonaws.com/api',
  CONNECT_OWNER_URL:
    'https://4ws0xtbmd2.execute-api.ap-northeast-1.amazonaws.com/api',
  CONNECT_EVALUATIONS_URL:
    'https://xe343pwk8f.execute-api.ap-northeast-1.amazonaws.com/api',
  S3_END_POINT: 'https://www.mrating-workid.com',

  CONNECT_TIMEOUT: 1000,
  LOGIN_KEY: 'craft-smith',
  AVATER_DIRECTORY: '/avater/',
  PRINT_DIRECTORY: '/print/',
  NO_IMAGE_FILE_NAME: 'NO_IMAGE.jpg',
  PDF_NAME_HALF_YEAR: 'Hitonobi_half_year_print.pdf',
  PDF_NAME_ONE_YEAR: 'Hitonobi_one_year_print.pdf',
  SYSTEM_NAME: 'Hitonobi',

  // セッションストレージ キー名
  SESSION_PROXY_LOGIN_NAME: 'hitonobiProxyLogin',
  // 代理ログイン中
  PROXY_LOGIN_TRUE: 1,
  // 代理ログイン以外
  PROXY_LOGIN_FALSE: 0,

  // プラスの氣初期表示
  PURASUNOKI_INIT_COMMENT: 'Positive energy を送ってください!!',
  // プラスの氣メッセージ単語
  PURASUNOKI_MESSAGE_WORD: 'プラスの氣',
  // 返信メッセージ単語
  REPLY_MESSAGE_WORD: '返信メッセージ',
  // 退社日初期値
  END_WORKING_AT_INIT: '99999999',
  // プラスの氣受信区分
  PURASUNOKI_SEARCH_RECV: 1,
  // プラスの氣送信区分
  PURASUNOKI_SEARCH_SEND: 0,
  // プラスの氣返信区分
  PURASUNOKI_SEARCH_REPLY: 2,
  // 空文字の定義
  EMPTY_STRING: 'EMPTY',
  // 受信・送信一覧のプラスの氣最大取得件数
  PURASUNOKI_MAX_NUM: 500,
  // 自分自身のプラスの氣最大取得件数
  PURASUNOKI_MYSELF_MAX_NUM: 200,
  // 返信フラグON
  REPLY_FLG_ON: '1',
  // 返信フラグOFF
  REPLY_FLG_OFF: '0',
  // ユーザーランク(owner)
  USER_RANK_OWNER: 'owner',
  // ユーザーランク(TOP)
  USER_RANK_TOP: 'TOP',
  // ユーザーランク(M)
  USER_RANK_M: 'M',
  // ユーザーランク(S)
  USER_RANK_S: 'S',
  // ユーザーランク(J)
  USER_RANK_J: 'J',
  // ユーザーランク(E)
  USER_RANK_E: 'E',
  // ユーザーランク(sysop)
  USER_RANK_SYSOP: 'sysop',
  // 組織情報 運用終了日初期値
  END_OPERATING_DATE: '99999999',
  // 組織情報 運用終了日運用中
  END_OPERATING_DATE_PLAY: '運用中',
  // 組織情報 データ使用区分 両方
  EXPIRATION_BOTH: '0',
  // 組織情報 データ使用区分 プラスの氣
  EXPIRATION_PURASUNOKI: '1',
  // 組織情報 データ使用区分 人事考課
  EXPIRATION_JINJI: '2',
  // 使用中名称
  USE_IN_NAME: '使用中',
  // 使用停止名称
  USE_STOP_NAME: '使用停止',
  // 使用開始
  USE_START: '0',
  // 使用中
  USE_IN: '1',
  // 使用停止
  USE_STOP: '9',
  // 実行中
  EXEC_RUN: '1',
  // 実行停止
  EXEC_STOP: '9',
  // 実行完了
  EXEC_COMPLETE: 'complete',
  // 有効
  VALID_FLAG_ON: '1',
  // 無効
  VALID_FLAG_OFF: '0',
  // 日付初期値
  INIT_DATE_VAL: '99999999',
  // 日付初期値(数値)
  INIT_DATE_NUM_VAL: 99999999,
  // 年文字列
  YEAR_WAREKI: '年',
  // 月文字列
  MONTH_WAREKI: '月',
  // 編集許可
  EDIT_OK: '0',
  // 編集不可
  EDIT_NO: '1',

  // 当年ラベル
  CURRENT_YEAR_NAME: '当年',
  // 翌年ラベル
  NEXT_YEAR_NAME: '翌年',
  // 当年値
  CURRENT_YEAR_VAL: '2000',
  // 翌年値
  NEXT_YEAR_VAL: '2001',

  // ユーザ一括登録CSVファイル名
  USER_CSV_FILE_NM_BULK_ENTRY: '一括登録用_ユーザ情報_',
  // 等級一括登録CSVファイル名
  GRADE_CSV_FILE_NM_BULK_ENTRY: '一括登録用_等級情報_',
  // 部署一括登録CSVファイル名
  DEPARTMENT_CSV_FILE_NM_BULK_ENTRY: '一括登録用_部署情報_',
  // 役職一括登録CSVファイル名
  POSITION_CSV_FILE_NM_BULK_ENTRY: '一括登録用_役職情報_',
  // CSVファイル拡張子
  CSV_EXTENSION: '.csv',

  // プラスの氣TOP画面
  PURASUNOKI_TOP_PAGE: 'Top',
  // プラスの氣ランキング画面
  PURASUNOKI_RANKING_PAGE: 'Ranking',

  // ダイアログメッセージ固定文言
  MESSAGE_EDIT: '編集',

  // 目標番号固定文言
  GOAL_NO_STR: '',

  //----- 組織情報登録初期値
  // ユーザランク名称1
  USER_RANK_NAME_1: 'Top',
  // ユーザランク名称2
  USER_RANK_NAME_2: 'Manager',
  // ユーザランク名称3
  USER_RANK_NAME_3: 'Senior',
  // ユーザランク名称4
  USER_RANK_NAME_4: 'Junior',
  // ユーザランク名称5
  USER_RANK_NAME_5: 'Entry',
  // 評価記号マーク1
  SYMBOL_MARK_1: '◎',
  // 評価記号マーク2
  SYMBOL_MARK_2: '〇',
  // 評価記号マーク3
  SYMBOL_MARK_3: '△',
  // 評価記号マーク4
  SYMBOL_MARK_4: '－',
  // 評価記号マーク5
  SYMBOL_MARK_5: '－',
  // 評価記号ポイント1
  SYMBOL_POINT_1: 3,
  // 評価記号ポイント2
  SYMBOL_POINT_2: 2,
  // 評価記号ポイント3
  SYMBOL_POINT_3: 1,
  // 評価記号ポイント4
  SYMBOL_POINT_4: 0,
  // 評価記号ポイント5
  SYMBOL_POINT_5: 0,
  // 評価記号凡例1
  SYMBOL_EXAMPLE_1: 'モデル行動が常にできている',
  // 評価記号凡例2
  SYMBOL_EXAMPLE_2: '標準行動が常にできている',
  // 評価記号凡例3
  SYMBOL_EXAMPLE_3: '◎〇以外',
  // 評価記号凡例4
  SYMBOL_EXAMPLE_4: '未使用',
  // 評価記号凡例5
  SYMBOL_EXAMPLE_5: '未使用',
  // 総合目標タイトル1
  TOTAL_GOAL_TITLE_1: '[YYYY]年[MM]月への必達目標（仕事）',
  // 総合目標タイトル2
  TOTAL_GOAL_TITLE_2: 'この[M]ヶ月でチャレンジすること（仕事）',
  // 総合目標タイトル3
  TOTAL_GOAL_TITLE_3: '自分への決意表明',
  // 人間力タイトル
  HUMAN_POWER_TITLE: '人間力',
  // チャレンジ目標タイトル
  CHALLENGE_GOAL_TITLE: 'チャレンジ目標',
  // 総合目標タイトル
  TOTAL_TARGET_TITLE: '総合目標',
  // 振り返りタイトル
  COMMENT_TITLE: '振り返り等',
  // 最終評価タイトル
  LAST_CONFIRM_TITLE: '最終確認',
  // 課題自己_タイトル1
  TASK_SELF_TITLE_1: '今月やったこと、取り組んだこと',
  // 課題自己_タイトル2
  TASK_SELF_TITLE_2: 'わかったこと、気付き、成長',
  // 課題自己_タイトル3
  TASK_SELF_TITLE_3: '次月、取り組むこと（具体的に）',
  // 課題管理_タイトル1
  TASK_MANAGE_TITLE_1: 'よく出来たところ、素晴らしい成果',
  // 課題管理_タイトル2
  TASK_MANAGE_TITLE_2: '課題、アドバイス',
  // 課題管理_タイトル3
  TASK_MANAGE_TITLE_3: '来月、サポートすること',

  // 評価実施頻度ラベル(1ヵ月置き)
  GOAL_INTERVAL_LABEL_1: '1か月',
  // 評価実施頻度ラベル(2か月置き)
  GOAL_INTERVAL_LABEL_2: '2か月',
  // 評価実施頻度ラベル(3か月置き)
  GOAL_INTERVAL_LABEL_3: '3か月',
  // 評価実施頻度ラベル(4か月置き)
  GOAL_INTERVAL_LABEL_4: '4か月',
  // 評価実施頻度ラベル(5か月置き)
  GOAL_INTERVAL_LABEL_5: '5か月',
  // 評価実施頻度ラベル(6か月置き)
  GOAL_INTERVAL_LABEL_6: '6か月',
  // 評価実施頻度ラベル(7か月置き)
  GOAL_INTERVAL_LABEL_7: '7か月',
  // 評価実施頻度ラベル(8か月置き)
  GOAL_INTERVAL_LABEL_8: '8か月',
  // 評価実施頻度ラベル(9か月置き)
  GOAL_INTERVAL_LABEL_9: '9か月',
  // 評価実施頻度ラベル(10か月置き)
  GOAL_INTERVAL_LABEL_10: '10か月',
  // 評価実施頻度ラベル(11か月置き)
  GOAL_INTERVAL_LABEL_11: '11か月',
  // 評価実施頻度ラベル(12か月置き)
  GOAL_INTERVAL_LABEL_12: '12か月',

  // 評価実施頻度値(1ヵ月置き)
  GOAL_INTERVAL_VALUE_1: '1',
  // 評価実施頻度値(2ヵ月置き)
  GOAL_INTERVAL_VALUE_2: '2',
  // 評価実施頻度値(3か月置き)
  GOAL_INTERVAL_VALUE_3: '3',
  // 評価実施頻度値(4か月置き)
  GOAL_INTERVAL_VALUE_4: '4',
  // 評価実施頻度値(5か月置き)
  GOAL_INTERVAL_VALUE_5: '5',
  // 評価実施頻度値(6か月置き)
  GOAL_INTERVAL_VALUE_6: '6',
  // 評価実施頻度値(7か月置き)
  GOAL_INTERVAL_VALUE_7: '7',
  // 評価実施頻度値(8か月置き)
  GOAL_INTERVAL_VALUE_8: '8',
  // 評価実施頻度値(9か月置き)
  GOAL_INTERVAL_VALUE_9: '9',
  // 評価実施頻度値(10か月置き)
  GOAL_INTERVAL_VALUE_10: '10',
  // 評価実施頻度値(11か月置き)
  GOAL_INTERVAL_VALUE_11: '11',
  // 評価実施頻度値(12か月置き)
  GOAL_INTERVAL_VALUE_12: '12',

  // 目標データ作成状態(目標設定中)
  GORL_DATA_MAKING: '1',
  // 目標データ作成状態(目標確定済)
  GOAL_DATA_COMPLETE: '2',
  // 行動内容入力最大文字数
  ACT_EMT_CONTENT_MAX_LENGTH: 300,
  // 行動要素名追加文字列
  ACT_EMT_NAME_ADD_STR: '. ',
  // 目標情報空文字の定義
  GOAL_EMPTY_STRING: '入力なし',
  // 総合目標タイトル最大文字数
  TOTAL_GOAL_TITLE_MAX_LENGTH: 50,
  // 課題タイトル最大文字数
  TASK_TITLE_MAX_LENGTH: 20,
  // 総合目標入力最大文字数
  TOTAL_GOAL_ENTRY_MAX_LENGTH: 500,
  // 課題入力最大文字数
  TASK_ENTRY_MAX_LENGTH: 100,
  // 期末評価コメント入力最大文字数
  EVAL_COMMENT_ENTRY_MAX_LENGTH: 500,
  // 評価初期値の定義
  GOAL_INIT_VAL: -999999,
  // 評価年月初期値の定義
  EVAL_MONTH_INIT_VAL: '999999',
  // ランク設定名最大文字数
  RANK_SETTING_NAME_MAX_LENGTH: 30,

  // 評価前
  EVAL_STATUS_BEFORE: '0',
  // 自己評価待ち
  EVAL_STATUS_SELF_WAIT: '1',
  // 自己評価中
  EVAL_STATUS_SELF_DURING: '2',
  // 一次評価待ち
  EVAL_STATUS_FIRST_WAIT: '3',
  // 一次評価中
  EVAL_STATUS_FIRST_DURING: '4',
  // 二次評価待ち
  EVAL_STATUS_SECOND_WAIT: '5',
  // 二次評価中
  EVAL_STATUS_SECOND_DURING: '6',
  // 完了
  EVAL_STATUS_COMPLETE: '7',

  // 自己評価待ち
  EVAL_STATUS_SELF_WAIT_STR: '自己評価待ち',
  // 自己評価中
  EVAL_STATUS_SELF_DURING_STR: '自己評価中',
  // 一次評価待ち
  EVAL_STATUS_FIRST_WAIT_STR: '一次評価待ち',
  // 一次評価中
  EVAL_STATUS_FIRST_DURING_STR: '一次評価中',
  // 二次評価待ち
  EVAL_STATUS_SECOND_WAIT_STR: '二次評価待ち',
  // 二次評価中
  EVAL_STATUS_SECOND_DURING_STR: '二次評価中',
  // 完了
  EVAL_STATUS_COMPLETE_STR: '完了',

  // 目標作成前
  PERIOD_STATUS_BEFORE_GOAL: '0',
  // 目標作成
  PERIOD_STATUS_MAKE_GOAL: '1',
  // 評価中
  PERIOD_STATUS_EVAL_DURING: '2',
  // 評価確定
  PERIOD_STATUS_EVAL_COMPLETE: '3',

  // 目標作成前
  PERIOD_STATUS_BEFORE_GOAL_STR: '目標作成前',
  // 目標作成
  PERIOD_STATUS_MAKE_GOAL_STR: '目標作成中',
  // 評価中
  PERIOD_STATUS_EVAL_DURING_STR: '評価中',
  // 評価確定
  PERIOD_STATUS_EVAL_COMPLETE_STR: '評価確定',

  // 評価種別：自己評価
  EVAL_KIND_SELF: 0,
  // 評価種別：一次評価
  EVAL_KIND_FIRST: 1,
  // 評価種別：二次評価
  EVAL_KIND_SECOND: 2,

  // 評価種別：自己評価文字列
  EVAL_KIND_SELF_STR: 'self',
  // 評価種別：一次評価文字列
  EVAL_KIND_FIRST_STR: 'first',
  // 評価種別：二次評価文字列
  EVAL_KIND_SECOND_STR: 'second',

  // 登録種別：登録
  ENTRY_KIND_ENTRY: '0',
  // 登録種別：修正
  ENTRY_KIND_UPDATE: '1',

  // 総合目標置換文字(年)
  TITLE_REPLACE_YEAR_STR: '年',
  // 総合目標置換文字(月)
  TITLE_REPLACE_MONTH_STR: '月',

  // ToDo評価区分
  TODO_EVAL_KBN_SELF: 'SELF',
  TODO_EVAL_KBN_FIRST: 'FIRST',
  TODO_EVAL_KBN_SECOND: 'SECOND',

  // ToDo依頼文言
  TODO_REQUEST_COMMENT_SELF:
    '【PERIOD_NAME】YYYY年MM月の自己評価を実施してください。',
  TODO_REQUEST_COMMENT_FIRST:
    '【PERIOD_NAME】YYYY年MM月 X様の一次評価をお願いします。',
  TODO_REQUEST_COMMENT_SECOND: '【PERIOD_NAME】X様の二次評価をお願いします。',

  // 昇格・昇給(最大取得年度：4期分)
  SALARY_MAX_PERIOD_DATA: 4,
  // 昇格・昇給(最小取得年度：2期分)
  SALARY_MIN_PERIOD_DATA: 2,

  // 帳票空枠のユーザーID
  TEMPLATE_USER_ID: 'TEMPLATE',
  // 帳票空枠のスペース
  TEMPLATE_SPACE: '　',
};
