export {
  encrypt256,
  encryptMd5,
  setSessionStorageItem,
  delSessionStorageItem,
  setLoginCookie,
  deleteLoginCookie,
  setTemporaryCookie,
  deleteTemporaryCookie,
  makeLoginId,
  makeDateTimeStr,
  makeDateStr,
  checkDateStr,
  makeSystemDateStr,
  imageToBase64,
  substr,
  makeDateFormatStr,
  makeMonthFormatStr,
  makeYearMonthFormatStr,
  makeMonthOnlyFormatStr,
  makeYyMmStr,
  calcDiffYear,
  chackDateFormatStr,
  convertStrToDate,
  isNumber,
  isEmoji,
  splitCSV_REGEXP,
  splitLineCsv,
  splitDataCsv,
  htmlspecialchars,
  getStrByteLength,
  getRndStr,
  convertStr,
  convertEvaluationStatus,
  makeReplaceTitleStr,
  calcDatePeriodStr,
  makeEvalNum,
  makeEvalMonth,
  convertInitScoreVal,
  convertShowMonth,
  makeActHeader,
  makeActEmt,
  makeActEmtTemplate,
  makeChgHeader,
  makeChgEmt,
  makeActTotalScore,
  calcActEvlScoreMathFloor,
  totalActEvlScoreMathFloor,
  calcChgEvlScoreMathFloor,
  totalChgEvlScoreMathFloor,
  calcAvarageScoreMathFloor,
  calcAvarageScoreMathFloorUsePrint,
};

// 定数定義
const SESSION_USER_KEY = 'meritrating_user_key';
const EVAL_MONTH_INIT_VAL = '999999';
const SCORE_INIT_VAL = -999999;
const COOKIE_VARID_PERIOD = 90; // Cookieの有効期間は90日

/******************************************************************************
 * 関数名 | encrypt256(plainText)
 * 概要   | 暗号化文字列作成関数
 * 引数   | plainText : 暗号化対象平文
 * 戻り値 | 暗号化文字列
 * 詳細   | sha256のハッシュ化暗号化文字列を作成する
 ******************************************************************************/
function encrypt256(plainText) {
  let crypto = require('crypto');
  let cipheredText = crypto
    .createHash('sha256')
    .update(plainText)
    .digest('hex');

  return cipheredText;
}

/******************************************************************************
 * 関数名 | encryptMd5(plainText)
 * 概要   | 暗号化文字列作成関数
 * 引数   | plainText : 暗号化対象平文
 * 戻り値 | 暗号化文字列
 * 詳細   | md5のハッシュ化暗号化文字列を作成する
 ******************************************************************************/
function encryptMd5(plainText) {
  let crypto = require('crypto');
  let cipheredText = crypto.createHash('md5').update(plainText).digest('hex');

  return cipheredText;
}

/******************************************************************************
 * 関数名 | setSessionStorageItem(userId, password, sessionId)
 * 概要   | ユーザ情報をsessionStrageに保存
 * 引数   | ユーザ情報
 * 戻り値 | true : 正常終了、false : 異常終了
 * 詳細   | ログインしているユーザ情報をsessionStrageに保存する
 ******************************************************************************/
function setSessionStorageItem(
  userId,
  sessionId,
  password,
  orientationKey,
  orientationName,
  initialPassword,
  commentMinString,
  userRankName1,
  userRankName2,
  userRankName3,
  userRankName4,
  userRankName5,
  endOperatingDate,
  expiration,
  userName,
  userNameFurigana,
  userRank,
  positionName,
  userAvater,
  startWorkingAt,
  departmentKey,
  departmentName
) {
  try {
    // sessionStogate削除
    sessionStorage.removeItem(SESSION_USER_KEY);

    // sessionStorageに登録
    sessionStorage.setItem(
      SESSION_USER_KEY,
      JSON.stringify({
        USER_ID: userId,
        SESSION_ID: sessionId,
        PASSWORD: password,
        ORGANIZATION_KEY: orientationKey,
        ORGANIZATION_NAME: orientationName,
        INITIAL_PASSWORD: initialPassword,
        COMMENT_MIN_STRING: commentMinString,
        USER_RANK_NAME_1: userRankName1,
        USER_RANK_NAME_2: userRankName2,
        USER_RANK_NAME_3: userRankName3,
        USER_RANK_NAME_4: userRankName4,
        USER_RANK_NAME_5: userRankName5,
        END_OPERATING_DATE: endOperatingDate,
        ORGANIZATION_EXPIRATION: expiration,
        USER_NAME: userName,
        USER_NAME_FURIGANA: userNameFurigana,
        USER_RANK: userRank,
        POSITION_NAME: positionName,
        USER_AVATER: userAvater,
        START_WORKING_AT: startWorkingAt,
        DEPARTMENT_KEY: departmentKey,
        DEPARTMENT_NAME: departmentName,
      })
    );
    return true;
  } catch (e) {
    console.log(e);
    return false;
  }
}

/******************************************************************************
 * 関数名 | delSessionStorageItem()
 * 概要   | ユーザ情報をsessionStrageを削除
 * 引数   | なし
 * 戻り値 | なし
 * 詳細   | sessionStrageに保存しているユーザ情報を削除する
 ******************************************************************************/
function delSessionStorageItem() {
  try {
    // sessionStogate削除
    sessionStorage.removeItem(SESSION_USER_KEY);
  } catch (e) {
    console.log(e);
  }
}

/******************************************************************************
 * 関数名 | getSessionStorageItem()
 * 概要   | sessionStrageに保存されているユーザ情報を取得
 * 引数   | なし
 * 戻り値 | ユーザ情報（取得できない場合は空文字）
 * 詳細   | ログインしているユーザ情報をsessionStrageから取得して返却する
 ******************************************************************************/
export function getSessionStorageItem() {
  try {
    const retStrageItem = sessionStorage.getItem(SESSION_USER_KEY);
    if (!retStrageItem.trim()) return null;
    return JSON.parse(retStrageItem);
  } catch (e) {
    console.log(e);
    return null;
  }
}

/******************************************************************************
 * 関数名 | setLoginCookie()
 * 概要   | ログイン情報のcookieを登録
 * 引数   | organizationKey：組織名、loginId：ログイン名、password：パスワード
 * 戻り値 | なし
 * 詳細   | ログイン情報をcookieに保存する
 ******************************************************************************/
function setLoginCookie(organizationKey, loginId, password) {
  try {
    // 現在の日時を取得
    var expire = new Date();
    // 取得した日時に有効期間(日)をプラス
    expire.setTime(
      expire.getTime() + COOKIE_VARID_PERIOD * 24 * 60 * 60 * 1000
    );
    // クッキーを登録
    document.cookie =
      'organizationKey=' +
      organizationKey +
      '; expires=' +
      expire.toGMTString();
    document.cookie =
      'loginId=' + loginId + '; expires=' + expire.toGMTString();
    document.cookie =
      'password=' + password + '; expires=' + expire.toGMTString();
  } catch (e) {
    console.log(e);
  }
}

/******************************************************************************
 * 関数名 | deleteLoginCookie()
 * 概要   | ログイン情報のcookieを削除
 * 引数   | なし
 * 戻り値 | なし
 * 詳細   | cookieに保存しているログイン情報を削除する
 ******************************************************************************/
function deleteLoginCookie() {
  try {
    // Cookie削除
    document.cookie = 'organizationKey=; max-age=0';
    document.cookie = 'loginId=; max-age=0';
    document.cookie = 'password=; max-age=0';
  } catch (e) {
    console.log(e);
  }
}

/******************************************************************************
 * 関数名 | setTemporaryCookie()
 * 概要   | cookieを一時的に登録
 * 引数   | validPeriod：有効期限、cookieName：クッキー名、cookieValue：登録値
 * 戻り値 | なし
 * 詳細   | 設定された情報をcookieに登録
 ******************************************************************************/
function setTemporaryCookie(validPeriod, cookieName, cookieValue) {
  try {
    // 現在の日時を取得
    var expire = new Date();
    // 取得した日時に有効期間(日)をプラス
    expire.setTime(expire.getTime() + validPeriod * 24 * 60 * 60 * 1000);
    // クッキーを登録
    document.cookie =
      cookieName + '=' + cookieValue + '; expires=' + expire.toGMTString();
  } catch (e) {
    console.log(e);
  }
}

/******************************************************************************
 * 関数名 | deleteTemporaryCookie()
 * 概要   | 設定されたcookieを削除
 * 引数   | cookieName：クッキー名
 * 戻り値 | なし
 * 詳細   | cookieに保存している設定情報を削除する
 ******************************************************************************/
function deleteTemporaryCookie(cookieName) {
  try {
    // Cookie削除
    document.cookie = cookieName + '=; expires=0';
  } catch (e) {
    console.log(e);
  }
}

