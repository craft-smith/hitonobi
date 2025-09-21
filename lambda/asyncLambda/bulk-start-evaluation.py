import boto3
import datetime
import time
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime
from dateutil.relativedelta import relativedelta 

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME_PERIOD = 'Period'
TABLE_NAME_ORGANIZATION = 'Organization'
TABLE_NAME_GOAL_USER = 'GoalUser'
TABLE_NAME_TODO = 'Todo'
DATE_INIT_STR_VAL = '999999'
GOAL_EMPTY_STRING = '入力なし'
SCORE_INIT_STR_VAL = '-999999'
TOTAL_SCORE_INIT_STR_VAL = '0'
TODO_REQUEST_COMMENT_SELF = '【PERIOD_NAME】YYYY年MM月の自己評価を実施してください。'
TODO_EVAL_NO_COMPLETE = 0

#年度状態 目標作成
PERIOD_STATUS_MAKE_GOAL = '1'
#年度状態 評価中
PERIOD_STATUS_EVAL_DURING = '2'
#年度状態 評価確定
PERIOD_STATUS_EVAL_COMPLETE = '3'

EXEC_RUN = '1'  #実行中
EXEC_STOP = '9' #実行停止
EXEC_FAIL = '2' #実行失敗

def error(lambdaName, errorMsg):
  loggingDateStr=(datetime.now()).strftime('%Y/%m/%d %H:%M:%S')
  print(loggingDateStr + " " + lambdaName + " [error] " + errorMsg)
  return

#******************************************************************************
# * 関数名 | bulk-start-evaluation
# * 概要   | 評価情報一括登録
# * 引数   | 年度ID、部署キー、ユーザランク
# * 戻り値 | なし
# * 詳細   | 引数の値をもとに、評価テーブルにデータを一括登録
# ******************************************************************************
def lambda_handler(event, context):
  organization_key = event['ORGANIZATION_KEY']
  try:
    #目標作成状態更新(1:実行中)
    edit_goal_make_status(organization_key, EXEC_RUN)
    
    period_id = event['PERIOD_ID']
    
    #年度情報取得
    period_data = get_period_primary(period_id)
    #評価情報取得
    eval_data = get_evaluation_primary(period_id)
    
    #年度状態チェック
    if period_data[0]['PERIOD_STATUS'] != PERIOD_STATUS_MAKE_GOAL:
      #状態が「1:目標作成」の場合でない場合、目標作成状態を更新(9:実行停止)して処理終了
      edit_goal_make_status(organization_key, EXEC_STOP)
      return
      
    if len(eval_data) > 0:
      #年度情報更新
      update_period(period_id)
      
      #システム日付(ミリ秒)
      now = datetime.now()
      system_date = now.strftime('%Y%m%d%H%M%S')
      system_ymd = now.strftime('%Y%m%d')
      
      interval = int(period_data[0]['GOAL_INTERVAL']) - 1 
      dt_start = datetime.strptime(period_data[0]['PERIOD_START_DATE'], '%Y%m%d')
      dt_addition = dt_start + relativedelta(months=interval)

      ret_yyyy = dt_addition.strftime('%Y')
      ret_mm = dt_addition.strftime('%m')
      
      #TODO依頼文言作成
      request_comment_self = TODO_REQUEST_COMMENT_SELF
      request_comment_self = request_comment_self.replace('PERIOD_NAME', period_data[0]['PERIOD_NAME'])
      request_comment_self = request_comment_self.replace('YYYY', ret_yyyy)
      request_comment_self = request_comment_self.replace('MM', ret_mm)
      
      for eval_row in eval_data:
        #評価テーブル更新
        update_goal_user(eval_row['GOAL_ID'], eval_row['USER_ID'], system_date)
        #TODOテーブル作成
        entry_todo(eval_row['GOAL_ID'], eval_row['USER_ID'], period_id, system_ymd, system_date, request_comment_self, TODO_EVAL_NO_COMPLETE)
  
    #目標作成状態更新(9:実行停止)
    edit_goal_make_status(organization_key, EXEC_STOP)
  
  except Exception as e:
    #目標作成状態更新(2:実行失敗)
    edit_goal_make_status(organization_key, EXEC_FAIL)
    error("bulk-start-evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
  return

#******************************************************************************
# * 関数名 | entry_todo(goal_id, user_id) 
# * 概要   | ToDoテーブル作成関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、system_ymd：発信日、system_date：システム日付、request_comment_self：依頼文言、eval_no_complete：評価完了No.
# * 戻り値 | なし
# * 詳細   | ToDoデータ作成 
# ******************************************************************************
def entry_todo(goal_id, user_id, period_id, system_ymd, system_date, request_comment_self, eval_no_complete) :
  
  #削除処理
  table = dynamo_resource.Table(TABLE_NAME_TODO)
  table.delete_item(
    Key={
      "TODO_ID": goal_id + user_id,
      "TODO_EVAL_KBN": 'SELF'
    },
  )
  
  #登録処理
  item = {
    'TODO_ID': goal_id + user_id,
    'TODO_EVAL_KBN': 'SELF',
    'TODO_USER_ID': user_id,
    'TODO_SEND_DATE': system_ymd,
    'TODO_REQUEST_COMMENT': request_comment_self,
    'GOAL_ID': goal_id,
    'USER_ID': user_id,
    'PERIOD_ID' : period_id,
    'EVAL_NO_COMPLETE' : eval_no_complete,
    'CREATED_AT': system_date,
    'UPDATED_AT': system_date,
  }
  table.put_item(Item=item)
  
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
  
#******************************************************************************
# * 関数名 | update_goal_user(goal_id, user_id) 
# * 概要   | 目標ユーザーテーブル更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID
# * 戻り値 | なし
# * 詳細   | 評価データの状態を「1:自己評価待ち」に更新
# ******************************************************************************
def update_goal_user(goal_id, user_id, system_date) :
  
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set EVAL_STATUS = :eval_status, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':eval_status' : '1', # 1:自己評価待ち
        ':update_at' : system_date,
    }
  )
  return

#******************************************************************************
# * 関数名 | update_period(period_id) 
# * 概要   | 評価テーブル更新関数
# * 引数   | period_id：年度ID
# * 戻り値 | なし
# * 詳細   | 年度データの状態を「2:評価中」に更新
# ******************************************************************************
def update_period(period_id) :
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  table = dynamo_resource.Table(TABLE_NAME_PERIOD)
  table.update_item(
    Key= {'PERIOD_ID': period_id},
    UpdateExpression='set PERIOD_STATUS = :period_status, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':period_status' : '2', # 2:評価中
        ':update_at' : system_date,
    }
  )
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
# * 関数名 | get_evaluation_primary(period_id) 
# * 概要   | 評価情報取得関数(インデックス)
# * 引数   | period_id：年度ID
# * 戻り値 | 年度IDに紐づく評価情報情報
# * 詳細   | 年度IDに一致する評価情報を取得して返却 
# ******************************************************************************
def get_evaluation_primary(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id)
  )
  return response['Items']
