import boto3
import datetime
import time
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime
from dateutil.relativedelta import relativedelta 

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME_ORGANIZATION = 'Organization'
TABLE_NAME_PERIOD = 'Period'
TABLE_NAME_GOAL = 'Goal'
TABLE_NAME_GOAL_GRADE = 'GoalGrade'
TABLE_NAME_GOAL_USER = 'GoalUser'

DATE_INIT_STR_VAL = '999999'
GOAL_EMPTY_STRING = '入力なし'
SCORE_INIT_STR_VAL = '-999999'
TOTAL_SCORE_INIT_STR_VAL = '0'

PERIOD_STATUS_MAKE_GOAL = '1' #目標作成

#ユーザランク
USER_RANK_OWNER = 'owner'
USER_RANK_TOP = 'TOP'
USER_RANK_M = 'M'
USER_RANK_S = 'S'
USER_RANK_J = 'J'
USER_RANK_E = 'E'
USER_RANK_SYSOP = 'sysop'

EXEC_RUN = '1'  #実行中
EXEC_STOP = '9' #実行停止
EXEC_FAIL = '2' #実行失敗

USE_IN = '1' #使用中

def error(lambdaName, errorMsg):
  loggingDateStr=(datetime.now()).strftime('%Y/%m/%d %H:%M:%S')
  print(loggingDateStr + " " + lambdaName + " [error] " + errorMsg)
  return

#******************************************************************************
# * 関数名 | bulk-update-period
# * 概要   | 年度情報一括更新
# * 引数   | 組織キー、年度ID、年度名称、開始日、終了日、評価間隔
# * 戻り値 | なし
# * 詳細   | 引数の値をもとに、年度情報のデータを一括更新
# ******************************************************************************
def lambda_handler(event, context):
  organization_key = event['ORGANIZATION_KEY']
  try:
    #目標作成状態更新(1:実行中)
    edit_goal_make_status(organization_key, EXEC_RUN)
    
    period_id = event['PERIOD_ID']
    period_name = event['PERIOD_NAME']
    period_start_date = event['PERIOD_START_DATE']
    period_end_date = event['PERIOD_END_DATE']
    goal_interval = event['GOAL_INTERVAL']
    
    #年度情報取得
    period_data = get_period_primary(period_id)
    if len(period_data) > 0:
      #年度情報更新
      update_period_info(period_id, period_name, period_start_date, period_end_date, goal_interval)
      
    #評価年度連想配列作成
    eval_month_dto = make_eval_month_dto(period_start_date, period_end_date, int(goal_interval))
   
    #----- 目標データ更新
    goal_data = get_goal_period_index(period_id)
    for goal_row in goal_data:
      update_goal_period_info(goal_row['GOAL_ID'], period_name)
    
    #----- 目標等級データ更新
    goal_grade_data = get_goal_grade_period_index(period_id)
    for goal_grade_row in goal_grade_data:
      update_goal_grade_period_info(goal_grade_row['GOAL_ID'], goal_grade_row['GRADE_ID'], period_name)
    
    #----- 目標ユーザーデータ更新
    goal_user_data = get_goal_user_period_index(period_id)
    for goal_user_row in goal_user_data:
      update_goal_user(goal_user_row['GOAL_ID'], goal_user_row['USER_ID'], period_name, period_start_date, period_end_date, goal_interval, eval_month_dto)
      
    #目標作成状態更新(9:実行停止)
    edit_goal_make_status(organization_key, EXEC_STOP)
  
  except Exception as e:
    #目標作成状態更新(2:実行失敗)
    edit_goal_make_status(organization_key, EXEC_FAIL)
    error("bulk-update-period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
  return


#******************************************************************************
# * 関数名 | get_period_primary(period_id) 
# * 概要   | 年度情報取得関数(主キー)
# * 引数   | period_id：年度ID
# * 戻り値 | 年度IDに紐づく年度情報情報
# * 詳細   | 年度IDに一致する年度情報を取得して返却 
# ******************************************************************************
def get_period_primary(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_PERIOD)
  response = table.query(
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id)
  )
  return response['Items']