/******************************************************************************
 * 関数名 | makeLoginId(entryLoginId, key)
 * 概要   | DBに登録されたログインIDを表示用に整形
 * 引数   | entryLoginId：DBに登録されているログインID、key：組織キー
 * 戻り値 | 整形したログインID
 * 詳細   | DBに登録された組織キーつきのログインIDから組織キーを削除して返却
 ******************************************************************************/
function makeLoginId(entryLoginId, key) {
  let keyLength = key.length;
  let loginId = entryLoginId.slice(keyLength);
  return loginId;
}

/******************************************************************************
 * 関数名 | makeDateTimeStr()
 * 概要   | 日付形式の日時をdatetime文字列に変換
 * 引数   | convertKbn:開始／終了の区分（"S":開始、"E":終了）、dateStr:日付文字列（YYYY-MM-DD）
 * 戻り値 | datetime文字列（YYYYMMDDHHMMSS）
 * 詳細   | 日付形式の日時をdatetime文字列に変換して返却する
 ******************************************************************************/
function makeDateTimeStr(convertKbn, dateStr) {
  let dateStrSplit = dateStr.split('-');
  let dateTimeStr = dateStrSplit.join('');
  let startTimeStr = '000000';
  let endTimeStr = '235959';

  if (convertKbn == 'S') {
    dateTimeStr = dateTimeStr + startTimeStr;
  } else {
    dateTimeStr = dateTimeStr + endTimeStr;
  }

  return dateTimeStr;
}

/******************************************************************************
 * 関数名 | makeDateStr()
 * 概要   | 日付形式の日時をdate文字列に変換
 * 引数   | year:年文字列（YYYY）、month:月文字列（MM）、date:日文字列（DD）、connectStr:日付文字列（/, - など）
 * 戻り値 | date文字列（YYYY/MM/DD など）
 * 詳細   | 日付形式の文字列に変換して返却する
 ******************************************************************************/
function makeDateStr(year, month, date, connectStr) {
  let dateStr = year + connectStr + month + connectStr + date;
  return dateStr;
}

/******************************************************************************
 * 関数名 | checkDateStr()
 * 概要   | 作成した日付文字列が歴日として正しいかを判定
 * 引数   | strDate:日付文字列(YYYY/MM/DD）
 * 戻り値 | true:歴日、false：歴日でない
 * 詳細   | 日付のチェック結果を返却。但し、YYYYMMDDの文字列は比較対象外
 ******************************************************************************/
function checkDateStr(strDate) {
  if (!strDate.match(/^\d{4}\/\d{2}\/\d{2}$/)) {
    return false;
  }
  var y = strDate.split('/')[0];
  var m = strDate.split('/')[1] - 1;
  var d = strDate.split('/')[2];
  var date = new Date(y, m, d);
  if (date.getFullYear() != y || date.getMonth() != m || date.getDate() != d) {
    return false;
  }
  return true;
}

/******************************************************************************
 * 関数名 | makeSystemDateStr()
 * 概要   | 日付形式の日時をdatetime文字列に変換
 * 引数   | なし
 * 戻り値 | datetime文字列（YYYYMMDDHHMMSS）
 * 詳細   | 日付形式の日時をdatetime文字列に変換して返却する
 ******************************************************************************/
function makeSystemDateStr() {
  let date = new Date();
  let y = date.getFullYear();
  let m = date.getMonth() + 1;
  let d = date.getDate();
  let h = date.getHours();
  let mt = date.getMinutes();
  let s = date.getSeconds();

  let yyyy = y.toString();
  let mm = ('00' + m).slice(-2);
  let dd = ('00' + d).slice(-2);
  let hh = ('00' + h).slice(-2);
  let mtmt = ('00' + mt).slice(-2);
  let ss = ('00' + s).slice(-2);

  return yyyy + mm + dd + hh + mtmt + ss;
}

/******************************************************************************
 * 関数名 | imageToBase64()
 * 概要   | <img>要素 → Base64形式の文字列に変換
 * 引数   | img : HTMLImageElement、mime_type : string "image/png", "image/jpeg" など
 * 戻り値 | Base64形式の文字列
 * 詳細   | <img>要素 → Base64形式の文字列に変換して返却する
 ******************************************************************************/
function imageToBase64(img, mime_type) {
  // New Canvas
  var canvas = document.createElement('canvas');
  canvas.width = img.width;
  canvas.height = img.height;
  // Draw Image
  var ctx = canvas.getContext('2d');
  ctx.drawImage(img, 0, 0);
  // To Base64
  return canvas.toDataURL(mime_type);
}

/******************************************************************************
 * 関数名 | substr()
 * 概要   | 文字列を指定バイト数で切り取って「...続きを読む」
 * 引数   | text : 処理対象文字列、len : 指定バイト数、 truncation : 「...続きを読む」などの文言
 * 戻り値 | 加工した文字列
 * 詳細   | 長すぎる文字列を指定バイト数で切り取って「...続きを読む」のような文字列を返却
 ******************************************************************************/
function substr(text, len, truncation) {
  if (truncation === undefined) {
    truncation = '';
  }

  var text_array = text.split('');
  var count = 0;
  var str = '';
  var i = 0;
  for (i = 0; i < text_array.length; i++) {
    var n = escape(text_array[i]);
    if (n.length < 4) count++;
    else count += 2;
    if (count > len) {
      return str + truncation;
    }
    str += text.charAt(i);
  }
  return text;
}

/******************************************************************************
 * 関数名 | makeDateFormatStr()
 * 概要   | 日付形式(YYYYMMDD)の文字列を西暦文字列に変換
 * 引数   | 変換前日付文字列（YYYYMMDD）、西暦区切り文字（年など）
 * 戻り値 | datetime文字列（YYYY年MM月DD日）
 * 詳細   | 日付形式の文字列を西暦文字列に変換して返却する
 ******************************************************************************/
function makeDateFormatStr(dateStr, yearStr, monthStr, dayStr) {
  let afterDateStr = '';
  let dateStrTmp = String(dateStr);
  if (dateStrTmp != null && dateStrTmp) {
    let year = dateStrTmp.substr(0, 4);
    let month = dateStrTmp.substr(4, 2);
    let day = dateStrTmp.substr(6, 2);

    afterDateStr = year + yearStr + month + monthStr + day + dayStr;
  }
  return afterDateStr;
}

/******************************************************************************
 * 関数名 | makeMonthFormatStr()
 * 概要   | 日付形式(YYYYMM)の文字列を西暦文字列に変換
 * 引数   | 変換前日付文字列（YYYYMM）、西暦区切り文字（年など）
 * 戻り値 | datetime文字列（YYYY年MM月）
 * 詳細   | 日付形式の文字列を西暦文字列に変換して返却する
 ******************************************************************************/
function makeMonthFormatStr(dateStr, yearStr, monthStr) {
  let afterDateStr = '';
  let year = dateStr.substr(0, 4);
  let month = dateStr.substr(4, 2);
  afterDateStr = year + yearStr + month + monthStr;
  return afterDateStr;
}

/******************************************************************************
 * 関数名 | makeYearMonthFormatStr()
 * 概要   | 日付形式(YYYYMM)の文字列を西暦文字列(YY年MM月)に変換
 * 引数   | 変換前日付文字列（YYYYMM）、西暦区切り文字（年など）
 * 戻り値 | datetime文字列（YY年MM月）
 * 詳細   | 日付形式の文字列を西暦文字列に変換して返却する
 ******************************************************************************/
function makeYearMonthFormatStr(dateStr, yearStr, monthStr) {
  let afterDateStr = '';
  let year = dateStr.substr(2, 2);
  let month = dateStr.substr(4, 2);
  afterDateStr = year + yearStr + month + monthStr;
  return afterDateStr;
}

/******************************************************************************
 * 関数名 | makeMonthOnlyFormatStr()
 * 概要   | 日付形式(YYYYMM)の文字列を月の文字列に変換
 * 引数   | 変換前日付文字列（YYYYMM）、西暦区切り文字（年など）
 * 戻り値 | datetime文字列（MM月）
 * 詳細   | 日付形式の文字列を月の文字列に変換して返却する
 ******************************************************************************/
function makeMonthOnlyFormatStr(dateStr, monthStr) {
  let afterDateStr = '';
  let month = dateStr.substr(4, 2);
  afterDateStr = month + monthStr;
  return afterDateStr;
}

/******************************************************************************
 * 関数名 | makeYyMmStr()
 * 概要   | システム日付をYYYY年MM月文字列に変換して返却
 * 引数   | なし
 * 戻り値 | 年月（YYYY年MM月）
 * 詳細   | システム日付をYYYY年MM月文字列に変換して返却する
 ******************************************************************************/
function makeYyMmStr() {
  let date = new Date();
  let y = date.getFullYear();
  let m = date.getMonth() + 1;
  return y + '年' + m + '月';
}

/******************************************************************************
 * 関数名 | calcDiffYear(targetYmd, calcYmd)
 * 概要   | 引数に設定された日付を差し引きし、差分の年を返却
 * 引数   | target_ymd：対象年月日、calc_ymd：計算に使用する年月日
 * 戻り値 | 差分の年
 * 詳細   | 引数に設定された日付を差し引きし、差分の年(小数切り捨て)を返却
 ******************************************************************************/
