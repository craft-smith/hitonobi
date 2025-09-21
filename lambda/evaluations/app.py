import urllib.parse
import boto3
import botocore
import json
from chalice import Chalice, ChaliceViewError, BadRequestError, NotFoundError, UnauthorizedError
from chalicelib import EvaluationsFacade
from chalicelib import Logger
from chalicelib import CommonUtil
from chalicelib import UserDataAccess
from chalicelib import OrganizationDataAccess

app = Chalice(app_name='evaluations')

MSG_SESSION_ERR = 'Session information does not exist.'
MSG_NOT_FOUND = ' information does not exist.'

###### 基本設定 等級情報取得リクエスト受付
@app.route('/Evaluations/manages/grade/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manage_grade(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_grade_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_grade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 等級情報登録リクエスト受付
@app.route('/Evaluations/manages/grade/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_grade():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    grade_dto = [{
        'GRADE_ID': save_json['GRADE_ID'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'GRADE_NAME': save_json['GRADE_NAME'],
        'USER_RANK': save_json['USER_RANK'],
        'SHOW_ORDER': save_json['SHOW_ORDER'],
        'EXPIRATION': save_json['EXPIRATION'],
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EvaluationsFacade.entry_manage_grade_facade(grade_dto)
      
  except Exception as e:
    Logger.error("entry_manage_grade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 等級情報削除リクエスト受付
@app.route('/Evaluations/manages/grade/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_grade():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.delete_manage_grade_facade(save_json['GRADE_ID'])
      
  except Exception as e:
    Logger.error("delete_manage_grade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 評価記号取得リクエスト受付
@app.route('/Evaluations/manages/symbol/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manages_symbol(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manages_symbol_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 評価記号編集リクエスト受付
@app.route('/Evaluations/manages/symbol/edit', methods=['POST'], content_types=['application/json'], cors=True)
def edit_manages_symbol():
  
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
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EvaluationsFacade.edit_manages_symbol_facade(organization_dto)
      
  except Exception as e:
    Logger.error("edit_manage_organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 行動要素情報取得リクエスト受付
@app.route('/Evaluations/manages/action/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manage_action(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_action_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_action", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 行動要素情報登録リクエスト受付
@app.route('/Evaluations/manages/action/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_action():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    action_dto = [{
        'ACT_EMT_ID': save_json['ACT_EMT_ID'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'ACT_EMT_NAME': save_json['ACT_EMT_NAME'],
        'SHOW_ORDER': save_json['SHOW_ORDER'],
        'EXPIRATION': save_json['EXPIRATION'],
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EvaluationsFacade.entry_manage_action_facade(action_dto)
      
  except Exception as e:
    Logger.error("entry_manage_action", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 行動要素情報削除リクエスト受付
@app.route('/Evaluations/manages/action/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_action():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.delete_manage_action_facade(save_json['ACT_EMT_ID'])
      
  except Exception as e:
    Logger.error("delete_manage_action", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 ユーザ等級情報取得リクエスト受付
@app.route('/Evaluations/manages/organization/usergrade/{session_id}/{user_id}/{organization_key}/{grade_id}', methods=['GET'], cors=True)
def get_manage_organization_usergrade(session_id, user_id, organization_key, grade_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_organization_usergrade_facade(organization_key, grade_id)
    
  except Exception as e:
    Logger.error("get_manage_organization_usergrade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 ランク設定情報取得リクエスト受付
@app.route('/Evaluations/manages/rank/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manage_rank(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_rank_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_rank", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 基本設定 ランク設定情報登録リクエスト受付
@app.route('/Evaluations/manages/rank/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_rank():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    rank_dto = [{
        'RANK_SETTING_ID': save_json['RANK_SETTING_ID'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'RANK_SETTING_NAME': save_json['RANK_SETTING_NAME'],
        'RANK_SCORE_START': save_json['RANK_SCORE_START'],
        'RANK_SCORE_END': save_json['RANK_SCORE_END'],
        'SHOW_ORDER': save_json['SHOW_ORDER'],
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EvaluationsFacade.entry_manage_rank_facade(rank_dto)
      
  except Exception as e:
    Logger.error("entry_manage_rank", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 基本設定 ランク設定情報削除リクエスト受付
@app.route('/Evaluations/manages/rank/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_rank():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.delete_manage_rank_facade(save_json['RANK_SETTING_ID'])
      
  except Exception as e:
    Logger.error("delete_manage_rank", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ管理 ユーザ等級情報取得リクエスト受付
@app.route('/Evaluations/manages/usergrade/{session_id}/{user_id}/{organization_key}/{staff_id}', methods=['GET'], cors=True)
def get_manage_usergrade(session_id, user_id, organization_key, staff_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_usergrade_facade(organization_key, staff_id)
    
  except Exception as e:
    Logger.error("get_manage_usergrade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### スタッフ管理 ユーザ等級情報登録リクエスト受付
@app.route('/Evaluations/manages/usergrade/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_usergrade():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    usergrade_dto = [{
        'USER_ID': save_json['USER_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'GRADE_JOIN_DATE': save_json['GRADE_JOIN_DATE'],
        'GRADE_LEAVE_DATE': save_json['GRADE_LEAVE_DATE'],
        'GRADE_VALID_FLG': save_json['GRADE_VALID_FLG'],
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EvaluationsFacade.entry_manage_usergrade_facade(usergrade_dto)
      
  except Exception as e:
    Logger.error("entry_manage_usergrade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ管理 ユーザ等級情報削除リクエスト受付
@app.route('/Evaluations/manages/usergrade/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_usergrade():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.delete_manage_usergrade_facade(save_json['USER_ID'], save_json['GRADE_ID'])
      
  except Exception as e:
    Logger.error("delete_manage_usergrade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度設定 年度情報取得リクエスト受付
@app.route('/Evaluations/manages/period/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manage_period(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_period_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度設定 年度情報(完了済み)取得リクエスト受付
@app.route('/Evaluations/manages/period/final/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manage_period_final(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_period_final_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manage_period_final", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度設定 年度情報取得リクエスト(パーティションキー)受付
@app.route('/Evaluations/manages/period/primary/{session_id}/{user_id}/{period_id}', methods=['GET'], cors=True)
def get_manage_period_primary(session_id, user_id, period_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_period_primary_facade(period_id)
    
  except Exception as e:
    Logger.error("get_manage_period_primary", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度設定 評価情報取得リクエスト受付
@app.route('/Evaluations/manages/period/evaluation/{session_id}/{user_id}/{period_id}', methods=['GET'], cors=True)
def get_manage_period_evaluation(session_id, user_id, period_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_period_evaluation_facade(period_id)
    
  except Exception as e:
    Logger.error("get_manage_period_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度設定 年度情報登録リクエスト受付
@app.route('/Evaluations/manages/period/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_period():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    period_dto = [{
        'PERIOD_ID': save_json['PERIOD_ID'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'PERIOD_NAME': save_json['PERIOD_NAME'],
        'PERIOD_START_DATE': save_json['PERIOD_START_DATE'],
        'PERIOD_END_DATE': save_json['PERIOD_END_DATE'],
        'GOAL_INTERVAL': save_json['GOAL_INTERVAL'],
        'PERIOD_STATUS': save_json['PERIOD_STATUS'],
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
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    EvaluationsFacade.entry_manage_period_facade(period_dto)
      
  except Exception as e:
    Logger.error("entry_manage_period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項設定 評価開始リクエスト受付
@app.route('/Evaluations/manages/period/start', methods=['POST'], content_types=['application/json'], cors=True)
def start_period():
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
      "PERIOD_ID": save_json['PERIOD_ID'],
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-start-evaluation',
        InvocationType='Event',
        Payload=Payload
    )
      
  except Exception as e:
    Logger.error("start_period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項設定 評価終了リクエスト受付
@app.route('/Evaluations/manages/period/end', methods=['POST'], content_types=['application/json'], cors=True)
def end_period():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.end_period_facade(save_json['PERIOD_ID'], save_json['PERIOD_STATUS'], save_json['UPDATED_AT'])
    
    #引数
    input_event = {
      "PERIOD_ID": save_json['PERIOD_ID'],
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-delete-todo',
        InvocationType='Event',
        Payload=Payload
    )
      
  except Exception as e:
    Logger.error("end_period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項設定 評価差戻リクエスト受付
@app.route('/Evaluations/manages/period/sendback', methods=['POST'], content_types=['application/json'], cors=True)
def sendback_period():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.sendback_period_facade(save_json['PERIOD_ID'], save_json['PERIOD_STATUS'], save_json['UPDATED_AT'])
      
  except Exception as e:
    Logger.error("sendback_period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度設定 年度情報削除リクエスト受付
@app.route('/Evaluations/manages/period/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_period():
  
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
      "PERIOD_ID": save_json['PERIOD_ID'],
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-delete-period',
        InvocationType='Event',
        Payload=Payload
    )
    
    EvaluationsFacade.delete_manage_period_facade(save_json['PERIOD_ID'], save_json['PERIOD_STATUS'])
      
  except Exception as e:
    Logger.error("delete_manage_period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度設定 目標情報登録リクエスト受付
@app.route('/Evaluations/manages/goal/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_manage_goal():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    hasUserRank = False
    user_data = UserDataAccess.get_user_department_index(save_json['DEPARTMENT_KEY'])
    for user_row in user_data:
      if user_row["USER_RANK"] == save_json['USER_RANK']:
        hasUserRank = True
        break
      
    #該当部署に該当ユーザランクのデータが存在しない場合は処理終了
    if hasUserRank == False:
      return data

    goal_entry_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'PERIOD_ID': save_json['PERIOD_ID'],
        'PERIOD_NAME': save_json['PERIOD_NAME'],
        'DEPARTMENT_KEY': save_json['DEPARTMENT_KEY'],
        'DEPARTMENT_NAME': save_json['DEPARTMENT_NAME'],
        'USER_RANK': save_json['USER_RANK'],
        'GOAL_STATUS': save_json['GOAL_STATUS'],
        
        'TOTAL_GOAL_TITLE_1': save_json['TOTAL_GOAL_TITLE_1'],
        'TOTAL_GOAL_TITLE_2': save_json['TOTAL_GOAL_TITLE_2'],
        'TOTAL_GOAL_TITLE_3': save_json['TOTAL_GOAL_TITLE_3'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'TOTAL_TARGET_TITLE': save_json['TOTAL_TARGET_TITLE'],
        'COMMENT_TITLE': save_json['COMMENT_TITLE'],
        'LAST_CONFIRM_TITLE': save_json['LAST_CONFIRM_TITLE'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'TASK_SELF_TITLE_1': save_json['TASK_SELF_TITLE_1'],
        'TASK_SELF_TITLE_2': save_json['TASK_SELF_TITLE_2'],
        'TASK_SELF_TITLE_3': save_json['TASK_SELF_TITLE_3'],
        'TASK_MANAGE_TITLE_1': save_json['TASK_MANAGE_TITLE_1'],
        'TASK_MANAGE_TITLE_2': save_json['TASK_MANAGE_TITLE_2'],
        'TASK_MANAGE_TITLE_3': save_json['TASK_MANAGE_TITLE_3'],
        'HUMAN_POWER_RATE': save_json['HUMAN_POWER_RATE'],
        'CHALLENGE_GOAL_RATE': save_json['CHALLENGE_GOAL_RATE'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'ACT_EMT_GOAL_VAL': save_json['ACT_EMT_GOAL_VAL'],
        
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]

    data = EvaluationsFacade.entry_manage_goal_facade(goal_entry_dto, save_json['IS_EDIT'])
      
  except Exception as e:
    Logger.error("entry_manage_goal", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 目標情報取得リクエスト(パーティションキー)受付
@app.route('/Evaluations/manages/goal/primary/{session_id}/{user_id}/{goal_id}', methods=['GET'], cors=True)
def get_manage_goal_primary(session_id, user_id, goal_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_goal_primary_facade(goal_id)
    
  except Exception as e:
    Logger.error("get_manage_goal_primary", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 行動要素更新リクエスト受付
@app.route('/Evaluations/manages/goal/action/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_action():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_action_facade(goal_action_dto)
      
  except Exception as e:
    Logger.error("update_goal_action", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 組織情報取得リクエスト受付
@app.route('/Evaluations/manages/Organization/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_manages_organization(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manages_organization_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_manages_organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 年度複製リクエスト受付
@app.route('/Evaluations/manages/period/copy', methods=['POST'], content_types=['application/json'], cors=True)
def copy_period():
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
      "PERIOD_ID_COPY_USE": save_json['PERIOD_ID_COPY_USE'],
      "PERIOD_ID": save_json['PERIOD_ID'],
      "ORGANIZATION_KEY": save_json['ORGANIZATION_KEY'],
      "PERIOD_NAME": save_json['PERIOD_NAME'],
      "PERIOD_START_DATE": save_json['PERIOD_START_DATE'],
      "PERIOD_END_DATE": save_json['PERIOD_END_DATE'],
      "GOAL_INTERVAL": save_json['GOAL_INTERVAL'],
      "UPDATED_AT": save_json['UPDATED_AT']
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-copy-period',
        InvocationType='Event',
        Payload=Payload
    )
      
  except Exception as e:
    Logger.error("copy_period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 年度情報更新リクエスト受付
@app.route('/Evaluations/manages/period/update', methods=['POST'], content_types=['application/json'], cors=True)
def period_update():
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
      "PERIOD_ID": save_json['PERIOD_ID'],
      "ORGANIZATION_KEY": save_json['ORGANIZATION_KEY'],
      "PERIOD_NAME": save_json['PERIOD_NAME'],
      "PERIOD_START_DATE": save_json['PERIOD_START_DATE'],
      "PERIOD_END_DATE": save_json['PERIOD_END_DATE'],
      "GOAL_INTERVAL": save_json['GOAL_INTERVAL'],
      "UPDATED_AT": save_json['UPDATED_AT']
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-update-period',
        InvocationType='Event',
        Payload=Payload
    )
      
  except Exception as e:
    Logger.error("period_update", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 評価データ作成リクエスト受付
@app.route('/Evaluations/manages/make/data', methods=['POST'], content_types=['application/json'], cors=True)
def make_data():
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
      "PERIOD_ID": save_json['PERIOD_ID'],
      "ORGANIZATION_KEY": save_json['ORGANIZATION_KEY'],
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-make-data',
        InvocationType='Event',
        Payload=Payload
    )
      
  except Exception as e:
    Logger.error("copy_period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 評価作成リクエスト受付
@app.route('/Evaluations/manages/evaluation/entry', methods=['POST'], content_types=['application/json'], cors=True)
def entry_evaluation():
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
      "PERIOD_ID": save_json['PERIOD_ID'],
      "DEPARTMENT_KEY": save_json['DEPARTMENT_KEY'],
      "USER_RANK": save_json['USER_RANK']
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-entry-evaluation',
        InvocationType='Event',
        Payload=Payload
    )
      
  except Exception as e:
    Logger.error("entry_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 評価削除リクエスト受付
@app.route('/Evaluations/manages/evaluation/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_evaluation():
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
      "PERIOD_ID": save_json['PERIOD_ID'],
      "DEPARTMENT_KEY": save_json['DEPARTMENT_KEY'],
      "USER_RANK": save_json['USER_RANK']
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-delete-evaluation',
        InvocationType='Event',
        Payload=Payload
    )
      
  except Exception as e:
    Logger.error("delete_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 目標比率更新リクエスト受付
@app.route('/Evaluations/manages/goal/rate/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_rate():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_rate_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'HUMAN_POWER_RATE': save_json['HUMAN_POWER_RATE'],
        'CHALLENGE_GOAL_RATE': save_json['CHALLENGE_GOAL_RATE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_goal_rate_facade(goal_rate_dto)
      
  except Exception as e:
    Logger.error("update_goal_rate", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### スタッフ評価設定 目標比率更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/rate/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_rate():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    eval_rate_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'HUMAN_POWER_RATE': save_json['HUMAN_POWER_RATE'],
        'CHALLENGE_GOAL_RATE': save_json['CHALLENGE_GOAL_RATE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_evaluation_rate_facade(eval_rate_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_rate", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 年度項目設定 全ての行動要素更新リクエスト受付
@app.route('/Evaluations/manages/goal/allaction/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_allaction():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_allaction_facade(goal_action_dto)
      
  except Exception as e:
    Logger.error("update_goal_allaction", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 行動内容その他情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/action/other/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_action_other():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_action_other_facade(goal_other_dto)
      
  except Exception as e:
    Logger.error("update_goal_action_other", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 行動内容コピーリクエスト受付
@app.route('/Evaluations/manages/goal/action/copy', methods=['POST'], content_types=['application/json'], cors=True)
def copy_goal_action():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_copy_dto = [{
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'PERIOD_ID': save_json['PERIOD_ID'],
        'PERIOD_NAME': save_json['PERIOD_NAME'],
        'DEPARTMENT_KEY': save_json['DEPARTMENT_KEY'],
        'DEPARTMENT_NAME': save_json['DEPARTMENT_NAME'],
        'USER_RANK': save_json['USER_RANK'],
        'GOAL_STATUS': save_json['GOAL_STATUS'],
        
        'TOTAL_GOAL_TITLE_1': save_json['TOTAL_GOAL_TITLE_1'],
        'TOTAL_GOAL_TITLE_2': save_json['TOTAL_GOAL_TITLE_2'],
        'TOTAL_GOAL_TITLE_3': save_json['TOTAL_GOAL_TITLE_3'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'TOTAL_TARGET_TITLE': save_json['TOTAL_TARGET_TITLE'],
        'COMMENT_TITLE': save_json['COMMENT_TITLE'],
        'LAST_CONFIRM_TITLE': save_json['LAST_CONFIRM_TITLE'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'TASK_SELF_TITLE_1': save_json['TASK_SELF_TITLE_1'],
        'TASK_SELF_TITLE_2': save_json['TASK_SELF_TITLE_2'],
        'TASK_SELF_TITLE_3': save_json['TASK_SELF_TITLE_3'],
        'TASK_MANAGE_TITLE_1': save_json['TASK_MANAGE_TITLE_1'],
        'TASK_MANAGE_TITLE_2': save_json['TASK_MANAGE_TITLE_2'],
        'TASK_MANAGE_TITLE_3': save_json['TASK_MANAGE_TITLE_3'],
        'HUMAN_POWER_RATE': save_json['HUMAN_POWER_RATE'],
        'CHALLENGE_GOAL_RATE': save_json['CHALLENGE_GOAL_RATE'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'ACT_EMT_GOAL_VAL': save_json['ACT_EMT_GOAL_VAL'],
        
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.copy_goal_action_facade(goal_copy_dto)
      
  except Exception as e:
    Logger.error("copy_goal_action", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 チャレンジ情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/challenge/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_challenge():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_challenge_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    EvaluationsFacade.update_goal_challenge_facade(goal_challenge_dto)
      
  except Exception as e:
    Logger.error("update_goal_challenge", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 全てのチャレンジ情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/allchallenge/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_allchallenge():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_challenge_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_allchallenge_facade(goal_challenge_dto)
      
  except Exception as e:
    Logger.error("update_goal_allchallenge", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 チャレンジ目標設定その他情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/challenge/other/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_challenge_other():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_challenge_other_facade(goal_other_dto)
      
  except Exception as e:
    Logger.error("update_goal_challenge_other", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 チャレンジ目標設定タイトル更新リクエスト受付
@app.route('/Evaluations/manages/goal/challenge/title/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_challenge_title():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_challenge_title_facade(goal_other_dto)
      
  except Exception as e:
    Logger.error("update_goal_challenge_title", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 チャレンジ目標設定凡例更新リクエスト受付
@app.route('/Evaluations/manages/goal/challenge/guide/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_challenge_guide():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_challenge_guide_facade(goal_other_dto)
      
  except Exception as e:
    Logger.error("update_goal_challenge_guide", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 チャレンジ目標コピーリクエスト受付
@app.route('/Evaluations/manages/goal/challenge/copy', methods=['POST'], content_types=['application/json'], cors=True)
def copy_goal_challenge():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_copy_dto = [{
        'ORGANIZATION_KEY': save_json['ORGANIZATION_KEY'],
        'PERIOD_ID': save_json['PERIOD_ID'],
        'PERIOD_NAME': save_json['PERIOD_NAME'],
        'DEPARTMENT_KEY': save_json['DEPARTMENT_KEY'],
        'DEPARTMENT_NAME': save_json['DEPARTMENT_NAME'],
        'USER_RANK': save_json['USER_RANK'],
        'GOAL_STATUS': save_json['GOAL_STATUS'],
        
        'TOTAL_GOAL_TITLE_1': save_json['TOTAL_GOAL_TITLE_1'],
        'TOTAL_GOAL_TITLE_2': save_json['TOTAL_GOAL_TITLE_2'],
        'TOTAL_GOAL_TITLE_3': save_json['TOTAL_GOAL_TITLE_3'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'TOTAL_TARGET_TITLE': save_json['TOTAL_TARGET_TITLE'],
        'COMMENT_TITLE': save_json['COMMENT_TITLE'],
        'LAST_CONFIRM_TITLE': save_json['LAST_CONFIRM_TITLE'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'TASK_SELF_TITLE_1': save_json['TASK_SELF_TITLE_1'],
        'TASK_SELF_TITLE_2': save_json['TASK_SELF_TITLE_2'],
        'TASK_SELF_TITLE_3': save_json['TASK_SELF_TITLE_3'],
        'TASK_MANAGE_TITLE_1': save_json['TASK_MANAGE_TITLE_1'],
        'TASK_MANAGE_TITLE_2': save_json['TASK_MANAGE_TITLE_2'],
        'TASK_MANAGE_TITLE_3': save_json['TASK_MANAGE_TITLE_3'],
        'HUMAN_POWER_RATE': save_json['HUMAN_POWER_RATE'],
        'CHALLENGE_GOAL_RATE': save_json['CHALLENGE_GOAL_RATE'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'ACT_EMT_GOAL_VAL': save_json['ACT_EMT_GOAL_VAL'],
        
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'CREATED_AT': save_json['CREATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.copy_goal_challenge_facade(goal_copy_dto)
      
  except Exception as e:
    Logger.error("copy_goal_challenge", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 年度項目設定 総合目標、他情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/totalgoal/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_total_goal():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    goal_total_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'TOTAL_TARGET_TITLE': save_json['TOTAL_TARGET_TITLE'],
        'COMMENT_TITLE': save_json['COMMENT_TITLE'],
        'LAST_CONFIRM_TITLE': save_json['LAST_CONFIRM_TITLE'],
        
        'TOTAL_GOAL_TITLE_1': save_json['TOTAL_GOAL_TITLE_1'],
        'TOTAL_GOAL_TITLE_2': save_json['TOTAL_GOAL_TITLE_2'],
        'TOTAL_GOAL_TITLE_3': save_json['TOTAL_GOAL_TITLE_3'],
        'TASK_SELF_TITLE_1': save_json['TASK_SELF_TITLE_1'],
        'TASK_SELF_TITLE_2': save_json['TASK_SELF_TITLE_2'],
        'TASK_SELF_TITLE_3': save_json['TASK_SELF_TITLE_3'],
        'TASK_MANAGE_TITLE_1': save_json['TASK_MANAGE_TITLE_1'],
        'TASK_MANAGE_TITLE_2': save_json['TASK_MANAGE_TITLE_2'],
        'TASK_MANAGE_TITLE_3': save_json['TASK_MANAGE_TITLE_3'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_total_goal_facade(goal_total_dto)
      
  except Exception as e:
    Logger.error("update_goal_total_goal", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価設定 検索リクエスト受付
@app.route('/Evaluations/manages/evaluations/{session_id}/{user_id}/{period_id}/{department_key}/{user_rank}/{user_name}/{login_user_rank}', methods=['GET'], cors=True)
def get_manage_evaluations(session_id, user_id, period_id, department_key, user_rank, user_name, login_user_rank):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_evaluations_facade(period_id, department_key, user_rank, user_name, login_user_rank)
    
  except Exception as e:
    Logger.error("get_manage_evaluations", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### スタッフ評価設定 評価情報削除リクエスト受付
@app.route('/Evaluations/manages/evaluation/staff/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_manage_evaluation_staff():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.delete_manage_evaluation_facade(save_json['GOAL_ID'], save_json['USER_ID'], save_json['PERIOD_ID'], save_json['UPDATED_AT'])
      
  except Exception as e:
    Logger.error("delete_manage_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 評価情報取得リクエスト受付
@app.route('/Evaluations/manages/evaluation/primary/{session_id}/{user_id}/{goal_id}/{goal_user_id}', methods=['GET'], cors=True)
def get_manage_evaluation(session_id, user_id, goal_id, goal_user_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_evaluation_facade(goal_id, goal_user_id)
    
  except Exception as e:
    Logger.error("get_manage_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### スタッフ評価項目設定 行動要素更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/action/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_action():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_action_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_action", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 全ての行動要素更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/allaction/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_allaction():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_allaction_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_allaction", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 行動内容その他情報更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/action/other/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_action_other():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_action_other_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_action_other", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 チャレンジ情報更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/challenge/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_challenge():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_challenge_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_challenge_facade(evaluation_challenge_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_challenge", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 チャレンジ目標設定その他情報更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/challenge/other/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_challenge_other():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_challenge_other_facade(evaluation_other_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_challenge_other", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 チャレンジ目標設定タイトル情報更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/challenge/title/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_challenge_title():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_challenge_title_facade(evaluation_other_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_challenge_title", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 チャレンジ目標設定凡例情報更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/challenge/guide/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_challenge_guide():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_challenge_guide_facade(evaluation_other_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_challenge_guide", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 全てのチャレンジ情報更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/allchallenge/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_allchallenge():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_challenge_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_allchallenge_facade(evaluation_challenge_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_allchallenge", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ評価項目設定 総合目標、他情報更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/totalgoal/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_total_goal():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_total_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'TOTAL_TARGET_TITLE': save_json['TOTAL_TARGET_TITLE'],
        'COMMENT_TITLE': save_json['COMMENT_TITLE'],
        'LAST_CONFIRM_TITLE': save_json['LAST_CONFIRM_TITLE'],
        'TOTAL_GOAL_TITLE_1': save_json['TOTAL_GOAL_TITLE_1'],
        'TOTAL_GOAL_TITLE_2': save_json['TOTAL_GOAL_TITLE_2'],
        'TOTAL_GOAL_TITLE_3': save_json['TOTAL_GOAL_TITLE_3'],
        'TASK_SELF_TITLE_1': save_json['TASK_SELF_TITLE_1'],
        'TASK_SELF_TITLE_2': save_json['TASK_SELF_TITLE_2'],
        'TASK_SELF_TITLE_3': save_json['TASK_SELF_TITLE_3'],
        'TASK_MANAGE_TITLE_1': save_json['TASK_MANAGE_TITLE_1'],
        'TASK_MANAGE_TITLE_2': save_json['TASK_MANAGE_TITLE_2'],
        'TASK_MANAGE_TITLE_3': save_json['TASK_MANAGE_TITLE_3'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_total_goal_facade(evaluation_total_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_total_goal", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 自己評価 検索リクエスト受付
@app.route('/Evaluations/self/evaluation/{session_id}/{user_id}/{period_id}/{goal_id}', methods=['GET'], cors=True)
def get_self_evaluation(session_id, user_id, period_id, goal_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_self_evaluation_facade(period_id, goal_id, user_id)
    
  except Exception as e:
    Logger.error("get_self_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 一次評価 検索リクエスト受付
@app.route('/Evaluations/first/evaluation/{session_id}/{user_id}/{period_id}/{department_key}/{user_rank}/{user_name}/{login_user_rank}', methods=['GET'], cors=True)
def get_first_evaluation(session_id, user_id, period_id, department_key, user_rank, user_name, login_user_rank):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_first_evaluation_facade(period_id, department_key, user_rank, user_name, login_user_rank)
    
  except Exception as e:
    Logger.error("get_first_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 二次評価 検索リクエスト受付
@app.route('/Evaluations/second/evaluation/{session_id}/{user_id}/{period_id}/{department_key}/{user_rank}/{user_name}/{login_user_rank}', methods=['GET'], cors=True)
def get_second_evaluation(session_id, user_id, period_id, department_key, user_rank, user_name, login_user_rank):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_second_evaluation_facade(period_id, department_key, user_rank, user_name, login_user_rank)
    
  except Exception as e:
    Logger.error("get_second_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 自己評価項目設定 総合目標更新リクエスト受付
@app.route('/Evaluations/self/evaluation/totalgoal/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_self_evaluation_totalgoal():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_total_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'PERIOD_ID': save_json['PERIOD_ID'],
        'TOTAL_GOAL_1_CONTENT': save_json['TOTAL_GOAL_1_CONTENT'],
        'TOTAL_GOAL_2_CONTENT': save_json['TOTAL_GOAL_2_CONTENT'],
        'TOTAL_GOAL_3_CONTENT': save_json['TOTAL_GOAL_3_CONTENT'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_self_evaluation_totalgoal_facade(evaluation_total_dto)
      
  except Exception as e:
    Logger.error("update_self_evaluation_totalgoal", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 自己評価項目設定 行動評価更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/actemt/update/self', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_actemt_self():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    eval_no = save_json['EVAL_NO'];
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'PERIOD_ID': save_json['PERIOD_ID'],
        
        'ACT_EMT_1_GOAL1_SELF_SCORE': save_json['ACT_EMT_1_GOAL1_SELF_SCORE'],
        'ACT_EMT_1_GOAL2_SELF_SCORE': save_json['ACT_EMT_1_GOAL2_SELF_SCORE'],
        'ACT_EMT_2_GOAL1_SELF_SCORE': save_json['ACT_EMT_2_GOAL1_SELF_SCORE'],
        'ACT_EMT_2_GOAL2_SELF_SCORE': save_json['ACT_EMT_2_GOAL2_SELF_SCORE'],
        'ACT_EMT_3_GOAL1_SELF_SCORE': save_json['ACT_EMT_3_GOAL1_SELF_SCORE'],
        'ACT_EMT_3_GOAL2_SELF_SCORE': save_json['ACT_EMT_3_GOAL2_SELF_SCORE'],
        'ACT_EMT_4_GOAL1_SELF_SCORE': save_json['ACT_EMT_4_GOAL1_SELF_SCORE'],
        'ACT_EMT_4_GOAL2_SELF_SCORE': save_json['ACT_EMT_4_GOAL2_SELF_SCORE'],
        'ACT_EMT_5_GOAL1_SELF_SCORE': save_json['ACT_EMT_5_GOAL1_SELF_SCORE'],
        'ACT_EMT_5_GOAL2_SELF_SCORE': save_json['ACT_EMT_5_GOAL2_SELF_SCORE'],
        'ACT_EMT_6_GOAL1_SELF_SCORE': save_json['ACT_EMT_6_GOAL1_SELF_SCORE'],
        'ACT_EMT_6_GOAL2_SELF_SCORE': save_json['ACT_EMT_6_GOAL2_SELF_SCORE'],
        
        'ACT_EMT_1_GOAL1_FIRST_SCORE': save_json['ACT_EMT_1_GOAL1_FIRST_SCORE'],
        'ACT_EMT_1_GOAL2_FIRST_SCORE': save_json['ACT_EMT_1_GOAL2_FIRST_SCORE'],
        'ACT_EMT_2_GOAL1_FIRST_SCORE': save_json['ACT_EMT_2_GOAL1_FIRST_SCORE'],
        'ACT_EMT_2_GOAL2_FIRST_SCORE': save_json['ACT_EMT_2_GOAL2_FIRST_SCORE'],
        'ACT_EMT_3_GOAL1_FIRST_SCORE': save_json['ACT_EMT_3_GOAL1_FIRST_SCORE'],
        'ACT_EMT_3_GOAL2_FIRST_SCORE': save_json['ACT_EMT_3_GOAL2_FIRST_SCORE'],
        'ACT_EMT_4_GOAL1_FIRST_SCORE': save_json['ACT_EMT_4_GOAL1_FIRST_SCORE'],
        'ACT_EMT_4_GOAL2_FIRST_SCORE': save_json['ACT_EMT_4_GOAL2_FIRST_SCORE'],
        'ACT_EMT_5_GOAL1_FIRST_SCORE': save_json['ACT_EMT_5_GOAL1_FIRST_SCORE'],
        'ACT_EMT_5_GOAL2_FIRST_SCORE': save_json['ACT_EMT_5_GOAL2_FIRST_SCORE'],
        'ACT_EMT_6_GOAL1_FIRST_SCORE': save_json['ACT_EMT_6_GOAL1_FIRST_SCORE'],
        'ACT_EMT_6_GOAL2_FIRST_SCORE': save_json['ACT_EMT_6_GOAL2_FIRST_SCORE'],

        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_evaluation_actemt_self_facade(eval_no, evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_actemt_self", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 一次評価項目設定 行動評価更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/actemt/update/first', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_actemt_first():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    eval_no = save_json['EVAL_NO'];
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'PERIOD_ID': save_json['PERIOD_ID'],
        
        'ACT_EMT_1_GOAL1_FIRST_SCORE': save_json['ACT_EMT_1_GOAL1_FIRST_SCORE'],
        'ACT_EMT_1_GOAL2_FIRST_SCORE': save_json['ACT_EMT_1_GOAL2_FIRST_SCORE'],
        'ACT_EMT_2_GOAL1_FIRST_SCORE': save_json['ACT_EMT_2_GOAL1_FIRST_SCORE'],
        'ACT_EMT_2_GOAL2_FIRST_SCORE': save_json['ACT_EMT_2_GOAL2_FIRST_SCORE'],
        'ACT_EMT_3_GOAL1_FIRST_SCORE': save_json['ACT_EMT_3_GOAL1_FIRST_SCORE'],
        'ACT_EMT_3_GOAL2_FIRST_SCORE': save_json['ACT_EMT_3_GOAL2_FIRST_SCORE'],
        'ACT_EMT_4_GOAL1_FIRST_SCORE': save_json['ACT_EMT_4_GOAL1_FIRST_SCORE'],
        'ACT_EMT_4_GOAL2_FIRST_SCORE': save_json['ACT_EMT_4_GOAL2_FIRST_SCORE'],
        'ACT_EMT_5_GOAL1_FIRST_SCORE': save_json['ACT_EMT_5_GOAL1_FIRST_SCORE'],
        'ACT_EMT_5_GOAL2_FIRST_SCORE': save_json['ACT_EMT_5_GOAL2_FIRST_SCORE'],
        'ACT_EMT_6_GOAL1_FIRST_SCORE': save_json['ACT_EMT_6_GOAL1_FIRST_SCORE'],
        'ACT_EMT_6_GOAL2_FIRST_SCORE': save_json['ACT_EMT_6_GOAL2_FIRST_SCORE'],

        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_evaluation_actemt_first_facade(eval_no, evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_actemt_self", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 評価状態更新リクエスト受付
@app.route('/Evaluations/evalstatus/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evalstatus():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    
    data = EvaluationsFacade.update_evalstatus_facade(save_json['GOAL_ID'], save_json['USER_ID'], \
                                                save_json['EVAL_STATUS'], save_json['UPDATED_AT'])
  except Exception as e:
    Logger.error("update_evalstatus", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 二次評価項目設定 行動評価更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/actemt/second/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_actemt_second():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    group_id = save_json['GROUP_ID'];
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'ACT_EMT_GOAL1_SECOND_SCORE': save_json['ACT_EMT_GOAL1_SECOND_SCORE'],
        'ACT_EMT_GOAL2_SECOND_SCORE': save_json['ACT_EMT_GOAL2_SECOND_SCORE'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_evaluation_actemt_second_facade(group_id, evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_actemt_second", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 自己評価項目設定 チャレンジ評価更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/chggoal/update/self', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_chggoal_self():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    eval_no = save_json['EVAL_NO'];
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'CHG_GOAL_1_SELF_SCORE': save_json['CHG_GOAL_1_SELF_SCORE'],
        'CHG_GOAL_2_SELF_SCORE': save_json['CHG_GOAL_2_SELF_SCORE'],
        'CHG_GOAL_3_SELF_SCORE': save_json['CHG_GOAL_3_SELF_SCORE'],
        'CHG_GOAL_4_SELF_SCORE': save_json['CHG_GOAL_4_SELF_SCORE'],
        'CHG_GOAL_1_FIRST_SCORE': save_json['CHG_GOAL_1_FIRST_SCORE'],
        'CHG_GOAL_2_FIRST_SCORE': save_json['CHG_GOAL_2_FIRST_SCORE'],
        'CHG_GOAL_3_FIRST_SCORE': save_json['CHG_GOAL_3_FIRST_SCORE'],
        'CHG_GOAL_4_FIRST_SCORE': save_json['CHG_GOAL_4_FIRST_SCORE'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_evaluation_chggoal_self_facade(eval_no, evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_chggoal_self", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 一次評価項目設定 チャレンジ評価更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/chggoal/update/first', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_chggoal_first():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    eval_no = save_json['EVAL_NO'];
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'CHG_GOAL_1_FIRST_SCORE': save_json['CHG_GOAL_1_FIRST_SCORE'],
        'CHG_GOAL_2_FIRST_SCORE': save_json['CHG_GOAL_2_FIRST_SCORE'],
        'CHG_GOAL_3_FIRST_SCORE': save_json['CHG_GOAL_3_FIRST_SCORE'],
        'CHG_GOAL_4_FIRST_SCORE': save_json['CHG_GOAL_4_FIRST_SCORE'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_evaluation_chggoal_first_facade(eval_no, evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_chggoal_first", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 二次次評価項目設定 チャレンジ評価更新リクエスト受付
@app.route('/Evaluations/manages/evaluation/chggoal/second/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_chggoal_second():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    group_id = save_json['GROUP_ID'];
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'CHG_GOAL_SECOND_SCORE': save_json['CHG_GOAL_SECOND_SCORE'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_evaluation_chggoal_second_facade(group_id, evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_chggoal_second", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 自己/一次評価項目設定 振り返り等更新リクエスト受付
@app.route('/Evaluations/self/evaluation/taskcontent/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_taskcontent():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    eval_no = save_json['EVAL_NO'];
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'PERIOD_ID': save_json['PERIOD_ID'],
        'TASK_SELF_CONTENT_1': save_json['TASK_SELF_CONTENT_1'],
        'TASK_SELF_CONTENT_2': save_json['TASK_SELF_CONTENT_2'],
        'TASK_SELF_CONTENT_3': save_json['TASK_SELF_CONTENT_3'],
        'TASK_MANAGE_CONTENT_1': save_json['TASK_MANAGE_CONTENT_1'],
        'TASK_MANAGE_CONTENT_2': save_json['TASK_MANAGE_CONTENT_2'],
        'TASK_MANAGE_CONTENT_3': save_json['TASK_MANAGE_CONTENT_3'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_evaluation_taskcontent_facade(eval_no, evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_taskcontent", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 自己/一次評価項目設定 最終確認ユーザ情報取得リクエスト受付
@app.route('/Evaluations/self/evaluation/confirm/members/{session_id}/{user_id}/{organization_key}/{department_key}/{user_rank}/{user_name}/{login_user_rank}/{first_last_edit}', methods=['GET'], cors=True)
def get_evaluation_confirm_members(session_id, user_id, organization_key, department_key, user_rank, user_name, login_user_rank, first_last_edit):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_evaluation_confirm_members_facade(organization_key, department_key, user_rank, user_name, login_user_rank, first_last_edit)
    
  except Exception as e:
    Logger.error("get_evaluation_confirm_members", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 自己/一次評価項目設定 最終確認ユーザ情報初回取得リクエスト受付
@app.route('/Evaluations/self/evaluation/confirm/members/init/{session_id}/{user_id}/{organization_key}/{first_user_id}/{login_user_rank}', methods=['GET'], cors=True)
def get_evaluation_confirm_members_init(session_id, user_id, organization_key, first_user_id, login_user_rank):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_evaluation_confirm_members_init_facade(organization_key, first_user_id, login_user_rank)
    
  except Exception as e:
    Logger.error("get_evaluation_confirm_members_init", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 自己/一次評価項目設定 最終確認更新リクエスト受付
@app.route('/Evaluations/self/evaluation/confirm/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_confirm():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'EVAL_NO_COMPLETE_SELF': save_json['EVAL_NO_COMPLETE_SELF'],
        'EVAL_NO_COMPLETE_FIRST': save_json['EVAL_NO_COMPLETE_FIRST'],
        'GOAL_EDIT_FLG': save_json['GOAL_EDIT_FLG'],
        'FIRST_USER_ID': save_json['FIRST_USER_ID'],
        'FIRST_USER_NAME': save_json['FIRST_USER_NAME'],
        'SECOND_USER_ID': save_json['SECOND_USER_ID'],
        'SECOND_USER_NAME': save_json['SECOND_USER_NAME'],
        'LAST_INTERVIEW_DATE': save_json['LAST_INTERVIEW_DATE'],
        
        'ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL': save_json['ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL'],
        'ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL': save_json['ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL'],
        'ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL': save_json['ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL'],
        'ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL': save_json['ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL'],
        'ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL': save_json['ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL'],
        'ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL': save_json['ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL'],
        'ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL': save_json['ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL'],
        'ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL': save_json['ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL'],
        'ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL': save_json['ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL'],
        'ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL': save_json['ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL'],
        'ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL': save_json['ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL'],
        'ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL': save_json['ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL'],
        
        'ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL': save_json['ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL'],
        'ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL': save_json['ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL'],
        'ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL': save_json['ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL'],
        'ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL': save_json['ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL'],
        'ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL': save_json['ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL'],
        'ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL': save_json['ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL'],
        'ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL': save_json['ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL'],
        'ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL': save_json['ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL'],
        'ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL': save_json['ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL'],
        'ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL': save_json['ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL'],
        'ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL': save_json['ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL'],
        'ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL': save_json['ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL'],
        
        'ACT_EMT_1_GOAL1_SECOND_SCORE': save_json['ACT_EMT_1_GOAL1_SECOND_SCORE'],
        'ACT_EMT_1_GOAL2_SECOND_SCORE': save_json['ACT_EMT_1_GOAL2_SECOND_SCORE'],
        'ACT_EMT_2_GOAL1_SECOND_SCORE': save_json['ACT_EMT_2_GOAL1_SECOND_SCORE'],
        'ACT_EMT_2_GOAL2_SECOND_SCORE': save_json['ACT_EMT_2_GOAL2_SECOND_SCORE'],
        'ACT_EMT_3_GOAL1_SECOND_SCORE': save_json['ACT_EMT_3_GOAL1_SECOND_SCORE'],
        'ACT_EMT_3_GOAL2_SECOND_SCORE': save_json['ACT_EMT_3_GOAL2_SECOND_SCORE'],
        'ACT_EMT_4_GOAL1_SECOND_SCORE': save_json['ACT_EMT_4_GOAL1_SECOND_SCORE'],
        'ACT_EMT_4_GOAL2_SECOND_SCORE': save_json['ACT_EMT_4_GOAL2_SECOND_SCORE'],
        'ACT_EMT_5_GOAL1_SECOND_SCORE': save_json['ACT_EMT_5_GOAL1_SECOND_SCORE'],
        'ACT_EMT_5_GOAL2_SECOND_SCORE': save_json['ACT_EMT_5_GOAL2_SECOND_SCORE'],
        'ACT_EMT_6_GOAL1_SECOND_SCORE': save_json['ACT_EMT_6_GOAL1_SECOND_SCORE'],
        'ACT_EMT_6_GOAL2_SECOND_SCORE': save_json['ACT_EMT_6_GOAL2_SECOND_SCORE'],
        
        'CHG_GOAL_1_SELF_SCORE_TOTAL': save_json['CHG_GOAL_1_SELF_SCORE_TOTAL'],
        'CHG_GOAL_2_SELF_SCORE_TOTAL': save_json['CHG_GOAL_2_SELF_SCORE_TOTAL'],
        'CHG_GOAL_3_SELF_SCORE_TOTAL': save_json['CHG_GOAL_3_SELF_SCORE_TOTAL'],
        'CHG_GOAL_4_SELF_SCORE_TOTAL': save_json['CHG_GOAL_4_SELF_SCORE_TOTAL'],
        
        'CHG_GOAL_1_FIRST_SCORE_TOTAL': save_json['CHG_GOAL_1_FIRST_SCORE_TOTAL'],
        'CHG_GOAL_2_FIRST_SCORE_TOTAL': save_json['CHG_GOAL_2_FIRST_SCORE_TOTAL'],
        'CHG_GOAL_3_FIRST_SCORE_TOTAL': save_json['CHG_GOAL_3_FIRST_SCORE_TOTAL'],
        'CHG_GOAL_4_FIRST_SCORE_TOTAL': save_json['CHG_GOAL_4_FIRST_SCORE_TOTAL'],
        
        'CHG_GOAL_1_SECOND_SCORE_TOTAL': save_json['CHG_GOAL_1_SECOND_SCORE_TOTAL'],
        'CHG_GOAL_2_SECOND_SCORE_TOTAL': save_json['CHG_GOAL_2_SECOND_SCORE_TOTAL'],
        'CHG_GOAL_3_SECOND_SCORE_TOTAL': save_json['CHG_GOAL_3_SECOND_SCORE_TOTAL'],
        'CHG_GOAL_4_SECOND_SCORE_TOTAL': save_json['CHG_GOAL_4_SECOND_SCORE_TOTAL'],
        
        'TODO_ID': save_json['TODO_ID'],
        'TODO_EVAL_KBN': save_json['TODO_EVAL_KBN'],
        'TODO_USER_ID': save_json['TODO_USER_ID'],
        'TODO_SEND_DATE': save_json['TODO_SEND_DATE'],
        'TODO_REQUEST_COMMENT': save_json['TODO_REQUEST_COMMENT'],
        'TODO_PERIOD_ID': save_json['TODO_PERIOD_ID'],
        'TODO_EVAL_NO_COMPLETE': save_json['TODO_EVAL_NO_COMPLETE'],
        
        'CREATED_AT': save_json['UPDATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_confirm_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_confirm", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 二次評価項目設定 最終確認更新リクエスト受付
@app.route('/Evaluations/second/evaluation/confirm/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_confirm_second():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'LAST_INTERVIEW_DATE': save_json['LAST_INTERVIEW_DATE'],
        'EVAL_COMMENT': save_json['EVAL_COMMENT'],
        'HUMAN_POWER_SCORE': save_json['HUMAN_POWER_SCORE'],
        'CHALLENGE_GOAL_SCORE': save_json['CHALLENGE_GOAL_SCORE'],
        'EVALUATION_SCORE': save_json['EVALUATION_SCORE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_confirm_second_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_confirm_second", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 自己/一次評価項目設定 差戻更新リクエスト受付
@app.route('/Evaluations/self/evaluation/sendback/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_sendback():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'EVAL_NO_COMPLETE_SELF': save_json['EVAL_NO_COMPLETE_SELF'],
        'EVAL_NO_COMPLETE_FIRST': save_json['EVAL_NO_COMPLETE_FIRST'],
        'GOAL_EDIT_FLG': save_json['GOAL_EDIT_FLG'],
        
        'TODO_ID': save_json['TODO_ID'],
        'TODO_EVAL_KBN': save_json['TODO_EVAL_KBN'],
        'TODO_USER_ID': save_json['TODO_USER_ID'],
        'TODO_SEND_DATE': save_json['TODO_SEND_DATE'],
        'TODO_REQUEST_COMMENT': save_json['TODO_REQUEST_COMMENT'],
        'TODO_PERIOD_ID': save_json['TODO_PERIOD_ID'],
        'TODO_EVAL_NO_COMPLETE': save_json['TODO_EVAL_NO_COMPLETE'],
        
        'CREATED_AT': save_json['UPDATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_sendback_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_sendback", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 二次評価項目設定 差戻更新リクエスト受付
@app.route('/Evaluations/second/evaluation/sendback/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_sendback_second():
  
  #セッション情報チェック　
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        'EVAL_NO_COMPLETE_SELF': save_json['EVAL_NO_COMPLETE_SELF'],
        'EVAL_NO_COMPLETE_FIRST': save_json['EVAL_NO_COMPLETE_FIRST'],
        'GOAL_EDIT_FLG': save_json['GOAL_EDIT_FLG'],
        
        'TODO_ID': save_json['TODO_ID'],
        'TODO_EVAL_KBN': save_json['TODO_EVAL_KBN'],
        'TODO_USER_ID': save_json['TODO_USER_ID'],
        'TODO_SEND_DATE': save_json['TODO_SEND_DATE'],
        'TODO_REQUEST_COMMENT': save_json['TODO_REQUEST_COMMENT'],
        'TODO_PERIOD_ID': save_json['TODO_PERIOD_ID'],
        'TODO_EVAL_NO_COMPLETE': save_json['TODO_EVAL_NO_COMPLETE'],
        
        'CREATED_AT': save_json['UPDATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_sendback_second_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_sendback_second", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 二次評価項目設定 修正更新リクエスト受付
@app.route('/Evaluations/second/evaluation/fix/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_evaluation_fix_second():
  
  #セッション情報チェック　
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'USER_ID': save_json['USER_ID'],
        'EVAL_STATUS': save_json['EVAL_STATUS'],
        
        'TODO_ID': save_json['TODO_ID'],
        'TODO_EVAL_KBN': save_json['TODO_EVAL_KBN'],
        'TODO_USER_ID': save_json['TODO_USER_ID'],
        'TODO_SEND_DATE': save_json['TODO_SEND_DATE'],
        'TODO_REQUEST_COMMENT': save_json['TODO_REQUEST_COMMENT'],
        
        'CREATED_AT': save_json['UPDATED_AT'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_evaluation_fix_second_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_evaluation_fix_second", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 評価状況 検索リクエスト受付
@app.route('/Evaluations/situation/{session_id}/{user_id}/{period_id}/{department_key}/{eval_status}/{user_name}', methods=['GET'], cors=True)
def get_situation_evaluation(session_id, user_id, period_id, department_key, eval_status, user_name):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_situation_evaluation_facade(period_id, department_key, eval_status, user_name)
    
  except Exception as e:
    Logger.error("get_situation_evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### ToDo取得リクエスト受付
@app.route('/Evaluations/todo/list/{session_id}/{user_id}', methods=['GET'], cors=True)
def get_todo_list(session_id, user_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_todo_list_facade(user_id)
    
  except Exception as e:
    Logger.error("get_todo_list", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### ToDo削除リクエスト受付
@app.route('/Evaluations/todo/delete', methods=['POST'], content_types=['application/json'], cors=True)
def delete_todo():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.delete_todo_facade(save_json['TODO_ID'], save_json['TODO_EVAL_KBN'])
      
  except Exception as e:
    Logger.error("delete_todo", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### ログイン時ユーザ情報更新リクエスト受付
@app.route('/Evaluations/login/user/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_login_user():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    EvaluationsFacade.update_login_user_facade(user_id, save_json['UPDATED_AT'])
      
  except Exception as e:
    Logger.error("update_login_user", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 集計表示 検索リクエスト受付
@app.route('/Evaluations/sumlist/detail/{session_id}/{user_id}/{period_id}/{login_user_rank}', methods=['GET'], cors=True)
def get_sumlist_detail(session_id, user_id, period_id, login_user_rank):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_sumlist_detail_facade(period_id, login_user_rank)
    
  except Exception as e:
    Logger.error("get_sumlist_detail", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 集計表示一覧（個人別） 検索リクエスト受付
@app.route('/Evaluations/sum/person/{session_id}/{user_id}/{organization_key}/{department_key}/{user_rank}/{user_name}/{login_user_rank}', methods=['GET'], cors=True)
def get_sum_person(session_id, user_id, organization_key, department_key, user_rank, user_name, login_user_rank):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_sum_person_facade(organization_key, department_key, user_rank, user_name, login_user_rank)
    
  except Exception as e:
    Logger.error("get_sum_person", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 有効なユーザー等級データ検索リクエスト受付
@app.route('/Evaluations/manages/usergrade/valid/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_usergrade_valid(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_usergrade_valid_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_usergrade_valid", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 昇格・昇給 出力リクエスト受付
@app.route('/Evaluations/manages/salary/output', methods=['POST'], content_types=['application/json'], cors=True)
def output_salary():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    data = EvaluationsFacade.output_salary_facade(save_json['ORGANIZATION_KEY'], save_json['PERIOD_END_DATE'], save_json['CALC_PERIOD_END_DATE'])
      
  except Exception as e:
    Logger.error("output_salary", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data


###### 等級評価設定 検索リクエスト受付
@app.route('/Evaluations/manages/grade/evaluations/{session_id}/{user_id}/{period_id}/{department_key}/{user_rank}/{login_user_rank}', methods=['GET'], cors=True)
def get_manage_grade_evaluations(session_id, user_id, period_id, department_key, user_rank, login_user_rank):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_grade_evaluations_facade(period_id, department_key, user_rank, login_user_rank)
    
  except Exception as e:
    Logger.error("get_manage_grade_evaluations", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 等級評価項目設定 評価情報取得リクエスト受付
@app.route('/Evaluations/manages/goal/grade/{session_id}/{user_id}/{goal_id}/{grade_id}', methods=['GET'], cors=True)
def get_manage_goal_grade(session_id, user_id, goal_id, grade_id):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_manage_goal_grade_facade(goal_id, grade_id)
    
  except Exception as e:
    Logger.error("get_manage_goal_grade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 等級評価項目設定 全ての行動要素更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/allaction/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade_allaction():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_grade_allaction_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_goal_grade_allaction", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 等級評価項目設定 行動要素更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/action/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade_action():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        
        'ACT_EMT_1_ID': save_json['ACT_EMT_1_ID'],
        'ACT_EMT_1_NAME': save_json['ACT_EMT_1_NAME'],
        'ACT_EMT_1_CONTENT1': save_json['ACT_EMT_1_CONTENT1'],
        'ACT_EMT_1_CONTENT2': save_json['ACT_EMT_1_CONTENT2'],
        'ACT_EMT_1_WEIGHT1': save_json['ACT_EMT_1_WEIGHT1'],
        'ACT_EMT_1_WEIGHT2': save_json['ACT_EMT_1_WEIGHT2'],
        
        'ACT_EMT_2_ID': save_json['ACT_EMT_2_ID'],
        'ACT_EMT_2_NAME': save_json['ACT_EMT_2_NAME'],
        'ACT_EMT_2_CONTENT1': save_json['ACT_EMT_2_CONTENT1'],
        'ACT_EMT_2_CONTENT2': save_json['ACT_EMT_2_CONTENT2'],
        'ACT_EMT_2_WEIGHT1': save_json['ACT_EMT_2_WEIGHT1'],
        'ACT_EMT_2_WEIGHT2': save_json['ACT_EMT_2_WEIGHT2'],
        
        'ACT_EMT_3_ID': save_json['ACT_EMT_3_ID'],
        'ACT_EMT_3_NAME': save_json['ACT_EMT_3_NAME'],
        'ACT_EMT_3_CONTENT1': save_json['ACT_EMT_3_CONTENT1'],
        'ACT_EMT_3_CONTENT2': save_json['ACT_EMT_3_CONTENT2'],
        'ACT_EMT_3_WEIGHT1': save_json['ACT_EMT_3_WEIGHT1'],
        'ACT_EMT_3_WEIGHT2': save_json['ACT_EMT_3_WEIGHT2'],
        
        'ACT_EMT_4_ID': save_json['ACT_EMT_4_ID'],
        'ACT_EMT_4_NAME': save_json['ACT_EMT_4_NAME'],
        'ACT_EMT_4_CONTENT1': save_json['ACT_EMT_4_CONTENT1'],
        'ACT_EMT_4_CONTENT2': save_json['ACT_EMT_4_CONTENT2'],
        'ACT_EMT_4_WEIGHT1': save_json['ACT_EMT_4_WEIGHT1'],
        'ACT_EMT_4_WEIGHT2': save_json['ACT_EMT_4_WEIGHT2'],
        
        'ACT_EMT_5_ID': save_json['ACT_EMT_5_ID'],
        'ACT_EMT_5_NAME': save_json['ACT_EMT_5_NAME'],
        'ACT_EMT_5_CONTENT1': save_json['ACT_EMT_5_CONTENT1'],
        'ACT_EMT_5_CONTENT2': save_json['ACT_EMT_5_CONTENT2'],
        'ACT_EMT_5_WEIGHT1': save_json['ACT_EMT_5_WEIGHT1'],
        'ACT_EMT_5_WEIGHT2': save_json['ACT_EMT_5_WEIGHT2'],
        
        'ACT_EMT_6_ID': save_json['ACT_EMT_6_ID'],
        'ACT_EMT_6_NAME': save_json['ACT_EMT_6_NAME'],
        'ACT_EMT_6_CONTENT1': save_json['ACT_EMT_6_CONTENT1'],
        'ACT_EMT_6_CONTENT2': save_json['ACT_EMT_6_CONTENT2'],
        'ACT_EMT_6_WEIGHT1': save_json['ACT_EMT_6_WEIGHT1'],
        'ACT_EMT_6_WEIGHT2': save_json['ACT_EMT_6_WEIGHT2'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_grade_action_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_goal_grade_action", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 等級評価項目設定 行動内容その他情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/action/other/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade_action_other():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_action_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        'HUMAN_POWER_TITLE': save_json['HUMAN_POWER_TITLE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_grade_action_other_facade(evaluation_action_dto)
      
  except Exception as e:
    Logger.error("update_goal_grade_action_other", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 等級評価項目設定 チャレンジ目標設定タイトル情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/challenge/title/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade_challenge_title():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        'CHALLENGE_GOAL_TITLE': save_json['CHALLENGE_GOAL_TITLE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_grade_challenge_title_facade(evaluation_other_dto)
      
  except Exception as e:
    Logger.error("update_goal_grade_challenge_title", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 等級評価項目設定 チャレンジ目標設定凡例情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/challenge/guide/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade_challenge_guide():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_other_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        'CHALLENGE_GOAL_GUIDE': save_json['CHALLENGE_GOAL_GUIDE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_grade_challenge_guide_facade(evaluation_other_dto)
      
  except Exception as e:
    Logger.error("update_goal_grade_challenge_guide", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 等級評価項目設定 チャレンジ情報更新リクエスト受付
@app.route('/Evaluations/manages/grade/goal/challenge/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_grade_goal_challenge():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_challenge_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_grade_challenge_facade(evaluation_challenge_dto)
      
  except Exception as e:
    Logger.error("update_grade_goal_challenge", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 等級評価項目設定 全てのチャレンジ情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/allchallenge/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade_allchallenge():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_challenge_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        
        'CHG_GOAL_1_CONTENT': save_json['CHG_GOAL_1_CONTENT'],
        'CHG_GOAL_1_GOAL_VAL': save_json['CHG_GOAL_1_GOAL_VAL'],
        'CHG_GOAL_1_WEIGHT': save_json['CHG_GOAL_1_WEIGHT'],
        'CHG_GOAL_2_CONTENT': save_json['CHG_GOAL_2_CONTENT'],
        'CHG_GOAL_2_GOAL_VAL': save_json['CHG_GOAL_2_GOAL_VAL'],
        'CHG_GOAL_2_WEIGHT': save_json['CHG_GOAL_2_WEIGHT'],
        'CHG_GOAL_3_CONTENT': save_json['CHG_GOAL_3_CONTENT'],
        'CHG_GOAL_3_GOAL_VAL': save_json['CHG_GOAL_3_GOAL_VAL'],
        'CHG_GOAL_3_WEIGHT': save_json['CHG_GOAL_3_WEIGHT'],
        'CHG_GOAL_4_CONTENT': save_json['CHG_GOAL_4_CONTENT'],
        'CHG_GOAL_4_GOAL_VAL': save_json['CHG_GOAL_4_GOAL_VAL'],
        'CHG_GOAL_4_WEIGHT': save_json['CHG_GOAL_4_WEIGHT'],
        
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_grade_allchallenge_facade(evaluation_challenge_dto)
      
  except Exception as e:
    Logger.error("update_goal_grade_allchallenge", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 等級評価項目設定 総合目標、他情報更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/totalgoal/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade_total_goal():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    evaluation_total_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        'TOTAL_TARGET_TITLE': save_json['TOTAL_TARGET_TITLE'],
        'COMMENT_TITLE': save_json['COMMENT_TITLE'],
        'LAST_CONFIRM_TITLE': save_json['LAST_CONFIRM_TITLE'],
        'TOTAL_GOAL_TITLE_1': save_json['TOTAL_GOAL_TITLE_1'],
        'TOTAL_GOAL_TITLE_2': save_json['TOTAL_GOAL_TITLE_2'],
        'TOTAL_GOAL_TITLE_3': save_json['TOTAL_GOAL_TITLE_3'],
        'TASK_SELF_TITLE_1': save_json['TASK_SELF_TITLE_1'],
        'TASK_SELF_TITLE_2': save_json['TASK_SELF_TITLE_2'],
        'TASK_SELF_TITLE_3': save_json['TASK_SELF_TITLE_3'],
        'TASK_MANAGE_TITLE_1': save_json['TASK_MANAGE_TITLE_1'],
        'TASK_MANAGE_TITLE_2': save_json['TASK_MANAGE_TITLE_2'],
        'TASK_MANAGE_TITLE_3': save_json['TASK_MANAGE_TITLE_3'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    EvaluationsFacade.update_goal_grade_total_goal_facade(evaluation_total_dto)
      
  except Exception as e:
    Logger.error("update_goal_grade_total_goal", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### 等級評価設定 目標比率更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/rate/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade_rate():
  data = []
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    eval_rate_dto = [{
        'GOAL_ID': save_json['GOAL_ID'],
        'GRADE_ID': save_json['GRADE_ID'],
        'HUMAN_POWER_RATE': save_json['HUMAN_POWER_RATE'],
        'CHALLENGE_GOAL_RATE': save_json['CHALLENGE_GOAL_RATE'],
        'UPDATED_AT': save_json['UPDATED_AT']
    }]
    
    data = EvaluationsFacade.update_goal_grade_rate_facade(eval_rate_dto)
      
  except Exception as e:
    Logger.error("update_goal_grade_rate", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### 等級評価設定 評価更新リクエスト受付
@app.route('/Evaluations/manages/goal/grade/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_goal_grade():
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
      "GOAL_ID": save_json['GOAL_ID'],
      "GRADE_ID": save_json['GRADE_ID'],
      "PERIOD_ID": save_json['PERIOD_ID'],
      "DEPARTMENT_KEY": save_json['DEPARTMENT_KEY']
    }
    Payload = json.dumps(input_event) # jsonシリアライズ
    
    #非同期のLambda呼び出し
    boto3.client('lambda').invoke(
        FunctionName='bulk-update-goal-grade',
        InvocationType='Event',
        Payload=Payload
    )
      
  except Exception as e:
    Logger.error("update_goal_grade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### スタッフ管理 目標ユーザー情報更新リクエスト受付
@app.route('/Evaluations/manages/goaluser/update', methods=['POST'], content_types=['application/json'], cors=True)
def update_manage_goaluser():
  
  #セッション情報チェック
  save_json = app.current_request.json_body
  user_id = save_json['SESSION_USER_ID']
  session_id = save_json['SESSION_ID']
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:
    user_id = save_json['USER_ID']
    organization_key = save_json['ORGANIZATION_KEY']

    EvaluationsFacade.update_manage_goaluser_facade(organization_key, user_id)
      
  except Exception as e:
    Logger.error("update_manage_goaluser", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return

###### スタッフ管理 ログインユーザー情報取得リクエスト受付
@app.route('/Evaluations/manages/login/user/{session_id}/{user_id}', methods=['GET'], cors=True)
def get_login_user(session_id, user_id):
  data = []
  count = 0

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_login_user_facade(user_id)
    
  except Exception as e:
    Logger.error("get_login_user", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data

###### スタッフ管理 ログインユーザー情報取得リクエスト受付
@app.route('/Evaluations/manages/organization/user/{session_id}/{user_id}/{organization_key}', methods=['GET'], cors=True)
def get_organization_user(session_id, user_id, organization_key):
  data = []

  #セッション情報チェック
  ret = CommonUtil.check_session_id(user_id, session_id)
  if ret == False :
    raise BadRequestError(MSG_SESSION_ERR)

  try:    
    data = EvaluationsFacade.get_organization_user_facade(organization_key)
    
  except Exception as e:
    Logger.error("get_organization_user", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
    raise ChaliceViewError(str(e.args))

  return data