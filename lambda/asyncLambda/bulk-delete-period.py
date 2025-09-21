import boto3
import datetime
import time
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime
from dateutil.relativedelta import relativedelta 

dynamo_resource = boto3.resource('dynamodb')

TABLE_NAME_PERIOD = 'Period'
TABLE_NAME_GOAL = 'Goal'
TABLE_NAME_EVALUATION = 'Evaluation'
TABLE_NAME_TODO = 'Todo'
TABLE_NAME_GOAL_USER = 'GoalUser'
TABLE_NAME_GOAL_CONTENT = 'GoalContent'
TABLE_NAME_GOAL_CHALLENGE = 'GoalChallenge'
TABLE_NAME_GOAL_ACTION_POINT = 'GoalActionPoint'
TABLE_NAME_GOAL_ACTION_TOTAL = 'GoalActionTotal'
TABLE_NAME_ORGANIZATION = 'Organization'
TABLE_NAME_GOAL_GRADE = 'GoalGrade'

EXEC_RUN = '1'  #実行中
EXEC_STOP = '9' #実行停止
EXEC_FAIL = '2' #実行失敗

def error(lambdaName, errorMsg):
  loggingDateStr=(datetime.now()).strftime('%Y/%m/%d %H:%M:%S')
  print(loggingDateStr + " " + lambdaName + " [error] " + errorMsg)
  return

#******************************************************************************
# * 関数名 | bulk-delete-period
# * 概要   | 年度情報一括削除
# * 引数   | 年度ID
# * 戻り値 | なし
# * 詳細   | 引数の値をもとに、年度テーブルのデータを一括削除
# ******************************************************************************
def lambda_handler(event, context):
  organization_key = event['ORGANIZATION_KEY']
  try:    
    period_id = event['PERIOD_ID']
    
    #目標作成状態更新(1:実行中)
    edit_goal_make_status(organization_key, EXEC_RUN)

    #年度をキーとして、評価情報を取得
    evaluation_data = get_goaluser_period_index(period_id)
    for evaluation_row in evaluation_data:
      if evaluation_row['PERIOD_ID'] == period_id :
        #該当の評価情報を削除
        delete_goal_user(evaluation_row['GOAL_ID'], evaluation_row['USER_ID'])
        delete_goal_content(evaluation_row['GOAL_ID'], evaluation_row['USER_ID'])
        delete_goal_challenge(evaluation_row['GOAL_ID'], evaluation_row['USER_ID'])
        delete_goal_action_point(evaluation_row['GOAL_ID'], evaluation_row['USER_ID'])
        delete_goal_action_total(evaluation_row['GOAL_ID'], evaluation_row['USER_ID'])
        
        #該当のTODOを削除
        delete_todo(evaluation_row['GOAL_ID'], evaluation_row['USER_ID'])
    
    #年度をキーとして、目標情報を取得
    goal_data = get_goal_period_index(period_id)
    for goal_row in goal_data:
      if goal_row['PERIOD_ID'] == period_id :
        #該当の目標情報を削除
        delete_goal(goal_row['GOAL_ID'])
    
    #年度をキーとして、目標等級情報を取得
    goal_grade_data = get_goal_grade_period_index(period_id)
    for goal_grade_row in goal_grade_data:
      if goal_grade_row['PERIOD_ID'] == period_id :
        #該当の目標等級情報を削除
        delete_goal_grade(goal_grade_row['GOAL_ID'], goal_grade_row['GRADE_ID'])
    
    #目標作成状態更新(9:実行停止)
    edit_goal_make_status(organization_key, EXEC_STOP)
        
  except Exception as e:
    #目標作成状態更新(2:実行失敗)
    edit_goal_make_status(organization_key, EXEC_FAIL)
    error("bulk-delete-period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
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
# * 関数名 | get_goal_period_index(period_id) 
# * 概要   | 目標情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく、目標情報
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
# * 関数名 | delete_goal(goal_id) 
# * 概要   | 目標情報削除関数
# * 引数   | goal_id：目標ID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標情報を削除 
# ******************************************************************************
def delete_goal(goal_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
    },
  )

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
# * 関数名 | delete_goal_grade(goal_id, grade_id) 
# * 概要   | 目標ユーザー情報削除関数
# * 引数   | goal_id：目標ID、grade_id：等級ID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標等級情報を削除 
# ******************************************************************************
def delete_goal_grade(goal_id, grade_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_GRADE)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "GRADE_ID": grade_id
    },
  )

#******************************************************************************
# * 関数名 | delete_todo(goal_id, user_id) 
# * 概要   | 目標情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザIDID
# * 戻り値 | なし
# * 詳細   | 主キーに一致するTODO情報を削除 
# ******************************************************************************
def delete_todo(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME_TODO)
  todo_id = goal_id + user_id
  #自己評価
  table.delete_item(
    Key={
      "TODO_ID": todo_id,
      "TODO_EVAL_KBN": 'SELF',
    },
  )
  #一次評価
  table.delete_item(
    Key={
      "TODO_ID": todo_id,
      "TODO_EVAL_KBN": 'FIRST',
    },
  )
  #二次評価
  table.delete_item(
    Key={
      "TODO_ID": todo_id,
      "TODO_EVAL_KBN": 'SECOND',
    },
  )

#******************************************************************************
# * 関数名 | delete_goal_user(goal_id, user_id) 
# * 概要   | 目標ユーザー情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標ユーザー情報を削除 
# ******************************************************************************
def delete_goal_user(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | delete_goal_content(goal_id, user_id) 
# * 概要   | 目標内容情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標内容情報を削除 
# ******************************************************************************
def delete_goal_content(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_CONTENT)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | delete_goal_challenge(goal_id, user_id) 
# * 概要   | 目標チャレンジ情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標チャレンジ情報を削除 
# ******************************************************************************
def delete_goal_challenge(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_CHALLENGE)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | delete_goal_action_point(goal_id, user_id) 
# * 概要   | 目標行動点数情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標行動点数情報を削除 
# ******************************************************************************
def delete_goal_action_point(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_ACTION_POINT)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | delete_goal_action_total(goal_id, user_id) 
# * 概要   | 目標行動合計情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標行動合計情報を削除 
# ******************************************************************************
def delete_goal_action_total(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_ACTION_TOTAL)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | get_goaluser_period_index(period_id) 
# * 概要   | 目標ユーザー情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する評価情報を取得して返却 
# ******************************************************************************
def get_goaluser_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