function calcDiffYear(targetYmd, calcYmd) {
  let target_y = targetYmd.substr(0, 4);
  let target_m = targetYmd.substr(4, 2);
  let target_d = targetYmd.substr(6, 2);

  let calc_y = calcYmd.substr(0, 4);
  let calc_m = calcYmd.substr(4, 2);
  let calc_d = calcYmd.substr(6, 2);

  let targetDate = new Date(target_y + '/' + target_m + '/' + target_d);
  let calcDate = new Date(calc_y + '/' + calc_m + '/' + calc_d);

  let years = targetDate.getFullYear() - calcDate.getFullYear();
  let months = targetDate.getMonth() - calcDate.getMonth();

  if (months < 0) {
    years--;
  }

  return years;
}

/******************************************************************************
 * 関数名 | chackDateFormatStr()
 * 概要   | 入力された値が日付でYYYY/MM/DD形式になっているか調べる
 * 引数   | strDate = 入力された値
 * 戻り値 | 正 = true、不正 = false
 * 詳細   | 入力された値が日付でYYYY/MM/DD形式になっているか調べる
 ******************************************************************************/
function chackDateFormatStr(strDate) {
  if (!strDate.match(/^\d{4}\/\d{2}\/\d{2}$/)) {
    return false;
  }
  var y = strDate.split('/')[0];
  var m = strDate.split('/')[1] - 1;
  var d = strDate.split('/')[2];
  var date = new Date(y, m, d);
  if (date.getFullYear() != y || date.getMonth() != m || date.getDate() != d) {
    return false;
  }
  return true;
}

/******************************************************************************
 * 関数名 | convertStrToDate()
 * 概要   | 引数に設定された文字列の年月日からDate型のデータを変換
 * 引数   | 年文字列（YYYY）、月文字列（MM）、日文字列（DD）
 * 戻り値 | Date型に変換された年月日
 * 詳細   | 引数に設定された文字列の年月日からDate型のデータを変換
 ******************************************************************************/
function convertStrToDate(strYear, strMonth, strDate) {
  const convertDate = new Date(
    strYear + '-' + strMonth + '-' + strDate + '00:00:00'
  );
  return convertDate;
}

/******************************************************************************
 * 関数名 | isNumber(val)
 * 概要   | 数値チェック
 * 引数   | 数値か否かを判定する文字列
 * 戻り値 | true(数値)、false(数値以外)
 * 詳細   | 十進数の整数か否かを判定して結果を返却する
 ******************************************************************************/
function isNumber(val) {
  var regexp = new RegExp(/^[-]?([1-9]\d*|0)$/);
  return regexp.test(val);
}

/******************************************************************************
 * 関数名 | isEmoji(str)
 * 概要   | 絵文字チェック
 * 引数   | 絵文字が含まれているか否かを判定する文字列
 * 戻り値 | true(絵文字混入)、false(絵文字なし)
 * 詳細   | 絵文字が含まれているかを判定して結果を返却する
 ******************************************************************************/
function isEmoji(val) {
  var ranges = [
    '\ud83c[\udf00-\udfff]', // U+1F300 to U+1F3FF
    '\ud83d[\udc00-\ude4f]', // U+1F400 to U+1F64F
    '\ud83d[\ude80-\udeff]', // U+1F680 to U+1F6FF
  ];
  if (val.match(ranges.join('|'))) {
    // 絵文字あり
    return true;
  } else {
    // 絵文字なし
    return false;
  }
}

/******************************************************************************
 * 関数名 | splitCSV_REGEXP(str)
 * 概要   | CSVを行・カンマごとに区切った二次元配列を返却
 * 引数   | CSV全体の文字列
 * 戻り値 | 分割後の配列
 * 詳細   | CSV全体の文字列strを受け取り、それをCSVの二次元配列に変換して配列を返す関数
 ******************************************************************************/
function splitCSV_REGEXP(str) {
  var line = splitLineCsv(str);
  var res = [];
  for (var i = 0; i < line.length; i++) {
    res[i] = splitDataCsv(line[i]);
  }
  return res;
}

/******************************************************************************
 * 関数名 | splitLineCsv(str)
 * 概要   | CSVとして行ごとに分割した配列を返す
 * 引数   | CSV全体の文字列
 * 戻り値 | 分割後の配列
 * 詳細   | CSV全体の文字列strを受け取り、それをCSVとして行ごとに分割した配列を返す関数
 ******************************************************************************/
