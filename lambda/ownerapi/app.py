import urllib.parse
import boto3
import botocore
import base64
import json
from chalice import Chalice, ChaliceViewError, BadRequestError, NotFoundError, ConflictError, UnprocessableEntityError
from chalicelib import Logger
from chalicelib import CommonUtil
from chalicelib import OwnerFacade

app = Chalice(app_name='ownerapi')

MSG_SESSION_ERR = 'Session information does not exist.'
MSG_NOT_FOUND = ' information does not exist.'

###### owner 組織情報取得リクエスト受付
@app.route('/Owner/organizations/{session_id}/{user_id}/{search_key}/{delete_organization_key}', methods=['GET'], cors=True)
def get_organizations(session_id, user_id, search_key, delete_organization_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = OwnerFacade.get_organizations_facade(search_key, delete_organization_key)
    
  except Exception as e:
    Logger.error("get_organizations", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### owner 組織情報取得(主キー)リクエスト受付
@app.route('/Owner/organization/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_organization(session_id, user_id, organization_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = OwnerFacade.get_organization_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### owner 組織情報登録リクエスト受付
@app.route('/Owner/organization', methods=['POST'], content_types=['application/json'], cors=True)
def entry_organization():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  # 組織キー存在チェック
  entry_flg = save_json['ENTRY_FLG']
  if entry_flg == True:
    chack_ret = OwnerFacade.check_exists_organizekey_facade(save_json['ORGANIZATION_KEY'])
    if chack_ret == False :
      raise ConflictError("Organization key already exists")
  
  # システムオペレーターログイン情報存在チェック
  if entry_flg == True:
    chack_ret = OwnerFacade.check_exists_sysoplogininfo_facade(save_json['LOGIN_ID'])
    if chack_ret == False :
      raise UnprocessableEntityError("Sysop loginid already exists")

  try:
    organization_dto = [{
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'ORGANIZATION_NAME': save_json['ORGANIZATION_NAME'],
        'INITIAL_PASSWORD': save_json['INITIAL_PASSWORD'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'COMMENT_MIN_STRING': save_json['COMMENT_MIN_STRING'],
        'START_OPERATING_DATE': save_json['START_OPERATING_DATE'],
        'END_OPERATING_DATE': save_json['END_OPERATING_DATE'],
        'EXPIRATION': save_json['EXPIRATION'],
        'USER_RANK_NAME_1': save_json['USER_RANK_NAME_1'],
        'USER_RANK_NAME_2': save_json['USER_RANK_NAME_2'],
        'USER_RANK_NAME_3': save_json['USER_RANK_NAME_3'],
        'USER_RANK_NAME_4': save_json['USER_RANK_NAME_4'],
        'USER_RANK_NAME_5': save_json['USER_RANK_NAME_5'],
        'SYMBOL_MARK_1': save_json['SYMBOL_MARK_1'],
        'SYMBOL_MARK_2': save_json['SYMBOL_MARK_2'],
        'SYMBOL_MARK_3': save_json['SYMBOL_MARK_3'],
        'SYMBOL_MARK_4': save_json['SYMBOL_MARK_4'],
        'SYMBOL_MARK_5': save_json['SYMBOL_MARK_5'],
        'SYMBOL_POINT_1': save_json['SYMBOL_POINT_1'],
        'SYMBOL_POINT_2': save_json['SYMBOL_POINT_2'],
        'SYMBOL_POINT_3': save_json['SYMBOL_POINT_3'],
        'SYMBOL_POINT_4': save_json['SYMBOL_POINT_4'],
        'SYMBOL_POINT_5': save_json['SYMBOL_POINT_5'],
        'SYMBOL_EXAMPLE_1': save_json['SYMBOL_EXAMPLE_1'],
        'SYMBOL_EXAMPLE_2': save_json['SYMBOL_EXAMPLE_2'],
        'SYMBOL_EXAMPLE_3': save_json['SYMBOL_EXAMPLE_3'],
        'SYMBOL_EXAMPLE_4': save_json['SYMBOL_EXAMPLE_4'],
        'SYMBOL_EXAMPLE_5': save_json['SYMBOL_EXAMPLE_5'],
        'SYMBOL_EXPIRATION_1': save_json['SYMBOL_EXPIRATION_1'],
        'SYMBOL_EXPIRATION_2': save_json['SYMBOL_EXPIRATION_2'],
        'SYMBOL_EXPIRATION_3': save_json['SYMBOL_EXPIRATION_3'],
        'SYMBOL_EXPIRATION_4': save_json['SYMBOL_EXPIRATION_4'],
        'SYMBOL_EXPIRATION_5': save_json['SYMBOL_EXPIRATION_5'],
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
        'USER_MAKE_STATUS': save_json['USER_MAKE_STATUS'],
        'GOAL_MAKE_STATUS': save_json['GOAL_MAKE_STATUS'],
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    user_dto = [{
        'USER_ID': save_json['USER_ID'],
        'LOGIN_ID': save_json['LOGIN_ID'],
        'PASSWORD': save_json['PASSWORD'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'DEPARTMENT_KEY': CommonUtil.EMPTY_STRING,
        'DEPARTMENT_NAME': CommonUtil.EMPTY_STRING,
        'USER_FAMILY_NAME': "システム",
        'USER_FAMILY_NAME_FURIGANA': "システム",
        'USER_FIRST_NAME': "管理者",
        'USER_FIRST_NAME_FURIGANA': "カンリシャ",
        'USER_NAME': "システム管理者",
        'USER_NAME_FURIGANA': "システムカンリシャ",
        'USER_RANK': CommonUtil.USER_RANK_SYSOP,
        'POSITION_ID': "000",
        'POSITION_NAME': "管理者",
        'SHOW_TITLE': "<span class='text--primary'>システム管理者</span> ",
        'USER_AVATER': "",
        'START_WORKING_AT': save_json['START_OPERATING_DATE'],
        'END_WORKING_AT': save_json['END_OPERATING_DATE'],
        'EXPIRATION': 1, #使用中
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT'],
    }]

    OwnerFacade.entry_organization_facade(organization_dto, user_dto)
      
  except Exception as e:
    Logger.error("entry_organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### owner 組織情報削除リクエスト受付
@app.route('/Owner/organization/{session_id}/{user_id}/{organization_key}', methods=['DELETE'], cors=True)
def delete_organization(session_id, user_id, organization_key):
  
  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    OwnerFacade.delete_organization_facade(organization_key)
      
  except Exception as e:
    Logger.error("delete_organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### owner 一括削除用組織情報取得リクエスト受付
@app.route('/Owner/BulkDelete/organizations', methods=['POST'], content_types=['application/json'], cors=True)
def bulk_delete_organizations():
  data = []

  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    #引数
    input_event = {
      "ORGANIZATION_KEY": save_json['ORGANIZATION_KEY'],
      "BUCKET_NAME": CommonUtil.S3_BUCKET_NAME,
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-delete-organization',
        InvocationType='Event',
        Payload=Payload
    )
    
  except Exception as e:
    Logger.error("bulk_delete_organizations", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### owner 一括登録用組織情報取得リクエスト受付
@app.route('/Owner/BulkEntry/organizations', methods=['POST'], content_types=['application/json'], cors=True)
def bulk_entry_organizations():
  data = []

  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    #引数
    input_event = {
      "ORGANIZATION_KEY": save_json['ORGANIZATION_KEY'],
      "USER_JSON": save_json['USER_JSON'],
      "GRADE_JSON": save_json['GRADE_JSON'],
      "DEPARTMENT_JSON": save_json['DEPARTMENT_JSON'],
      "POSITION_JSON": save_json['POSITION_JSON'],
      "BUCKET_NAME": CommonUtil.S3_BUCKET_NAME,
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-entry-organization',
        InvocationType='Event',
        Payload=Payload
    )
    
  except Exception as e:
    Logger.error("bulk_entry_organizations", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data



###### owner 一括登録用組織情報取得リクエスト受付
@app.route('/Owner/BulkEntry/organizations/{session_id}/{user_id}', methods=['GET'], cors=True)
def get_bulkentry_organizations(session_id, user_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = OwnerFacade.get_bulkentry_organizations_facade()
    
  except Exception as e:
    Logger.error("get_bulkentry_organizations", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### owner 一括登録用役職情報登録リクエスト受付
@app.route('/Owner/BulkEntry/organizations/position', methods=['POST'], content_types=['application/json'], cors=True)
def blukentry_position():

  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    #役職情報一括登録
    organization_key = save_json['ORGANIZATION_KEY'];
    OwnerFacade.blukentry_position_facade(organization_key, save_json['POSITION_JSON'])
  except Exception as e:
    Logger.error("blukentry_position", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### owner 一括登録用ユーザ情報登録リクエスト受付
@app.route('/Owner/BulkEntry/organizations/user', methods=['POST'], content_types=['application/json'], cors=True)
def blukentry_position():

  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    #役職情報一括登録
    organization_key = save_json['ORGANIZATION_KEY'];
    OwnerFacade.blukentry_user_facade(organization_key, save_json['USER_JSON'])
  except Exception as e:
    Logger.error("blukentry_position", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### owner システムオペレーターユーザ情報取得リクエスト受付
@app.route('/Owner/sysop/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_sysop(session_id, user_id, organization_key):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = OwnerFacade.get_sysop_facade(organization_key)
    count = len(data)
    
  except Exception as e:
    Logger.error("get_sysop", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))
  
  if count == 0:
    Logger.warn("get_sysop", " organization_key:" + organization_key + MSG_NOT_FOUND)
    raise NotFoundError("sysop" + MSG_NOT_FOUND)

  return data

###### owner システムオーナーユーザ情報取得リクエスト受付
@app.route('/Owner/owner/{session_id}/{user_id}/{organization_key}/{login_id}/{password}', methods=['GET'], cors=True)
def get_owner(session_id, user_id, organization_key, login_id, password):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = OwnerFacade.get_owner_facade(organization_key)
  except Exception as e:
    Logger.error("get_owner", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))
  
  return data

###### owner システムオーナーユーザ情報更新リクエスト受付
@app.route('/Owner/owner/{session_id}/{user_id}/{organization_key}/{login_id}/{password}', methods=['PUT'], cors=True)
def update_sysop(session_id, user_id, organization_key, login_id, password):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)
  
  # システムオーナーログイン情報存在チェック
  chack_ret = OwnerFacade.check_exists_ownerlogininfo_facade(organization_key + login_id)
  if chack_ret == False :
    raise UnprocessableEntityError("Owner loginid already exists")

  try:    
    OwnerFacade.update_owner_facade(user_id, organization_key + login_id, password)
  except Exception as e:
    Logger.error("update_sysop", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))
  
  return


