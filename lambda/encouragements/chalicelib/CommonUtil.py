from chalicelib import SessionDataAccess

#---本番環境
S3_BUCKET_NAME = 'www.mrating-workid.com'
S3_END_POINT = 'https://www.mrating-workid.com'
#---開発環境
#S3_BUCKET_NAME = 'www.meritrating.craftsmith.com'
#S3_END_POINT = 'http://www.meritrating.craftsmith.com.s3-website-ap-northeast-1.amazonaws.com'

AVATER_DIRECTORY = '/avater/'
EMPTY_STRING = 'EMPTY'
PURASUNOKI_MAX_NUM = 2000
PURASUNOKI_MYSELF_MAX_NUM = 200
PURASUNOKI_SEARCH_SEND = '0'
PURASUNOKI_SEARCH_RECV = '1'
PURASUNOKI_SEARCH_REPLY = '2'

PURASUNOKI_SEARCH_ALL = '9'
REPLY_FLG_ON = '1'
REPLY_FLG_OFF = '0'

EXPIRATION_START_USE = '0'
EXPIRATION_IN_USE = '1'

USER_RANK_OWNER = 'owner'
USER_RANK_TOP = 'TOP'
USER_RANK_M = 'M'
USER_RANK_S = 'S'
USER_RANK_J = 'J'
USER_RANK_E = 'E'
USER_RANK_SYSOP = 'sysop'

USER_RANK_TOP_STR = 'Top'
USER_RANK_M_STR = 'Manager'
USER_RANK_S_STR = 'Senior'
USER_RANK_J_STR = 'Junior'
USER_RANK_E_STR = 'Entry'

VALID_FLAG_ON = '1'
VALID_FLAG_OFF = '0'

'''******************************************************************************
 * 関数名 | check_session_id(user_id, session_id) 
 * 概要   | セッションIDチェック関数
 * 引数   | user_id : ログインユーザID、session_id：セッションID
 * 戻り値 | true：正常なセッションID、false：異常なセッションID
 * 詳細   | ユーザIDに紐づくセッションセッションIDを比較し、一致しない場合は異常(false)を返却 
 ******************************************************************************'''
def check_session_id(user_id, session_id):
  ret = False
  count = 0

  #セッション情報取得
  session = SessionDataAccess.get_session(user_id)
  count = len(session)

  if count > 0:
    #セッション情報を取得できた場合、セッションIDを比較
    if session_id == session[0]['SESSION_ID']:
      ret = True
    
  return ret