function splitLineCsv(str) {
  var res = [];
  var count = 0;
  var index1 = str.search(/[^"]*"\n/);
  while (index1 >= 0) {
    var index2 = str.indexOf('\n', index1 + 1);
    res[count] = str.substr(0, index2);
    str = str.substr(index2 + 1);
    count++;
    index1 = str.search(/[^"]*"\n/);
  }
  res[count] = str;
  return res;
}

/******************************************************************************
 * 関数名 | splitDataCsv(str)
 * 概要   | CSVとしてカンマごとに分割した配列を返す
 * 引数   | CSV全体の文字列
 * 戻り値 | 分割後の配列
 * 詳細   | CSV1行の文字列strを受け取り、それをCSVとしてカンマごとに分割した配列を返す関数
 ******************************************************************************/
function splitDataCsv(str) {
  var res = [];
  var index1 = str.search(/[^"]*",/);
  var count = 0;
  while (index1 >= 0) {
    var index2 = str.indexOf(',', index1 + 1);
    res[count] = str.substr(1, index2 - 2);
    res[count] = res[count].replace(/""/g, '"');
    str = str.substr(index2 + 1);
    count++;
    index1 = str.search(/[^"]*",/);
  }
  res[count] = str.substr(1, str.length - 2);
  res[count] = res[count].replace(/""/g, '"');
  res[count] = res[count].replace(/"/g, '');
  return res;
}

/******************************************************************************
 * 関数名 | splitDataCsv(str)
 * 概要   | CSVとしてカンマごとに分割した配列を返す
 * 引数   | CSV全体の文字列
 * 戻り値 | 分割後の配列
 * 詳細   | CSV1行の文字列strを受け取り、それをCSVとしてカンマごとに分割した配列を返す関数
 ******************************************************************************/
function htmlspecialchars(unsafeText) {
  if (typeof unsafeText !== 'string') {
    return unsafeText;
  }
  return unsafeText.replace(/[&'`"<>]/g, function (match) {
    return {
      '&': '&amp;',
      "'": '&#x27;',
      '`': '&#x60;',
      '"': '&quot;',
      '<': '&lt;',
      '>': '&gt;',
    }[match];
  });
}

/******************************************************************************
 * 関数名 | getStrByteLength(str)
 * 概要   | 文字列のバイト数を返却
 * 引数   | バイト数をカウントする文字列
 * 戻り値 | バイト数
 * 詳細   | 文字列のバイト数を取得して返却する
 ******************************************************************************/
function getStrByteLength(str) {
  return encodeURI(str).replace(/%../g, '*').length;
}

/******************************************************************************
 * 関数名 | getRndStr()
 * 概要   | ランダムな文字列作成関数
 * 引数   | なし
 * 戻り値 | ランダムな文字列
 * 詳細   | ランダムな文字列を作成して返却する
 ******************************************************************************/
function getRndStr() {
  // 使用文字の定義
  const set_str =
    'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';

  const len_str = 8;

  // ランダムな文字列の生成
  let result = '';
  for (let i = 0; i < len_str; i++) {
    result += set_str.charAt(Math.floor(Math.random() * set_str.length));
  }
  return result;
}

/******************************************************************************
 * 関数名 | convertStr()
 * 概要   | 引数に設定した文字列を置換する関数
 * 引数   | beforeStr:置換前文字列、afterStr:置換後文字列、targetStr:対象文字列
 * 戻り値 | 置き換え後の文字列
 * 詳細   | 引数に設定した文字列を使用して置換した文字列返却する
 ******************************************************************************/
function convertStr(beforeStr, afterStr, targetStr) {
  let resultStr = targetStr;
  if (resultStr == beforeStr) {
    resultStr = resultStr.replace(beforeStr, afterStr);
  }
  return resultStr;
}

/******************************************************************************
 * 関数名 | calcActEvlScoreMathFloor()
 * 概要   | 引数に設定した値から評価点数を計算し、小数第2位で切り捨て関数
 * 引数   | targetScore:計算元の評価値、goalScore:目標の評価値、weight:ウェイト
 * 戻り値 | 計算後の評価点数
 * 詳細   | 引数に設定した値から評価点数を計算し、小数第2位で切り捨てた数値返却する
 ******************************************************************************/
function calcActEvlScoreMathFloor(targetScore, goalScore, weight) {
  let calcEvalScore = 0;
  if (convertInitScoreVal(targetScore) != 0) {
    calcEvalScore =
      Math.floor((convertInitScoreVal(targetScore) / goalScore) * weight * 10) /
      10;
  }
  return calcEvalScore;
}

/******************************************************************************
 * 関数名 | calcAvarageScoreMathFloor()
 * 概要   | 引数に設定された評価値の平均値算出し、小数第2位で切り捨てする関数
 * 引数   | selfScore:自己評価の評価値、firstScore:一次評価の評価値、goalValue:評価点数の目標値
 * 戻り値 | 計算後の評価点数
 * 詳細   | 引数に設定された評価値の平均値算出し、小数第2位で切り捨てた数値返却する
 ******************************************************************************/
function calcAvarageScoreMathFloor(selfScore, firstScore, goalValue) {
  let calcAvarageScore = 0;
  let totalScore = selfScore + firstScore;
  if (totalScore != 0) {
    calcAvarageScore = Math.floor(((selfScore + firstScore) / 2) * 10) / 10;
    if (calcAvarageScore > goalValue) {
      // 評価点数が目標値より大きい場合、評価点数に目標値を設定
      calcAvarageScore = goalValue;
    }
  }
  return calcAvarageScore;
}

/******************************************************************************
 * 関数名 | calcAvarageScoreMathFloorUsePrint()
 * 概要   | 引数に設定された評価値の平均値算出し、小数第2位で切り捨てする関数(印刷で使用)
 * 引数   | selfScore:自己評価の評価値、firstScore:一次評価の評価値、goalValue:評価点数の目標値、evalMonth：評価年月
 * 戻り値 | 計算後の評価点数
 * 詳細   | 引数に設定された評価値の平均値算出し、小数第2位で切り捨てた数値返却する
 ******************************************************************************/
function calcAvarageScoreMathFloorUsePrint(
  selfScore,
  firstScore,
  goalValue,
  evalMonth
) {
  let calcAvarageScore = '';
  if (evalMonth != '999999') {
    // 評価年月が日付初期値(999999)以外の場合に計算
    if (selfScore != SCORE_INIT_VAL && firstScore != SCORE_INIT_VAL) {
      let totalScore = selfScore + firstScore;
      if (totalScore != 0) {
        calcAvarageScore = Math.floor(((selfScore + firstScore) / 2) * 10) / 10;
        if (calcAvarageScore > goalValue) {
          // 評価点数が目標値より大きい場合、評価点数に目標値を設定
          calcAvarageScore = goalValue;
        }
      } else {
        // 点数0は「0」を表示
        calcAvarageScore = 0;
      }
    }
  }
  return calcAvarageScore;
}

/******************************************************************************
 * 関数名 | totalActEvlScoreMathFloor()
 * 概要   | 引数に設定した行動目標の評価点数を合計し、小数第2位で切り捨て関数
 * 引数   | evalScore1_1～evalScore6_2:合計計算に使用する評価値
 * 戻り値 | 合計後の評価点数
 * 詳細   | 引数に設定した行動目標の評価点数を合計し、小数第2位で切り捨て数値を返却する
 ******************************************************************************/
function totalActEvlScoreMathFloor(
  evalScore1_1,
  evalScore1_2,
  evalScore2_1,
  evalScore2_2,
  evalScore3_1,
  evalScore3_2,
  evalScore4_1,
  evalScore4_2,
  evalScore5_1,
  evalScore5_2,
  evalScore6_1,
  evalScore6_2
) {
  let totalEvalScore = 0;
  let localEvalScore1_1 = evalScore1_1 * 10;
  let localEvalScore1_2 = evalScore1_2 * 10;
  let localEvalScore2_1 = evalScore2_1 * 10;
  let localEvalScore2_2 = evalScore2_2 * 10;
  let localEvalScore3_1 = evalScore3_1 * 10;
  let localEvalScore3_2 = evalScore3_2 * 10;
  let localEvalScore4_1 = evalScore4_1 * 10;
  let localEvalScore4_2 = evalScore4_2 * 10;
  let localEvalScore5_1 = evalScore5_1 * 10;
  let localEvalScore5_2 = evalScore5_2 * 10;
  let localEvalScore6_1 = evalScore6_1 * 10;
  let localEvalScore6_2 = evalScore6_2 * 10;

  totalEvalScore =
    localEvalScore1_1 +
    localEvalScore1_2 +
    localEvalScore2_1 +
    localEvalScore2_2 +
    localEvalScore3_1 +
    localEvalScore3_2 +
    localEvalScore4_1 +
    localEvalScore4_2 +
    localEvalScore5_1 +
    localEvalScore5_2 +
    localEvalScore6_1 +
    localEvalScore6_2;

  totalEvalScore = Math.floor(totalEvalScore) / 10;

  return totalEvalScore;
}

/******************************************************************************
 * 関数名 | calcChgEvlScoreMathFloor()
 * 概要   | 引数に設定した値からチャレンジ目標の評価点数を計算し、小数第2位で切り捨て関数
 * 引数   | targetScore:計算元の評価値、goalScore:目標の評価値、weight:ウェイト
 * 戻り値 | 計算後の評価点数
 * 詳細   | 引数に設定した値からチャレンジ目標の評価点数を計算し、小数第2位で切り捨てた数値返却する
 ******************************************************************************/
function calcChgEvlScoreMathFloor(targetScore, goalScore, weight) {
  let calcEvalScore = 0;
  if (convertInitScoreVal(targetScore) != 0) {
    calcEvalScore =
      Math.floor(
        (convertInitScoreVal(targetScore) / Number(goalScore)) *
          Number(weight) *
          10
      ) / 10;
  }
  return calcEvalScore;
}

/******************************************************************************
 * 関数名 | totalChgEvlScoreMathFloor()
 * 概要   | 引数に設定したチャレンジ目標の評価点数を合計し、小数第2位で切り捨て関数
 * 引数   | evalScore1～evalScore4:合計計算に使用する評価値
 * 戻り値 | 合計後の評価点数
 * 詳細   | 引数に設定したチャレンジ目標の評価点数を合計し、小数第2位で切り捨て数値を返却する
 ******************************************************************************/
function totalChgEvlScoreMathFloor(
  evalScore1,
  evalScore2,
  evalScore3,
  evalScore4
) {
  let totalEvalScore = 0;
  let localEvalScore1 = evalScore1 * 10;
  let localEvalScore2 = evalScore2 * 10;
  let localEvalScore3 = evalScore3 * 10;
  let localEvalScore4 = evalScore4 * 10;

  totalEvalScore =
    localEvalScore1 + localEvalScore2 + localEvalScore3 + localEvalScore4;

  totalEvalScore = Math.floor(totalEvalScore) / 10;

  return totalEvalScore;
}

/******************************************************************************
 * 関数名 | convertEvaluationStatus()
 * 概要   | 引数の状態コードを対応する文字列に変換する関数
 * 引数   | evalStatusCode:評価状態コード
 * 戻り値 | 変換した評価状態の文字列
 * 詳細   | 引数に設定した評価状態に対応する評価状態の文字列を返却する
 ******************************************************************************/
function convertEvaluationStatus(evalStatusCode) {
  let evalStatusStr = '';
  if (evalStatusCode == '1') {
    evalStatusStr = '自己評価待ち';
  } else if (evalStatusCode == '2') {
    evalStatusStr = '自己評価中';
  } else if (evalStatusCode == '3') {
    evalStatusStr = '一次評価待ち';
  } else if (evalStatusCode == '4') {
    evalStatusStr = '一次評価中';
  } else if (evalStatusCode == '5') {
    evalStatusStr = '二次評価待ち';
  } else if (evalStatusCode == '6') {
    evalStatusStr = '二次評価中';
  } else if (evalStatusCode == '7') {
    evalStatusStr = '完了';
  } else if (evalStatusCode == '0') {
    evalStatusStr = '準備中';
  }
  return evalStatusStr;
}

/******************************************************************************
 * 関数名 | makeReplaceTitleStr()
 * 概要   | 文字列の[YYYY]、[MM]、[M]を西暦文字列に変換
 * 引数   | 変換前日付文字列、開始年月日(YYYYMMDD)、終了年月日月(YYYYMMDD)
 * 戻り値 | 西暦文字列等を置換した文字列
 * 詳細   | 文字列の[YYYY]、[MM]、[M]を西暦文字列に変換して返却する
 ******************************************************************************/
function makeReplaceTitleStr(targetStr, startYmd, endYmd) {
  let targetYear = '[YYYY]';
  let targetMonth = '[MM]';
  let targetPeriod = '[M]';
  let replaceYear = endYmd.substr(0, 4);
  let replaceMonth = endYmd.substr(4, 2);

  let replacePeriod = calcDatePeriodStr(startYmd, endYmd);
  let afterDateStr = targetStr;

  // [YYYY]置換
  if (afterDateStr.indexOf(targetYear) != -1) {
    // [YYYY]文字が存在する場合
    afterDateStr = afterDateStr.replace(targetYear, replaceYear);
  }

  // [MM]置換
  if (afterDateStr.indexOf(targetMonth) != -1) {
    // [MM]文字が存在する場合
    afterDateStr = afterDateStr.replace(targetMonth, replaceMonth);
  }

  // [M]置換
  if (afterDateStr.indexOf(targetPeriod) != -1) {
    // [M]文字が存在する場合
    afterDateStr = afterDateStr.replace(targetPeriod, replacePeriod);
  }

  return afterDateStr;
}

/******************************************************************************
 * 関数名 | calcDatePeriodStr(startYmd, endYmd)
 * 概要   | 終了日付から開始日付を差し引いた 月数 + 1 を返却
 * 引数   | 開始年月日(YYYYMMDD)、終了年月日月(YYYYMMDD)
 * 戻り値 | 月数の文字列
 * 詳細   | 終了日付から開始日付を差し引いた 月数 + 1 を返却する
 ******************************************************************************/
function calcDatePeriodStr(startYmd, endYmd) {
  let endYear = Number(endYmd.substr(0, 4));
  let endMonth = Number(endYmd.substr(4, 2));
  let startYear = Number(startYmd.substr(0, 4));
  let startMonth = Number(startYmd.substr(4, 2));

  // 月数を算出
  let delta = (endYear - startYear) * 12 + (endMonth - startMonth) + 1;

  return String(delta);
}

/******************************************************************************
 * 関数名 | makeEvalNum(startYmd, endYmd, interval)
 * 概要   | 終了日付から開始日付を差し引いた 月数 + 1 を返却
 * 引数   | 開始年月日(YYYYMMDD)、終了年月日月(YYYYMMDD)、interval：間隔
 * 戻り値 | 算出した評価回数
 * 詳細   | 開始日、終了日、間隔をもとに評価回数を算出して返却
 ******************************************************************************/
function makeEvalNum(startYmd, endYmd, interval) {
  let endYear = Number(endYmd.substr(0, 4));
  let endMonth = Number(endYmd.substr(4, 2));
  let startYear = Number(startYmd.substr(0, 4));
  let startMonth = Number(startYmd.substr(4, 2));

  // 月数を算出
  let delta = (endYear - startYear) * 12 + (endMonth - startMonth) + 1;

  return String(Math.round(delta / interval));
}

/******************************************************************************
 * 関数名 | makeEvalMonth(startYmd, endYmd, interval)
 * 概要   | 開始日、終了日、間隔をもとにYYYYMMの年月文字列を返却
 * 引数   | 開始年月日(YYYYMMDD)、終了年月日月(YYYYMMDD)、interval：間隔
 * 戻り値 | 算出した年月文字列(算出した年月が終了日より未来の場合は999999を返却)
 * 詳細   | 開始日、終了日、間隔をもとにYYYYMMの年月文字列を返却
 ******************************************************************************/
function makeEvalMonth(startYmd, endYmd, interval) {
  let dtStartStr =
    startYmd.substr(0, 4) +
    '-' +
    startYmd.substr(4, 2) +
    '-' +
    startYmd.substr(6, 2);
  const dtAddition = new Date(dtStartStr);

  let dtEndStr =
    endYmd.substr(0, 4) + '-' + endYmd.substr(4, 2) + '-' + endYmd.substr(6, 2);
  const dtEnd = new Date(dtEndStr);

  // 開始日に月を加算
  dtAddition.setMonth(dtAddition.getMonth() + interval);

  // 算出した年月が終了日より未来の場合は999999を返却
  if (dtAddition > dtEnd) {
    return EVAL_MONTH_INIT_VAL;
  } else {
    const yyyy = dtAddition.getFullYear();
    const mm = ('00' + (dtAddition.getMonth() + 1)).slice(-2);
    return yyyy + mm;
  }
}

/******************************************************************************
 * 関数名 | convertInitScoreVal(score)
 * 概要   | 評価の数値が初期値(-999999)の場合、0を返却
 * 引数   | 評価の数値
 * 戻り値 | 初期値を変換した0に変換した値
 * 詳細   | 評価の数値が初期値(-999999)の場合、0を返却し、初期値でない場合は変換なしで返却
 ******************************************************************************/
function convertInitScoreVal(score) {
  let retVal;
  if (score != SCORE_INIT_VAL) {
    retVal = Number(score);
  } else {
    retVal = 0;
  }
  return retVal;
}

/******************************************************************************
 * 関数名 | convertShowMonth(yearMonth)
 * 概要   | 評価の年月の月について「MM月」の形式で返却
 * 引数   | 評価の年月(YYYYMM)
 * 戻り値 | 評価の年月(MM月)
 * 詳細   | 評価の年月の月について「MM月」の形式で返却
 ******************************************************************************/
function convertShowMonth(yearMonth) {
  return String(yearMonth).substring(4, 6) + '月';
}

/******************************************************************************
 * 関数名 | makeActHeader(item)
 * 概要   | 行動目標一覧のヘッダーを作成する
 * 引数   | 主キーに紐づく評価情報テーブル
 * 戻り値 | 行動目標一覧のヘッダー
 * 詳細   | 行動目標一覧のヘッダーを作成する
 ******************************************************************************/
function makeActHeader(item) {
  //----- 人間力表ヘッダの設定
  var headersActEmt = [];
  var firstHeader = {
    text: '評価',
    value: 'EVAL_KIND_NAME',
  };
  headersActEmt.push(firstHeader);

  if (item.EVAL_MONTH_1 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth1 = {
      text: convertShowMonth(item.EVAL_MONTH_1),
      value: 'ACT_SCORE_1',
    };
    headersActEmt.push(actEvalMonth1);
  }
  if (item.EVAL_MONTH_2 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth2 = {
      text: convertShowMonth(item.EVAL_MONTH_2),
      value: 'ACT_SCORE_2',
    };
    headersActEmt.push(actEvalMonth2);
  }
  if (item.EVAL_MONTH_3 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth3 = {
      text: convertShowMonth(item.EVAL_MONTH_3),
      value: 'ACT_SCORE_3',
    };
    headersActEmt.push(actEvalMonth3);
  }
  if (item.EVAL_MONTH_4 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth4 = {
      text: convertShowMonth(item.EVAL_MONTH_4),
      value: 'ACT_SCORE_4',
    };
    headersActEmt.push(actEvalMonth4);
  }
  if (item.EVAL_MONTH_5 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth5 = {
      text: convertShowMonth(item.EVAL_MONTH_5),
      value: 'ACT_SCORE_5',
    };
    headersActEmt.push(actEvalMonth5);
  }
  if (item.EVAL_MONTH_6 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth6 = {
      text: convertShowMonth(item.EVAL_MONTH_6),
      value: 'ACT_SCORE_6',
    };
    headersActEmt.push(actEvalMonth6);
  }
  if (item.EVAL_MONTH_7 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth7 = {
      text: convertShowMonth(item.EVAL_MONTH_7),
      value: 'ACT_SCORE_7',
    };
    headersActEmt.push(actEvalMonth7);
  }
  if (item.EVAL_MONTH_8 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth8 = {
      text: convertShowMonth(item.EVAL_MONTH_8),
      value: 'ACT_SCORE_8',
    };
    headersActEmt.push(actEvalMonth8);
  }
  if (item.EVAL_MONTH_9 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth9 = {
      text: convertShowMonth(item.EVAL_MONTH_9),
      value: 'ACT_SCORE_9',
    };
    headersActEmt.push(actEvalMonth9);
  }
  if (item.EVAL_MONTH_10 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth10 = {
      text: convertShowMonth(item.EVAL_MONTH_10),
      value: 'ACT_SCORE_10',
    };
    headersActEmt.push(actEvalMonth10);
  }
  if (item.EVAL_MONTH_11 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth11 = {
      text: convertShowMonth(item.EVAL_MONTH_11),
      value: 'ACT_SCORE_11',
    };
    headersActEmt.push(actEvalMonth11);
  }
  if (item.EVAL_MONTH_12 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth12 = {
      text: convertShowMonth(item.EVAL_MONTH_12),
      value: 'ACT_SCORE_12',
    };
    headersActEmt.push(actEvalMonth12);
  }
  var actEvalTotal = {
    text: '合計',
    value: 'ACT_SCORE_TOTAL',
    align: 'right',
  };
  headersActEmt.push(actEvalTotal);

  return headersActEmt;
}

/******************************************************************************
 * 関数名 | makeActEmt(item)
 * 概要   | 行動目標 一覧のデータを作成する
 * 引数   | 主キーに紐づく評価情報テーブル
 * 戻り値 | 行動目標 一覧のデータ
 * 詳細   | 行動目標 一覧のデータを作成する
 ******************************************************************************/
function makeActEmt(
  item,
  selfScore1,
  selfScore2,
  selfScore3,
  selfScore4,
  selfScore5,
  selfScore6,
  selfScore7,
  selfScore8,
  selfScore9,
  selfScore10,
  selfScore11,
  selfScore12,
  firstScore1,
  firstScore2,
  firstScore3,
  firstScore4,
  firstScore5,
  firstScore6,
  firstScore7,
  firstScore8,
  firstScore9,
  firstScore10,
  firstScore11,
  firstScore12,
  symbolPoint1,
  symbolPoint2,
  symbolPoint3,
  symbolPoint4,
  symbolPoint5,
  symbolMark1,
  symbolMark2,
  symbolMark3,
  symbolMark4,
  symbolMark5
) {
  var itemsActEmt = [];
  var actEmtSelf = {};
  var actEmtFirst = {};
  var actEmtSelfTotal = 0;
  var actEmtFirstTotal = 0;

  //----- 自己評価データ作成
  const keyKindSelf = 'EVAL_KIND_NAME';
  const valueKindSelf = '自己';
  actEmtSelf[keyKindSelf] = valueKindSelf;

  var cnt = 1;
  if (item.EVAL_MONTH_1 != EVAL_MONTH_INIT_VAL) {
    const key1 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value1 = decideSymbol(
      selfScore1,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key1] = value1;
    if (selfScore1 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore1);
    }
  }
  if (item.EVAL_MONTH_2 != EVAL_MONTH_INIT_VAL) {
    const key2 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value2 = decideSymbol(
      selfScore2,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key2] = value2;
    if (selfScore2 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore2);
    }
  }
  if (item.EVAL_MONTH_3 != EVAL_MONTH_INIT_VAL) {
    const key3 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value3 = decideSymbol(
      selfScore3,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key3] = value3;
    if (selfScore3 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore3);
    }
  }
  if (item.EVAL_MONTH_4 != EVAL_MONTH_INIT_VAL) {
    const key4 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value4 = decideSymbol(
      selfScore4,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key4] = value4;
    if (selfScore4 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore4);
    }
  }
  if (item.EVAL_MONTH_5 != EVAL_MONTH_INIT_VAL) {
    const key5 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value5 = decideSymbol(
      selfScore5,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key5] = value5;
    if (selfScore5 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore5);
    }
  }
  if (item.EVAL_MONTH_6 != EVAL_MONTH_INIT_VAL) {
    const key6 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value6 = decideSymbol(
      selfScore6,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key6] = value6;
    if (selfScore6 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore6);
    }
  }
  if (item.EVAL_MONTH_7 != EVAL_MONTH_INIT_VAL) {
    const key7 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value7 = decideSymbol(
      selfScore7,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key7] = value7;
    if (selfScore7 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore7);
    }
  }
  if (item.EVAL_MONTH_8 != EVAL_MONTH_INIT_VAL) {
    const key8 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value8 = decideSymbol(
      selfScore8,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key8] = value8;
    if (selfScore8 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore8);
    }
  }
  if (item.EVAL_MONTH_9 != EVAL_MONTH_INIT_VAL) {
    const key9 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value9 = decideSymbol(
      selfScore9,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key9] = value9;
    if (selfScore9 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore9);
    }
  }
  if (item.EVAL_MONTH_10 != EVAL_MONTH_INIT_VAL) {
    const key10 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value10 = decideSymbol(
      selfScore10,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key10] = value10;
    if (selfScore10 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore10);
    }
  }
  if (item.EVAL_MONTH_11 != EVAL_MONTH_INIT_VAL) {
    const key11 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value11 = decideSymbol(
      selfScore11,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key11] = value11;
    if (selfScore11 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore11);
    }
  }
  if (item.EVAL_MONTH_12 != EVAL_MONTH_INIT_VAL) {
    const key12 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value12 = decideSymbol(
      selfScore12,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtSelf[key12] = value12;
    if (selfScore12 != SCORE_INIT_VAL) {
      actEmtSelfTotal = actEmtSelfTotal + Number(selfScore12);
    }
  }
  const keyTotalSelf = 'ACT_SCORE_TOTAL';
  const valueTotalSelf = Number(actEmtSelfTotal);
  actEmtSelf[keyTotalSelf] = valueTotalSelf;

  itemsActEmt.push(actEmtSelf);

  //----- 一次評価データ作成
  const keyKindFirst = 'EVAL_KIND_NAME';
  const valueKindFirst = '一次';
  actEmtFirst[keyKindFirst] = valueKindFirst;

  cnt = 1;
  if (item.EVAL_MONTH_1 != EVAL_MONTH_INIT_VAL) {
    const key1 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value1 = decideSymbol(
      firstScore1,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key1] = value1;
    if (firstScore1 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore1);
    }
  }
  if (item.EVAL_MONTH_2 != EVAL_MONTH_INIT_VAL) {
    const key2 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value2 = decideSymbol(
      firstScore2,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key2] = value2;
    if (firstScore2 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore2);
    }
  }
  if (item.EVAL_MONTH_3 != EVAL_MONTH_INIT_VAL) {
    const key3 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value3 = decideSymbol(
      firstScore3,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key3] = value3;
    if (firstScore3 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore3);
    }
  }
  if (item.EVAL_MONTH_4 != EVAL_MONTH_INIT_VAL) {
    const key4 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value4 = decideSymbol(
      firstScore4,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key4] = value4;
    if (firstScore4 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore4);
    }
  }
  if (item.EVAL_MONTH_5 != EVAL_MONTH_INIT_VAL) {
    const key5 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value5 = decideSymbol(
      firstScore5,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key5] = value5;
    if (firstScore5 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore5);
    }
  }
  if (item.EVAL_MONTH_6 != EVAL_MONTH_INIT_VAL) {
    const key6 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value6 = decideSymbol(
      firstScore6,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key6] = value6;
    if (firstScore6 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore6);
    }
  }
  if (item.EVAL_MONTH_7 != EVAL_MONTH_INIT_VAL) {
    const key7 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value7 = decideSymbol(
      firstScore7,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key7] = value7;
    if (firstScore7 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore7);
    }
  }
  if (item.EVAL_MONTH_8 != EVAL_MONTH_INIT_VAL) {
    const key8 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value8 = decideSymbol(
      firstScore8,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key8] = value8;
    if (firstScore8 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore8);
    }
  }
  if (item.EVAL_MONTH_9 != EVAL_MONTH_INIT_VAL) {
    const key9 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value9 = decideSymbol(
      firstScore9,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key9] = value9;
    if (firstScore9 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore9);
    }
  }
  if (item.EVAL_MONTH_10 != EVAL_MONTH_INIT_VAL) {
    const key10 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value10 = decideSymbol(
      firstScore10,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key10] = value10;
    if (firstScore10 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore10);
    }
  }
  if (item.EVAL_MONTH_11 != EVAL_MONTH_INIT_VAL) {
    const key11 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value11 = decideSymbol(
      firstScore11,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key11] = value11;
    if (firstScore11 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore11);
    }
  }
  if (item.EVAL_MONTH_12 != EVAL_MONTH_INIT_VAL) {
    const key12 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    const value12 = decideSymbol(
      firstScore12,
      symbolPoint1,
      symbolPoint2,
      symbolPoint3,
      symbolPoint4,
      symbolPoint5,
      symbolMark1,
      symbolMark2,
      symbolMark3,
      symbolMark4,
      symbolMark5
    );
    actEmtFirst[key12] = value12;
    if (firstScore12 != SCORE_INIT_VAL) {
      actEmtFirstTotal = actEmtFirstTotal + Number(firstScore12);
    }
  }
  const keyTotalFirst = 'ACT_SCORE_TOTAL';
  const valueTotalFirst = Number(actEmtFirstTotal);
  actEmtFirst[keyTotalFirst] = valueTotalFirst;

  itemsActEmt.push(actEmtFirst);

  return itemsActEmt;
}