#******************************************************************************
# * 関数名 | update_period_info(period_id, period_name, period_start_date, period_end_date, goal_interval) 
# * 概要   | 年度情報の更新
# * 引数   | period_id：年度ID、period_name：年度名称、period_start_date：開始日、period_end_date：終了日、goal_interval：評価間隔
# * 戻り値 | なし
# * 詳細   | 年度IDに一致する年度情報を更新 
# ******************************************************************************
def update_period_info(period_id, period_name, period_start_date, period_end_date, goal_interval) :
  table = dynamo_resource.Table(TABLE_NAME_PERIOD)
  
  #システム日付(ミリ秒)
  now = datetime.now()
  update_at = now.strftime('%Y%m%d%H%M%S')
  
  table.update_item(
    Key= {'PERIOD_ID': period_id},
    UpdateExpression='set PERIOD_NAME = :period_name, ' + 
                        'PERIOD_START_DATE = :period_start_date, ' + 
                        'PERIOD_END_DATE = :period_end_date, ' + 
                        'GOAL_INTERVAL = :goal_interval, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':period_name' : period_name,
        ':period_start_date' : period_start_date,
        ':period_end_date' : period_end_date,
        ':goal_interval' : goal_interval,
        ':update_at' : update_at,
    }
  )
  return

#******************************************************************************
# * 関数名 | make_eval_month_dto(period_start_date, period_end_date, goal_interval) 
# * 概要   | 評価年月データの作成
# * 引数   | period_start_date：評価開始日、period_end_date：評価終了日、goal_interval：評価間隔
# * 戻り値 | 評価年月の連想配列
# * 詳細   | 評価年月の連想配列を作成して返却 
# ******************************************************************************
def make_eval_month_dto(period_start_date, period_end_date, goal_interval) :
  
  interval = goal_interval
  #評価年月1
  interval = interval - 1
  eval_month_1 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月2
  interval += goal_interval
  eval_month_2 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月3
  interval += goal_interval
  eval_month_3 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月4
  interval += goal_interval
  eval_month_4 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月5
  interval += goal_interval
  eval_month_5 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月6
  interval += goal_interval
  eval_month_6 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月7
  interval += goal_interval
  eval_month_7 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月8
  interval += goal_interval
  eval_month_8 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月9
  interval += goal_interval
  eval_month_9 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月10
  interval += goal_interval
  eval_month_10 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月11
  interval += goal_interval
  eval_month_11 = make_eval_month(period_start_date, period_end_date, interval)
  #評価年月12
  interval += goal_interval
  eval_month_12 = make_eval_month(period_start_date, period_end_date, interval)
  
  #評価回数
  eval_num = make_eval_num(period_start_date, period_end_date, goal_interval)
  
  eval_month_dto = [{
    'EVAL_MONTH_1': eval_month_1,
    'EVAL_MONTH_2': eval_month_2,
    'EVAL_MONTH_3': eval_month_3,
    'EVAL_MONTH_4': eval_month_4,
    'EVAL_MONTH_5': eval_month_5,
    'EVAL_MONTH_6': eval_month_6,
    'EVAL_MONTH_7': eval_month_7,
    'EVAL_MONTH_8': eval_month_8,
    'EVAL_MONTH_9': eval_month_9,
    'EVAL_MONTH_10': eval_month_10,
    'EVAL_MONTH_11': eval_month_11,
    'EVAL_MONTH_12': eval_month_12,
    'EVAL_NUM': eval_num
  }]
  
  return eval_month_dto

