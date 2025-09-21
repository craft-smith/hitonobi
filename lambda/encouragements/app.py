import urllib.parse
import boto3
import botocore
import base64
from chalice import Chalice, ChaliceViewError, BadRequestError, NotFoundError, UnauthorizedError
from chalicelib import EncouragementFacade
from chalicelib import Logger
from chalicelib import CommonUtil

app = Chalice(app_name='encouragements')

MSG_SESSION_ERR = 'Session information does not exist.'
MSG_NOT_FOUND = ' information does not exist.'

###### オンボーディングリクエスト受付
@app.route('/onboarding/{session_id}', methods=['GET'], cors=True)
def get_onboarding(session_id):
  data = []
  try:
    data = EncouragementFacade.get_onboarding_facade(session_id)
    
  except Exception as e:
    Logger.error("get_onboarding", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError('ChaliceViewError')

  return data

###### オンボーディング更新受付
@app.route('/onboarding', methods=['POST'], content_types=['application/json'], cors=True)
def entry_onboarding():
  data = []
  
  try:
    save_json = app.current_request.json_body
    session_id = save_json['SESSION_ID']

    data = EncouragementFacade.entry_onboarding_facade(session_id)

  except Exception as e:
    Logger.error("entry_onboarding", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### セッション存在チェックリクエスト受付
@app.route('/session/{session_id}', methods=['GET'], cors=True)
def get_session(session_id):
  data = []
  try:
    data = EncouragementFacade.get_session_facade(session_id)
    count = len(data)
    
  except Exception as e:
    Logger.error("get_session", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise UnauthorizedError(str(e.args))
  
  if count == 0:
    raise UnauthorizedError("Session ID does not exist")

  return data

###### ログイン認証リクエスト受付
@app.route('/login', methods=['POST'], content_types=['application/json'], cors=True)
def login_auth():
  data = []
  
  try:
    save_json = app.current_request.json_body
    login_id = save_json['LOGIN_ID']
    password = save_json['PASSWORD']
    organaization_key = save_json['ORGANIZATION_KEY']
    
    #Facadeからユーザ情報を取得し、セッションIDを登録し、両者をクライアントに返却
    data = EncouragementFacade.login_auth_facade(login_id, password, organaization_key)

  except Exception as e:
    Logger.error("login_auth", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### プラスの氣取得(ユーザ自身)リクエスト受付
@app.route('/Encouragements/myselfComments/{session_id}/{user_id}/{send_time_from}/{send_time_to}/{search_kind}', methods=['GET'], cors=True)
def get_myself_comments(session_id, user_id, send_time_from, send_time_to, search_kind):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    data = EncouragementFacade.get_myself_comments_facade(user_id, send_time_from, send_time_to, search_kind)
    
  except Exception as e:
    Logger.error("get_myself_comments", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError('ChaliceViewError')

  return data

###### プラスの氣取得リクエスト受付
@app.route('/Encouragements/comments/{session_id}/{user_id}/{organization_key}/{send_time_from}/{send_time_to}/{search_kind}/{search_key}', methods=['GET'], cors=True)
def get_comments(session_id, user_id, organization_key, send_time_from, send_time_to, search_kind, search_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    data = EncouragementFacade.get_comments_facade(organization_key, send_time_from, send_time_to, search_kind, search_key)
    
  except Exception as e:
    Logger.error("get_comments", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError('ChaliceViewError')

  return data

###### プラスの氣送信リクエスト受付
@app.route('/Encouragements/comment', methods=['POST'], content_types=['application/json'], cors=True)
def send_comment():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SEND_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    encouragements_dto = [{
        'SEND_KEY': save_json['SEND_KEY'],
        'SEND_TIME': save_json['SEND_TIME'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'SEND_USER_ID': save_json['SEND_USER_ID'],
        'SEND_USER_NAME': save_json['SEND_USER_NAME'],
        'SEND_USER_NAME_FURIGANA': save_json['SEND_USER_NAME_FURIGANA'],
        'SEND_USER_POSITION': save_json['SEND_USER_POSITION'],
        'SEND_USER_AVATER': save_json['SEND_USER_AVATER'],
        'SEND_START_WORKING_AT': save_json['SEND_START_WORKING_AT'],
        'SEND_USER_DEPARTMENT_KEY': save_json['SEND_USER_DEPARTMENT_KEY'],
        'SEND_USER_DEPARTMENT_NAME': save_json['SEND_USER_DEPARTMENT_NAME'],
        'TO_USER_ID': save_json['TO_USER_ID'],
        'TO_USER_NAME': save_json['TO_USER_NAME'],
        'TO_USER_NAME_FURIGANA': save_json['TO_USER_NAME_FURIGANA'],
        'TO_USER_POSITION': save_json['TO_USER_POSITION'],
        'TO_USER_AVATER': save_json['TO_USER_AVATER'],
        'TO_START_WORKING_AT': save_json['TO_START_WORKING_AT'],
        'TO_USER_DEPARTMENT_KEY': save_json['TO_USER_DEPARTMENT_KEY'],
        'TO_USER_DEPARTMENT_NAME': save_json['TO_USER_DEPARTMENT_NAME'],
        'SEND_COMMENT': save_json['SEND_COMMENT'],
        'NICE_COUNT': save_json['NICE_COUNT'],
        'REPLY_FLG': save_json['REPLY_FLG'],
        'SHOW_TITLE': save_json['SHOW_TITLE'],
        'SHOW_SUBTITLE': save_json['SHOW_SUBTITLE'],
        'SHOW_SEND_TIME': save_json['SHOW_SEND_TIME']
    }]

    EncouragementFacade.entry_send_comment_facade(encouragements_dto)
      
  except Exception as e:
    Logger.error("send_comment", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### プラスの氣削除リクエスト受付
@app.route('/Encouragements/comment/{session_id}/{user_id}/{send_key}', methods=['DELETE'], content_types=['application/json'], cors=True)
def delete_comment(session_id, user_id, send_key):
  
  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EncouragementFacade.delete_send_comment_facade(send_key)
  except Exception as e:
    Logger.error("delete_comment", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### プラスの氣受信ランキングリクエスト受付
@app.route('/Encouragements/RecieveRanking/{session_id}/{user_id}/{organization_key}/{send_time_from}/{send_time_to}', methods=['GET'], cors=True)
def get_recieve_ranking(session_id, user_id, organization_key, send_time_from, send_time_to):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    data = EncouragementFacade.get_recieve_ranking_facade(organization_key, send_time_from, send_time_to)
    
  except Exception as e:
    Logger.error("get_recieve_ranking", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError('ChaliceViewError')

  return data

###### プラスの氣件数取得リクエスト受付
@app.route('/Encouragements/CommentSearchNum/{session_id}/{user_id}/{organization_key}/{send_time_from}/{send_time_to}', methods=['GET'], cors=True)
def get_comment_search_num(session_id, user_id, organization_key, send_time_from, send_time_to):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    data = EncouragementFacade.get_comment_search_num_facade(organization_key, send_time_from, send_time_to)
    
  except Exception as e:
    Logger.error("get_comment_search_num", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError('ChaliceViewError')

  return data

###### プラスの氣送信ランキングリクエスト受付
@app.route('/Encouragements/SendRanking/{session_id}/{user_id}/{organization_key}/{send_time_from}/{send_time_to}', methods=['GET'], cors=True)
def get_send_ranking_facade(session_id, user_id, organization_key, send_time_from, send_time_to):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    data = EncouragementFacade.get_send_ranking_facade(organization_key, send_time_from, send_time_to)
    
  except Exception as e:
    Logger.error("get_send_ranking_facade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError('ChaliceViewError')

  return data

###### いいね送信リクエスト受付
@app.route('/Encouragements/sendNice', methods=['POST'], content_types=['application/json'], cors=True)
def send_nice():
  data = []
  count = 0

  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['NICE_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    nice_dto = [{
        'SEND_KEY': save_json['SEND_KEY'],
        'NICE_TIME': save_json['NICE_TIME'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'NICE_USER_ID': save_json['NICE_USER_ID'],
        'NICE_USER_NAME': save_json['NICE_USER_NAME'],
        'NICE_USER_NAME_FURIGANA': save_json['NICE_USER_NAME_FURIGANA'],
        'NICE_USER_POSITION': save_json['NICE_USER_POSITION'],
        'NICE_USER_AVATER': save_json['NICE_USER_AVATER'],
        'NICE_START_WORKING_AT': save_json['NICE_START_WORKING_AT']
    }]

    data = EncouragementFacade.entry_send_nice_facade(nice_dto)

  except Exception as e:
    Logger.error("send_nice", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### いいね取得リクエスト受付
@app.route('/Encouragements/getNice/{session_id}/{user_id}/{send_key}', methods=['GET'], cors=True)
def get_nice(session_id, user_id, send_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    data = EncouragementFacade.get_nice_facade(send_key)
    
  except Exception as e:
    Logger.error("get_nice", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError('ChaliceViewError')

  return data

###### 画像アップロードリクエスト受付
@app.route('/Encouragements/thubnail', methods=['POST'], content_types=['application/json'], cors=True)
def entry_thubnail():

  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)
  
  try:
    user_avater_name = save_json['USER_AVATER_NAME']
    user_avater_image = save_json['USER_AVATER_IMAGE']
    
    EncouragementFacade.entry_thubnail_facade(user_avater_name, user_avater_image)
    
  except Exception as e:
    Logger.error("entry_thubnail", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### パスワード変更リクエスト受付
@app.route('/Encouragements/password', methods=['POST'], content_types=['application/json'], cors=True)
def password_change():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    password = save_json['PASSWORD']
    EncouragementFacade.password_change_facade(user_id, password)

  except Exception as e:
    Logger.error("password_change", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### プラスの氣送信メンバー取得リクエスト受付
@app.route('/Encouragements/members/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_members(session_id, user_id, organization_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EncouragementFacade.get_members_facade(user_id, organization_key)
    
  except Exception as e:
    Logger.error("get_members", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 管理 ユーザ情報取得リクエスト受付
@app.route('/Encouragements/manage/members/{session_id}/{user_id}/{organization_key}/{userNameSearch}/{departmentSearch}', methods=['GET'], cors=True)
def get_manage_members(session_id, user_id, organization_key, userNameSearch, departmentSearch):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EncouragementFacade.get_manage_members_facade(user_id, organization_key, userNameSearch, departmentSearch)
    
  except Exception as e:
    Logger.error("get_manage_members", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 管理 ユーザ情報登録リクエスト受付
@app.route('/Encouragements/manage/member/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_member():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  # ログインID存在チェック
  entry_flg = save_json['ENTRY_FLG']
  if entry_flg == True:
    chack_ret = EncouragementFacade.check_manage_member_facade(save_json['LOGIN_ID'], save_json['ORGANIZATION_KEY'])
    if chack_ret == False :
      raise NotFoundError("Login ID already exists")

  try:
    user_dto = [{
        'USER_ID': save_json['USER_ID'],
        'LOGIN_ID': save_json['LOGIN_ID'],
        'PASSWORD': save_json['PASSWORD'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'DEPARTMENT_KEY': save_json['DEPARTMENT_KEY'],
        'DEPARTMENT_NAME': save_json['DEPARTMENT_NAME'],
        'USER_FAMILY_NAME': save_json['USER_FAMILY_NAME'],
        'USER_FAMILY_NAME_FURIGANA': save_json['USER_FAMILY_NAME_FURIGANA'],
        'USER_FIRST_NAME': save_json['USER_FIRST_NAME'],
        'USER_FIRST_NAME_FURIGANA': save_json['USER_FIRST_NAME_FURIGANA'],
        'USER_NAME': save_json['USER_NAME'],
        'USER_NAME_FURIGANA': save_json['USER_NAME_FURIGANA'],
        'USER_RANK': save_json['USER_RANK'],
        'POSITION_ID': save_json['POSITION_ID'],
        'POSITION_NAME': save_json['POSITION_NAME'],
        'SHOW_TITLE': save_json['SHOW_TITLE'],
        'USER_AVATER': save_json['USER_AVATER'],
        'START_WORKING_AT': save_json['START_WORKING_AT'],
        'END_WORKING_AT': save_json['END_WORKING_AT'],
        'EXPIRATION': save_json['EXPIRATION'],
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT'],

        'USER_AVATER_IMAGE': save_json['USER_AVATER_IMAGE']
    }]

    EncouragementFacade.entry_manage_member_facade(user_dto)
      
  except Exception as e:
    Logger.error("entry_manage_member", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 管理 ユーザ情報削除リクエスト受付
@app.route('/Encouragements/manage/member/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_member():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EncouragementFacade.delete_manage_member_facade(save_json['USER_ID'])
      
  except Exception as e:
    Logger.error("delete_manage_member", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 組織情報取得リクエスト受付
@app.route('/Encouragements/manage/organization/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manage_organization(session_id, user_id, organization_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EncouragementFacade.get_manage_organization_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 組織情報登録リクエスト受付
@app.route('/Encouragements/manage/organization/edit', methods=['POST'], content_types=['application/json'], cors=True)
def edit_manage_organization():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    organization_dto = [{
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'ORGANIZATION_NAME': save_json['ORGANIZATION_NAME'],
        'INITIAL_PASSWORD': save_json['INITIAL_PASSWORD'],
        'COMMENT_MIN_STRING': save_json['COMMENT_MIN_STRING'],
        'START_OPERATING_DATE': save_json['START_OPERATING_DATE'],
        'END_OPERATING_DATE': save_json['END_OPERATING_DATE'],
        'EXPIRATION': save_json['EXPIRATION'],
        
        'USER_RANK_NAME_1': save_json['USER_RANK_NAME_1'],
        'USER_RANK_NAME_2': save_json['USER_RANK_NAME_2'],
        'USER_RANK_NAME_3': save_json['USER_RANK_NAME_3'],
        'USER_RANK_NAME_4': save_json['USER_RANK_NAME_4'],
        'USER_RANK_NAME_5': save_json['USER_RANK_NAME_5'],
        'TOTAL_GOAL_TITLE_1': save_json['TOTAL_GOAL_TITLE_1'],
        'TOTAL_GOAL_TITLE_2': save_json['TOTAL_GOAL_TITLE_2'],
        'TOTAL_GOAL_TITLE_3': save_json['TOTAL_GOAL_TITLE_3'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'TOTAL_TARGET_TITLE': save_json['TOTAL_TARGET_TITLE'],
        'COMMENT_TITLE': save_json['COMMENT_TITLE'],
        'LAST_CONFIRM_TITLE': save_json['LAST_CONFIRM_TITLE'],
        'TASK_SELF_TITLE_1': save_json['TASK_SELF_TITLE_1'],
        'TASK_SELF_TITLE_2': save_json['TASK_SELF_TITLE_2'],
        'TASK_SELF_TITLE_3': save_json['TASK_SELF_TITLE_3'],
        'TASK_MANAGE_TITLE_1': save_json['TASK_MANAGE_TITLE_1'],
        'TASK_MANAGE_TITLE_2': save_json['TASK_MANAGE_TITLE_2'],
        'TASK_MANAGE_TITLE_3': save_json['TASK_MANAGE_TITLE_3'],
        
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EncouragementFacade.edit_manage_organization_facade(organization_dto)
      
  except Exception as e:
    Logger.error("edit_manage_organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 部署情報取得リクエスト受付
@app.route('/Encouragements/manage/department/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manage_department(session_id, user_id, organization_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EncouragementFacade.get_manage_department_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_department", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 部署情報取得リクエスト受付（主キー）
@app.route('/Encouragements/manage/department/primary/{session_id}/{user_id}/{department_key}', methods=['GET'], cors=True)
def get_manage_department_primary(session_id, user_id, department_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EncouragementFacade.get_manage_department_primary_facade(department_key)
    
  except Exception as e:
    Logger.error("get_manage_department_primary", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 部署情報登録リクエスト受付
@app.route('/Encouragements/manage/department/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_department():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    department_dto = [{
        'DEPARTMENT_KEY': save_json['DEPARTMENT_KEY'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'DEPARTMENT_NAME': save_json['DEPARTMENT_NAME'],
        'DEPARTMENT_NAME_FURIGANA': save_json['DEPARTMENT_NAME_FURIGANA'],
        'SHOW_ORDER': save_json['SHOW_ORDER'],
        'EXPIRATION': save_json['EXPIRATION'],
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EncouragementFacade.entry_manage_department_facade(department_dto)
      
  except Exception as e:
    Logger.error("entry_manage_department", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 部署情報削除リクエスト受付
@app.route('/Encouragements/manage/department/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_department():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EncouragementFacade.delete_manage_department_facade(save_json['DEPARTMENT_KEY'])
      
  except Exception as e:
    Logger.error("delete_manage_department", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return


###### 基本設定 役職情報取得リクエスト受付
@app.route('/Encouragements/manage/position/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manage_position(session_id, user_id, organization_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EncouragementFacade.get_manage_position_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_position", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 役職情報登録リクエスト受付
@app.route('/Encouragements/manage/position/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_position():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    position_dto = [{
        'POSITION_ID': save_json['POSITION_ID'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'POSITION_NAME': save_json['POSITION_NAME'],
        'POSITION_NAME_FURIGANA': save_json['POSITION_NAME_FURIGANA'],
        'SHOW_ORDER': save_json['SHOW_ORDER'],
        'EXPIRATION': save_json['EXPIRATION'],
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EncouragementFacade.entry_manage_position_facade(position_dto)
      
  except Exception as e:
    Logger.error("entry_manage_position", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 役職情報削除リクエスト受付
@app.route('/Encouragements/manage/position/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_position():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EncouragementFacade.delete_manage_position_facade(save_json['POSITION_ID'])
      
  except Exception as e:
    Logger.error("delete_manage_position", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return


# The view function above will return {"hello": "world"}
# whenever you make an HTTP GET request to '/'.
#
# Here are a few more examples:
#
# @app.route('/hello/{name}')
# def hello_name(name):
#    # '/hello/james' -> {"hello": "james"}
#    return {'hello': name}
#
# @app.route('/users', methods=['POST'])
# def create_user():
#     # This is the JSON body the user sent in their POST request.
#     user_as_json = app.current_request.json_body
#     # We'll echo the json body back to the user in a 'user' key.
#     return {'user': user_as_json}
#
# See the README documentation for more examples.
#