/******************************************************************************
 * 関数名 | makeActEmtTemplate()
 * 概要   | 行動目標 空枠一覧のデータを作成する
 * 引数   | なし
 * 戻り値 | 行動目標 一覧のデータ（空データ）
 * 詳細   | 行動目標 一覧のデータ（空データ）を作成する
 ******************************************************************************/
function makeActEmtTemplate(
  evalMonth1,
  evalMonth2,
  evalMonth3,
  evalMonth4,
  evalMonth5,
  evalMonth6,
  evalMonth7,
  evalMonth8,
  evalMonth9,
  evalMonth10,
  evalMonth11,
  evalMonth12
) {
  var itemsActEmt = [];
  var actEmtSelf = {};
  var actEmtFirst = {};

  //----- 自己評価データ作成
  const keyKindSelf = 'EVAL_KIND_NAME';
  const valueKindSelf = '自己';
  actEmtSelf[keyKindSelf] = valueKindSelf;

  var cnt = 1;
  if (evalMonth1 != EVAL_MONTH_INIT_VAL) {
    const key1 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key1] = '';
  }
  if (evalMonth2 != EVAL_MONTH_INIT_VAL) {
    const key2 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key2] = '';
  }
  if (evalMonth3 != EVAL_MONTH_INIT_VAL) {
    const key3 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key3] = '';
  }
  if (evalMonth4 != EVAL_MONTH_INIT_VAL) {
    const key4 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key4] = '';
  }
  if (evalMonth5 != EVAL_MONTH_INIT_VAL) {
    const key5 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key5] = '';
  }
  if (evalMonth6 != EVAL_MONTH_INIT_VAL) {
    const key6 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key6] = '';
  }
  if (evalMonth7 != EVAL_MONTH_INIT_VAL) {
    const key7 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key7] = '';
  }
  if (evalMonth8 != EVAL_MONTH_INIT_VAL) {
    const key8 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key8] = '';
  }
  if (evalMonth9 != EVAL_MONTH_INIT_VAL) {
    const key9 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key9] = '';
  }
  if (evalMonth10 != EVAL_MONTH_INIT_VAL) {
    const key10 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key10] = '';
  }
  if (evalMonth11 != EVAL_MONTH_INIT_VAL) {
    const key11 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key11] = '';
  }
  if (evalMonth12 != EVAL_MONTH_INIT_VAL) {
    const key12 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtSelf[key12] = '';
  }
  const keyTotalSelf = 'ACT_SCORE_TOTAL';
  const valueTotalSelf = '';
  actEmtSelf[keyTotalSelf] = valueTotalSelf;

  itemsActEmt.push(actEmtSelf);

  //----- 一次評価データ作成
  const keyKindFirst = 'EVAL_KIND_NAME';
  const valueKindFirst = '一次';
  actEmtFirst[keyKindFirst] = valueKindFirst;

  cnt = 1;
  if (evalMonth1 != EVAL_MONTH_INIT_VAL) {
    const key1 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key1] = '';
  }
  if (evalMonth2 != EVAL_MONTH_INIT_VAL) {
    const key2 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key2] = '';
  }
  if (evalMonth3 != EVAL_MONTH_INIT_VAL) {
    const key3 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key3] = '';
  }
  if (evalMonth4 != EVAL_MONTH_INIT_VAL) {
    const key4 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key4] = '';
  }
  if (evalMonth5 != EVAL_MONTH_INIT_VAL) {
    const key5 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key5] = '';
  }
  if (evalMonth6 != EVAL_MONTH_INIT_VAL) {
    const key6 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key6] = '';
  }
  if (evalMonth7 != EVAL_MONTH_INIT_VAL) {
    const key7 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key7] = '';
  }
  if (evalMonth8 != EVAL_MONTH_INIT_VAL) {
    const key8 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key8] = '';
  }
  if (evalMonth9 != EVAL_MONTH_INIT_VAL) {
    const key9 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key9] = '';
  }
  if (evalMonth10 != EVAL_MONTH_INIT_VAL) {
    const key10 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key10] = '';
  }
  if (evalMonth11 != EVAL_MONTH_INIT_VAL) {
    const key11 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key11] = '';
  }
  if (evalMonth12 != EVAL_MONTH_INIT_VAL) {
    const key12 = 'ACT_SCORE_' + String(cnt);
    cnt = cnt + 1;
    actEmtFirst[key12] = '';
  }
  const keyTotalFirst = 'ACT_SCORE_TOTAL';
  const valueTotalFirst = '';
  actEmtFirst[keyTotalFirst] = valueTotalFirst;

  itemsActEmt.push(actEmtFirst);

  return itemsActEmt;
}