#******************************************************************************
# * 関数名 | make_eval_month(start_date, end_date, interval) 
# * 概要   | 開始日、終了日、間隔をもとにYYYYMMの年月文字列を返却
# * 引数   | start_date：開始日、end_date：終了日、interval：間隔
# * 戻り値 | 算出した年月文字列(算出した年月が終了日より未来の場合は999999を返却)
# * 詳細   | 開始日、終了日、間隔をもとにYYYYMMの年月文字列を返却 
# ******************************************************************************
def make_eval_month(start_date, end_date, interval) :
  ret_date = DATE_INIT_STR_VAL
  
  dt_start = datetime.strptime(start_date, '%Y%m%d')
  dt_end = datetime.strptime(end_date, '%Y%m%d')
  dt_addition = dt_start + relativedelta(months=interval)
  
  #算出した年月が終了日より未来の場合は999999を返却
  if dt_addition > dt_end:
    return DATE_INIT_STR_VAL
  else:
    ret_date = dt_addition.strftime('%Y%m%d')
    return ret_date[0:6]

#******************************************************************************
# * 関数名 | make_eval_num(start_date, end_date, interval) 
# * 概要   | 開始日、終了日、間隔をもとに評価回数を算出して返却
# * 引数   | start_date：開始日、end_date：終了日、interval：間隔
# * 戻り値 | 算出した評価回数
# * 詳細   | 開始日、終了日、間隔をもとに評価回数を算出して返却 
# ******************************************************************************
def make_eval_num(start_date, end_date, interval) :
  dt_start = datetime.strptime(start_date, '%Y%m%d')
  dt_end = datetime.strptime(end_date, '%Y%m%d')
  delta = (( dt_end.year - dt_start.year )*12 + ( dt_end.month - dt_start.month )) + 1
  
  return round(delta / interval)

#******************************************************************************
# * 関数名 | get_goal_period_index(period_id) 
# * 概要   | 目標情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく目標情報
# * 詳細   | PERIOD_ID-indexに一致する目標情報を取得して返却 
# ******************************************************************************
def get_goal_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL)
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  return response['Items']

#******************************************************************************
# * 関数名 | update_goal_period_name(goal_id, period_name) 
# * 概要   | 目標情報の年度名称を更新
# * 引数   | goal_id：目標ID、period_name：年度名称
# * 戻り値 | なし
# * 詳細   | 目標IDに一致する年度名称を更新 
# ******************************************************************************
def update_goal_period_info(goal_id, period_name) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL)
  
  #システム日付(ミリ秒)
  now = datetime.now()
  update_at = now.strftime('%Y%m%d%H%M%S')
  
  table.update_item(
    Key= {'GOAL_ID': goal_id},
    UpdateExpression='set PERIOD_NAME = :period_name, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':period_name' : period_name,
        ':update_at' : update_at,
    }
  )
  return

#******************************************************************************
# * 関数名 | get_goal_grade_period_index(period_id) 
# * 概要   | 目標等級情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する目標等級情報を取得して返却 
# ******************************************************************************
def get_goal_grade_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_GRADE)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | update_goal_grade_period_info(goal_id, grade_id, period_name) 
# * 概要   | 目標等級情報の年度名称を更新
# * 引数   | goal_id：目標ID、grade_id：等級ID、period_name：年度名称
# * 戻り値 | なし
# * 詳細   | 目標ID、等級IDに一致する年度名称を更新 
# ******************************************************************************
def update_goal_grade_period_info(goal_id, grade_id, period_name) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_GRADE)
  
  #システム日付(ミリ秒)
  now = datetime.now()
  update_at = now.strftime('%Y%m%d%H%M%S')
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'GRADE_ID': grade_id},
    UpdateExpression='set PERIOD_NAME = :period_name, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':period_name' : period_name,
        ':update_at' : update_at,
    }
  )
  return