// 評価記号設定関数
function decideSymbol(
  actScore,
  symbolPoint1,
  symbolPoint2,
  symbolPoint3,
  symbolPoint4,
  symbolPoint5,
  symbolMark1,
  symbolMark2,
  symbolMark3,
  symbolMark4,
  symbolMark5
) {
  var retSymbolMark = '';
  if (actScore == symbolPoint1) {
    retSymbolMark = symbolMark1;
  } else if (actScore == symbolPoint2) {
    retSymbolMark = symbolMark2;
  } else if (actScore == symbolPoint3) {
    retSymbolMark = symbolMark3;
  } else if (actScore == symbolPoint4) {
    retSymbolMark = symbolMark4;
  } else if (actScore == symbolPoint5) {
    retSymbolMark = symbolMark5;
  }
  return retSymbolMark;
}

/******************************************************************************
 * 関数名 | makeChgHeader(item)
 * 概要   | チャレンジ目標一覧のヘッダーを作成する
 * 引数   | 主キーに紐づく評価情報テーブル
 * 戻り値 | チャレンジ目標一覧のヘッダー
 * 詳細   | チャレンジ目標一覧のヘッダーを作成する
 ******************************************************************************/
function makeChgHeader(item) {
  //----- 人間力表ヘッダの設定
  var headersChgEmt = [];
  var firstHeader = {
    text: '評価',
    value: 'EVAL_KIND_NAME',
  };
  headersChgEmt.push(firstHeader);

  if (item.EVAL_MONTH_1 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth1 = {
      text: convertShowMonth(item.EVAL_MONTH_1),
      value: 'CHG_SCORE_1',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth1);
  }
  if (item.EVAL_MONTH_2 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth2 = {
      text: convertShowMonth(item.EVAL_MONTH_2),
      value: 'CHG_SCORE_2',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth2);
  }
  if (item.EVAL_MONTH_3 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth3 = {
      text: convertShowMonth(item.EVAL_MONTH_3),
      value: 'CHG_SCORE_3',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth3);
  }
  if (item.EVAL_MONTH_4 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth4 = {
      text: convertShowMonth(item.EVAL_MONTH_4),
      value: 'CHG_SCORE_4',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth4);
  }
  if (item.EVAL_MONTH_5 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth5 = {
      text: convertShowMonth(item.EVAL_MONTH_5),
      value: 'CHG_SCORE_5',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth5);
  }
  if (item.EVAL_MONTH_6 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth6 = {
      text: convertShowMonth(item.EVAL_MONTH_6),
      value: 'CHG_SCORE_6',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth6);
  }
  if (item.EVAL_MONTH_7 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth7 = {
      text: convertShowMonth(item.EVAL_MONTH_7),
      value: 'CHG_SCORE_7',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth7);
  }
  if (item.EVAL_MONTH_8 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth8 = {
      text: convertShowMonth(item.EVAL_MONTH_8),
      value: 'CHG_SCORE_8',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth8);
  }
  if (item.EVAL_MONTH_9 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth9 = {
      text: convertShowMonth(item.EVAL_MONTH_9),
      value: 'CHG_SCORE_9',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth9);
  }
  if (item.EVAL_MONTH_10 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth10 = {
      text: convertShowMonth(item.EVAL_MONTH_10),
      value: 'CHG_SCORE_10',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth10);
  }
  if (item.EVAL_MONTH_11 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth11 = {
      text: convertShowMonth(item.EVAL_MONTH_11),
      value: 'CHG_SCORE_11',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth11);
  }
  if (item.EVAL_MONTH_12 != EVAL_MONTH_INIT_VAL) {
    var actEvalMonth12 = {
      text: convertShowMonth(item.EVAL_MONTH_12),
      value: 'CHG_SCORE_12',
      align: 'right',
    };
    headersChgEmt.push(actEvalMonth12);
  }
  var actEvalTotal = {
    text: '合計',
    value: 'CHG_SCORE_TOTAL',
    align: 'right',
  };
  headersChgEmt.push(actEvalTotal);

  return headersChgEmt;
}

/******************************************************************************
 * 関数名 | makeChgEmt(item)
 * 概要   | チャレンジ目標 一覧のデータを作成する
 * 引数   | 主キーに紐づく評価情報テーブル
 * 戻り値 | チャレンジ目標 一覧のデータ
 * 詳細   | チャレンジ目標 一覧のデータを作成する
 ******************************************************************************/
function makeChgEmt(
  item,
  selfScore1,
  selfScore2,
  selfScore3,
  selfScore4,
  selfScore5,
  selfScore6,
  selfScore7,
  selfScore8,
  selfScore9,
  selfScore10,
  selfScore11,
  selfScore12,
  firstScore1,
  firstScore2,
  firstScore3,
  firstScore4,
  firstScore5,
  firstScore6,
  firstScore7,
  firstScore8,
  firstScore9,
  firstScore10,
  firstScore11,
  firstScore12
) {
  var itemsChgEmt = [];
  var chgSelf = {};
  var chgFirst = {};
  var chgSelfTotal = 0;
  var chgFirstTotal = 0;

  //----- 自己評価データ作成
  const keyKindSelf = 'EVAL_KIND_NAME';
  const valueKindSelf = '自己';
  chgSelf[keyKindSelf] = valueKindSelf;

  var cnt = 1;
  if (item.EVAL_MONTH_1 != EVAL_MONTH_INIT_VAL) {
    const key1 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value1 = selfScore1;
    if (value1 == SCORE_INIT_VAL) {
      value1 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value1);
    }
    chgSelf[key1] = value1;
  }
  if (item.EVAL_MONTH_2 != EVAL_MONTH_INIT_VAL) {
    const key2 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value2 = selfScore2;
    if (value2 == SCORE_INIT_VAL) {
      value2 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value2);
    }
    chgSelf[key2] = value2;
  }
  if (item.EVAL_MONTH_3 != EVAL_MONTH_INIT_VAL) {
    const key3 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value3 = selfScore3;
    if (value3 == SCORE_INIT_VAL) {
      value3 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value3);
    }
    chgSelf[key3] = value3;
  }
  if (item.EVAL_MONTH_4 != EVAL_MONTH_INIT_VAL) {
    const key4 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value4 = selfScore4;
    if (value4 == SCORE_INIT_VAL) {
      value4 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value4);
    }
    chgSelf[key4] = value4;
  }
  if (item.EVAL_MONTH_5 != EVAL_MONTH_INIT_VAL) {
    const key5 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value5 = selfScore5;
    if (value5 == SCORE_INIT_VAL) {
      value5 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value5);
    }
    chgSelf[key5] = value5;
  }
  if (item.EVAL_MONTH_6 != EVAL_MONTH_INIT_VAL) {
    const key6 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value6 = selfScore6;
    if (value6 == SCORE_INIT_VAL) {
      value6 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value6);
    }
    chgSelf[key6] = value6;
  }
  if (item.EVAL_MONTH_7 != EVAL_MONTH_INIT_VAL) {
    const key7 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value7 = selfScore7;
    if (value7 == SCORE_INIT_VAL) {
      value7 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value7);
    }
    chgSelf[key7] = value7;
  }
  if (item.EVAL_MONTH_8 != EVAL_MONTH_INIT_VAL) {
    const key8 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value8 = selfScore8;
    if (value8 == SCORE_INIT_VAL) {
      value8 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value8);
    }
    chgSelf[key8] = value8;
  }
  if (item.EVAL_MONTH_9 != EVAL_MONTH_INIT_VAL) {
    const key9 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value9 = selfScore9;
    if (value9 == SCORE_INIT_VAL) {
      value9 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value9);
    }
    chgSelf[key9] = value9;
  }
  if (item.EVAL_MONTH_10 != EVAL_MONTH_INIT_VAL) {
    const key10 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value10 = selfScore10;
    if (value10 == SCORE_INIT_VAL) {
      value10 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value10);
    }
    chgSelf[key10] = value10;
  }
  if (item.EVAL_MONTH_11 != EVAL_MONTH_INIT_VAL) {
    const key11 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value11 = selfScore11;
    if (value11 == SCORE_INIT_VAL) {
      value11 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value11);
    }
    chgSelf[key11] = value11;
  }
  if (item.EVAL_MONTH_12 != EVAL_MONTH_INIT_VAL) {
    const key12 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var value12 = selfScore12;
    if (value12 == SCORE_INIT_VAL) {
      value12 = '';
    } else {
      chgSelfTotal = chgSelfTotal + Number(value12);
    }
    chgSelf[key12] = value12;
  }

  const keyTotalSelf = 'CHG_SCORE_TOTAL';
  const valueTotalSelf = Number(chgSelfTotal);
  chgSelf[keyTotalSelf] = valueTotalSelf;

  itemsChgEmt.push(chgSelf);

  //----- 一次評価データ作成
  const keyKindFirst = 'EVAL_KIND_NAME';
  const valueKindFirst = '一次';
  chgFirst[keyKindFirst] = valueKindFirst;

  cnt = 1;
  if (item.EVAL_MONTH_1 != EVAL_MONTH_INIT_VAL) {
    const key1 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst1 = firstScore1;
    if (valueFirst1 == SCORE_INIT_VAL) {
      valueFirst1 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst1);
    }
    chgFirst[key1] = valueFirst1;
  }
  if (item.EVAL_MONTH_2 != EVAL_MONTH_INIT_VAL) {
    const key2 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst2 = firstScore2;
    if (valueFirst2 == SCORE_INIT_VAL) {
      valueFirst2 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst2);
    }
    chgFirst[key2] = valueFirst2;
  }
  if (item.EVAL_MONTH_3 != EVAL_MONTH_INIT_VAL) {
    const key3 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst3 = firstScore3;
    if (valueFirst3 == SCORE_INIT_VAL) {
      valueFirst3 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst3);
    }
    chgFirst[key3] = valueFirst3;
  }
  if (item.EVAL_MONTH_4 != EVAL_MONTH_INIT_VAL) {
    const key4 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst4 = firstScore4;
    if (valueFirst4 == SCORE_INIT_VAL) {
      valueFirst4 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst4);
    }
    chgFirst[key4] = valueFirst4;
  }
  if (item.EVAL_MONTH_5 != EVAL_MONTH_INIT_VAL) {
    const key5 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst5 = firstScore5;
    if (valueFirst5 == SCORE_INIT_VAL) {
      valueFirst5 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst5);
    }
    chgFirst[key5] = valueFirst5;
  }
  if (item.EVAL_MONTH_6 != EVAL_MONTH_INIT_VAL) {
    const key6 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst6 = firstScore6;
    if (valueFirst6 == SCORE_INIT_VAL) {
      valueFirst6 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst6);
    }
    chgFirst[key6] = valueFirst6;
  }
  if (item.EVAL_MONTH_7 != EVAL_MONTH_INIT_VAL) {
    const key7 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst7 = firstScore7;
    if (valueFirst7 == SCORE_INIT_VAL) {
      valueFirst7 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst7);
    }
    chgFirst[key7] = valueFirst7;
  }
  if (item.EVAL_MONTH_8 != EVAL_MONTH_INIT_VAL) {
    const key8 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst8 = firstScore8;
    if (valueFirst8 == SCORE_INIT_VAL) {
      valueFirst8 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst8);
    }
    chgFirst[key8] = valueFirst8;
  }
  if (item.EVAL_MONTH_9 != EVAL_MONTH_INIT_VAL) {
    const key9 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst9 = firstScore9;
    if (valueFirst9 == SCORE_INIT_VAL) {
      valueFirst9 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst9);
    }
    chgFirst[key9] = valueFirst9;
  }
  if (item.EVAL_MONTH_10 != EVAL_MONTH_INIT_VAL) {
    const key10 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst10 = firstScore10;
    if (valueFirst10 == SCORE_INIT_VAL) {
      valueFirst10 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst10);
    }
    chgFirst[key10] = valueFirst10;
  }
  if (item.EVAL_MONTH_11 != EVAL_MONTH_INIT_VAL) {
    const key11 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst11 = firstScore11;
    if (valueFirst11 == SCORE_INIT_VAL) {
      valueFirst11 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst11);
    }
    chgFirst[key11] = valueFirst11;
  }
  if (item.EVAL_MONTH_12 != EVAL_MONTH_INIT_VAL) {
    const key12 = 'CHG_SCORE_' + String(cnt);
    cnt = cnt + 1;
    var valueFirst12 = firstScore12;
    if (valueFirst12 == SCORE_INIT_VAL) {
      valueFirst12 = '';
    } else {
      chgFirstTotal = chgFirstTotal + Number(valueFirst12);
    }
    chgFirst[key12] = valueFirst12;
  }

  const keyTotalFirst = 'CHG_SCORE_TOTAL';
  const valueTotalFirst = Number(chgFirstTotal);
  chgFirst[keyTotalFirst] = valueTotalFirst;

  itemsChgEmt.push(chgFirst);

  return itemsChgEmt;
}