#******************************************************************************
# * 関数名 | get_goal_user_period_index(period_id) 
# * 概要   | 目標ユーザー情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する目標ユーザー情報を取得して返却 
# ******************************************************************************
def get_goal_user_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | update_goal_user(eval_rate_dto) 
# * 概要   | 目標ユーザー情報の比率更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、period_name：年度名称、
#            period_start_date：評価開始日、period_end_date：評価終了日、goal_interval：評価間隔
#            eval_month_dto：評価年月DTO
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報の比率情報を更新 
# ******************************************************************************
def update_goal_user(goal_id, user_id, period_name, period_start_date, period_end_date, goal_interval, eval_month_dto) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  
  #システム日付(ミリ秒)
  now = datetime.now()
  update_at = now.strftime('%Y%m%d%H%M%S')
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set PERIOD_NAME = :period_name, ' + 
                        'PERIOD_START_DATE = :period_start_date, ' + 
                        'PERIOD_END_DATE = :period_end_date, ' + 
                        'GOAL_INTERVAL = :goal_interval, ' + 
                        'EVAL_MONTH_1 = :eval_month_1, ' + 
                        'EVAL_MONTH_2 = :eval_month_2, ' + 
                        'EVAL_MONTH_3 = :eval_month_3, ' + 
                        'EVAL_MONTH_4 = :eval_month_4, ' + 
                        'EVAL_MONTH_5 = :eval_month_5, ' + 
                        'EVAL_MONTH_6 = :eval_month_6, ' + 
                        'EVAL_MONTH_7 = :eval_month_7, ' + 
                        'EVAL_MONTH_8 = :eval_month_8, ' + 
                        'EVAL_MONTH_9 = :eval_month_9, ' + 
                        'EVAL_MONTH_10 = :eval_month_10, ' + 
                        'EVAL_MONTH_11 = :eval_month_11, ' + 
                        'EVAL_MONTH_12 = :eval_month_12, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':period_name' : period_name,
        ':period_start_date' : period_start_date,
        ':period_end_date' : period_end_date,
        ':goal_interval' : goal_interval,
        ':eval_month_1' : eval_month_dto[0]['EVAL_MONTH_1'],
        ':eval_month_2' : eval_month_dto[0]['EVAL_MONTH_2'],
        ':eval_month_3' : eval_month_dto[0]['EVAL_MONTH_3'],
        ':eval_month_4' : eval_month_dto[0]['EVAL_MONTH_4'],
        ':eval_month_5' : eval_month_dto[0]['EVAL_MONTH_5'],
        ':eval_month_6' : eval_month_dto[0]['EVAL_MONTH_6'],
        ':eval_month_7' : eval_month_dto[0]['EVAL_MONTH_7'],
        ':eval_month_8' : eval_month_dto[0]['EVAL_MONTH_8'],
        ':eval_month_9' : eval_month_dto[0]['EVAL_MONTH_9'],
        ':eval_month_10' : eval_month_dto[0]['EVAL_MONTH_10'],
        ':eval_month_11' : eval_month_dto[0]['EVAL_MONTH_11'],
        ':eval_month_12' : eval_month_dto[0]['EVAL_MONTH_12'],
        ':update_at' : update_at,
    }
  )
  return

#******************************************************************************
# * 関数名 | edit_goal_make_status(organization_key, goal_make_status) 
# * 概要   | 目標作成状態更新関数
# * 引数   | organization_key：組織キー、goal_make_status：1:実行中 2:実行失敗 9:実行停止
# * 戻り値 | なし
# * 詳細   | 組織キーに一致する目標作成状態を更新 
# ******************************************************************************
def edit_goal_make_status(organization_key, goal_make_status) :
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  table = dynamo_resource.Table(TABLE_NAME_ORGANIZATION)
  table.update_item(
    Key= {'ORGANIZATION_KEY': organization_key},
    UpdateExpression='set GOAL_MAKE_STATUS = :status, ' +          
                        'UPDATED_AT = :uat',
    ExpressionAttributeValues={
        ':status' : goal_make_status,
        ':uat' : system_date,
    }
  )