/******************************************************************************
 * 関数名 | makeActTotalScore(item)
 * 概要   | 行動目標の評価を合計する
 * 引数   | 行動目標評価1～12
 * 戻り値 | 行動目標評価合計値
 * 詳細   | 行動目標評価1～12を合計した値を返却する
 ******************************************************************************/
function makeActTotalScore(
  score1,
  score2,
  score3,
  score4,
  score5,
  score6,
  score7,
  score8,
  score9,
  score10,
  score11,
  score12,
  evalNum
) {
  var totalScore = 0;
  var calcCnt = 0;
  if (calcCnt < evalNum) {
    // 1カ月目
    totalScore = totalScore + convertInitScoreVal(score1);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 2カ月目
    totalScore = totalScore + convertInitScoreVal(score2);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 3カ月目
    totalScore = totalScore + convertInitScoreVal(score3);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 4カ月目
    totalScore = totalScore + convertInitScoreVal(score4);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 5カ月目
    totalScore = totalScore + convertInitScoreVal(score5);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 6カ月目
    totalScore = totalScore + convertInitScoreVal(score6);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 7カ月目
    totalScore = totalScore + convertInitScoreVal(score7);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 8カ月目
    totalScore = totalScore + convertInitScoreVal(score8);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 9カ月目
    totalScore = totalScore + convertInitScoreVal(score9);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 10カ月目
    totalScore = totalScore + convertInitScoreVal(score10);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 11カ月目
    totalScore = totalScore + convertInitScoreVal(score11);
    calcCnt++;
  }
  if (calcCnt < evalNum) {
    // 12カ月目
    totalScore = totalScore + convertInitScoreVal(score12);
    calcCnt++;
  }
  return totalScore;
}
