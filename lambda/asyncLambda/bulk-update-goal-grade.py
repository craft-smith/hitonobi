import boto3
import datetime
import time
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime
from dateutil.relativedelta import relativedelta 

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME_ORGANIZATION = 'Organization'
TABLE_NAME_GOAL_GRADE = 'GoalGrade'
TABLE_NAME_GOAL_USER = 'GoalUser'

DATE_INIT_STR_VAL = '999999'
GOAL_EMPTY_STRING = '入力なし'
SCORE_INIT_STR_VAL = '-999999'
TOTAL_SCORE_INIT_STR_VAL = '0'

EXEC_RUN = '1'  #実行中
EXEC_STOP = '9' #実行停止
EXEC_FAIL = '2' #実行失敗

def error(lambdaName, errorMsg):
  loggingDateStr=(datetime.now()).strftime('%Y/%m/%d %H:%M:%S')
  print(loggingDateStr + " " + lambdaName + " [error] " + errorMsg)
  return

#******************************************************************************
# * 関数名 | bulk-update-goal-grade
# * 概要   | 評価情報一括更新
# * 引数   | 目標ID、等級ID、年度ID、部署キー
# * 戻り値 | なし
# * 詳細   | 引数の値をもとに目標等級データを取得し、等級IDに一致する評価テーブルのデータを一括更新
# ******************************************************************************
def lambda_handler(event, context):
  organization_key = event['ORGANIZATION_KEY']
  try:
    #目標作成状態更新(1:実行中)
    edit_goal_make_status(organization_key, EXEC_RUN)
    
    goal_id = event['GOAL_ID']
    grade_id = event['GRADE_ID']
    period_id = event['PERIOD_ID']
    department_key = event['DEPARTMENT_KEY']
    
    #目標等級情報取得
    goal_grade_data = get_goal_grade(goal_id, grade_id)
    #目標ユーザー情報取得
    goal_user_data = get_goal_user_period_index(period_id)
    #目標ユーザー情報が存在する場合、引数の部署キーと等級IDに一致する目標ユーザ情報を更新
    for goal_user_row in goal_user_data:
      if goal_user_row['DEPARTMENT_KEY'] == department_key and goal_user_row['GRADE_ID'] == grade_id:
        #目標ユーザー情報削除
        delete_goal_user(goal_user_row['GOAL_ID'], goal_user_row['USER_ID'])
        #目標ユーザー情報更新
        update_goal_user(goal_user_row['GOAL_ID'], goal_user_row['USER_ID'], goal_user_row, goal_grade_data[0])
        
    #目標作成状態更新(9:実行停止)
    edit_goal_make_status(organization_key, EXEC_STOP)
  
  except Exception as e:
    #目標作成状態更新(2:実行失敗)
    edit_goal_make_status(organization_key, EXEC_FAIL)
    error("bulk-update-goal-grade", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
  return
 
 #******************************************************************************
# * 関数名 | update_goal_user(goal_id, user_id, goal_user_dto, goal_grade_dto) 
# * 概要   | 目標ユーザーテーブル更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、goal_user_dto：目標ユーザーDTO、goal_grade_dto：目標等級DTO
# * 戻り値 | なし
# * 詳細   | 目標ユーザーデータを更新 
# ******************************************************************************
def update_goal_user(goal_id, user_id, goal_user_dto, goal_grade_dto) :
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': goal_id,
    'USER_ID': user_id,
    'ORGANIZATION_KEY': goal_user_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': goal_user_dto['PERIOD_ID'],
    'PERIOD_NAME': goal_user_dto['PERIOD_NAME'],
    'PERIOD_START_DATE': goal_user_dto['PERIOD_START_DATE'],
    'PERIOD_END_DATE': goal_user_dto['PERIOD_END_DATE'],
    'GOAL_INTERVAL': goal_user_dto['GOAL_INTERVAL'],
    'DEPARTMENT_KEY': goal_user_dto['DEPARTMENT_KEY'],
    'DEPARTMENT_NAME': goal_user_dto['DEPARTMENT_NAME'],
    'USER_RANK': goal_user_dto['USER_RANK'],
    'POSITION_NAME': goal_user_dto['POSITION_NAME'],
    'USER_NAME': goal_user_dto['USER_NAME'],
    'USER_NAME_FURIGANA': goal_user_dto['USER_NAME_FURIGANA'],
    'USER_AVATER': goal_user_dto['USER_AVATER'],
    'GRADE_ID': goal_user_dto['GRADE_ID'],
    'EVAL_STATUS': goal_user_dto['EVAL_STATUS'], 
    'GOAL_EDIT_FLG': goal_user_dto['GOAL_EDIT_FLG'],
    'EVAL_NUM': goal_user_dto['EVAL_NUM'],
    'EVAL_NO_COMPLETE_SELF': goal_user_dto['EVAL_NO_COMPLETE_SELF'],
    'EVAL_NO_COMPLETE_FIRST': goal_user_dto['EVAL_NO_COMPLETE_FIRST'],
    'EVAL_NO_COMPLETE_SECOND': goal_user_dto['EVAL_NO_COMPLETE_SECOND'],
    
    #目標等級の値を使用して更新
    'TOTAL_GOAL_TITLE_1': goal_grade_dto['TOTAL_GOAL_TITLE_1'],
    'TOTAL_GOAL_TITLE_2': goal_grade_dto['TOTAL_GOAL_TITLE_2'],
    'TOTAL_GOAL_TITLE_3': goal_grade_dto['TOTAL_GOAL_TITLE_3'],
    'HUMAN_POWER_TITLE': goal_grade_dto['HUMAN_POWER_TITLE'],
    'CHALLENGE_GOAL_TITLE': goal_grade_dto['CHALLENGE_GOAL_TITLE'],
    'TOTAL_TARGET_TITLE': goal_grade_dto['TOTAL_TARGET_TITLE'],
    'COMMENT_TITLE': goal_grade_dto['COMMENT_TITLE'],
    'LAST_CONFIRM_TITLE': goal_grade_dto['LAST_CONFIRM_TITLE'],
    'CHALLENGE_GOAL_GUIDE': goal_grade_dto['CHALLENGE_GOAL_GUIDE'],
    'TASK_SELF_TITLE_1': goal_grade_dto['TASK_SELF_TITLE_1'],
    'TASK_SELF_TITLE_2': goal_grade_dto['TASK_SELF_TITLE_2'],
    'TASK_SELF_TITLE_3': goal_grade_dto['TASK_SELF_TITLE_3'],
    'TASK_MANAGE_TITLE_1': goal_grade_dto['TASK_MANAGE_TITLE_1'],
    'TASK_MANAGE_TITLE_2': goal_grade_dto['TASK_MANAGE_TITLE_2'],
    'TASK_MANAGE_TITLE_3': goal_grade_dto['TASK_MANAGE_TITLE_3'],
    'HUMAN_POWER_RATE': goal_grade_dto['HUMAN_POWER_RATE'],
    'CHALLENGE_GOAL_RATE': goal_grade_dto['CHALLENGE_GOAL_RATE'],
    
    'ACT_EMT_1_ID': goal_grade_dto['ACT_EMT_1_ID'],
    'ACT_EMT_1_NAME': goal_grade_dto['ACT_EMT_1_NAME'],
    'ACT_EMT_1_CONTENT1': goal_grade_dto['ACT_EMT_1_CONTENT1'],
    'ACT_EMT_1_CONTENT2': goal_grade_dto['ACT_EMT_1_CONTENT2'],
    'ACT_EMT_1_WEIGHT1': str(goal_grade_dto['ACT_EMT_1_WEIGHT1']),
    'ACT_EMT_1_WEIGHT2': str(goal_grade_dto['ACT_EMT_1_WEIGHT2']),
    
    'ACT_EMT_2_ID': goal_grade_dto['ACT_EMT_2_ID'],
    'ACT_EMT_2_NAME': goal_grade_dto['ACT_EMT_2_NAME'],
    'ACT_EMT_2_CONTENT1': goal_grade_dto['ACT_EMT_2_CONTENT1'],
    'ACT_EMT_2_CONTENT2': goal_grade_dto['ACT_EMT_2_CONTENT2'],
    'ACT_EMT_2_WEIGHT1': str(goal_grade_dto['ACT_EMT_2_WEIGHT1']),
    'ACT_EMT_2_WEIGHT2': str(goal_grade_dto['ACT_EMT_2_WEIGHT2']),
    
    'ACT_EMT_3_ID': goal_grade_dto['ACT_EMT_3_ID'],
    'ACT_EMT_3_NAME': goal_grade_dto['ACT_EMT_3_NAME'],
    'ACT_EMT_3_CONTENT1': goal_grade_dto['ACT_EMT_3_CONTENT1'],
    'ACT_EMT_3_CONTENT2': goal_grade_dto['ACT_EMT_3_CONTENT2'],
    'ACT_EMT_3_WEIGHT1': str(goal_grade_dto['ACT_EMT_3_WEIGHT1']),
    'ACT_EMT_3_WEIGHT2': str(goal_grade_dto['ACT_EMT_3_WEIGHT2']),
    
    'ACT_EMT_4_ID': goal_grade_dto['ACT_EMT_4_ID'],
    'ACT_EMT_4_NAME': goal_grade_dto['ACT_EMT_4_NAME'],
    'ACT_EMT_4_CONTENT1': goal_grade_dto['ACT_EMT_4_CONTENT1'],
    'ACT_EMT_4_CONTENT2': goal_grade_dto['ACT_EMT_4_CONTENT2'],
    'ACT_EMT_4_WEIGHT1': str(goal_grade_dto['ACT_EMT_4_WEIGHT1']),
    'ACT_EMT_4_WEIGHT2': str(goal_grade_dto['ACT_EMT_4_WEIGHT2']),
    
    'ACT_EMT_5_ID': goal_grade_dto['ACT_EMT_5_ID'],
    'ACT_EMT_5_NAME': goal_grade_dto['ACT_EMT_5_NAME'],
    'ACT_EMT_5_CONTENT1': goal_grade_dto['ACT_EMT_5_CONTENT1'],
    'ACT_EMT_5_CONTENT2': goal_grade_dto['ACT_EMT_5_CONTENT2'],
    'ACT_EMT_5_WEIGHT1': str(goal_grade_dto['ACT_EMT_5_WEIGHT1']),
    'ACT_EMT_5_WEIGHT2': str(goal_grade_dto['ACT_EMT_5_WEIGHT2']),
    
    'ACT_EMT_6_ID': goal_grade_dto['ACT_EMT_6_ID'],
    'ACT_EMT_6_NAME': goal_grade_dto['ACT_EMT_6_NAME'],
    'ACT_EMT_6_CONTENT1': goal_grade_dto['ACT_EMT_6_CONTENT1'],
    'ACT_EMT_6_CONTENT2': goal_grade_dto['ACT_EMT_6_CONTENT2'],
    'ACT_EMT_6_WEIGHT1': str(goal_grade_dto['ACT_EMT_6_WEIGHT1']),
    'ACT_EMT_6_WEIGHT2': str(goal_grade_dto['ACT_EMT_6_WEIGHT2']),
    
    'ACT_EMT_GOAL_VAL': str(goal_grade_dto['ACT_EMT_GOAL_VAL']),
    
    'CHG_GOAL_1_CONTENT': goal_grade_dto['CHG_GOAL_1_CONTENT'],
    'CHG_GOAL_1_GOAL_VAL': str(goal_grade_dto['CHG_GOAL_1_GOAL_VAL']),
    'CHG_GOAL_1_WEIGHT': str(goal_grade_dto['CHG_GOAL_1_WEIGHT']),
    'CHG_GOAL_2_CONTENT': goal_grade_dto['CHG_GOAL_2_CONTENT'],
    'CHG_GOAL_2_GOAL_VAL': str(goal_grade_dto['CHG_GOAL_2_GOAL_VAL']),
    'CHG_GOAL_2_WEIGHT': str(goal_grade_dto['CHG_GOAL_2_WEIGHT']),
    'CHG_GOAL_3_CONTENT': goal_grade_dto['CHG_GOAL_3_CONTENT'],
    'CHG_GOAL_3_GOAL_VAL': str(goal_grade_dto['CHG_GOAL_3_GOAL_VAL']),
    'CHG_GOAL_3_WEIGHT': str(goal_grade_dto['CHG_GOAL_3_WEIGHT']),
    'CHG_GOAL_4_CONTENT': goal_grade_dto['CHG_GOAL_4_CONTENT'],
    'CHG_GOAL_4_GOAL_VAL': str(goal_grade_dto['CHG_GOAL_4_GOAL_VAL']),
    'CHG_GOAL_4_WEIGHT': str(goal_grade_dto['CHG_GOAL_4_WEIGHT']),
    
    'FIRST_USER_ID': goal_user_dto['FIRST_USER_ID'],
    'FIRST_USER_NAME': goal_user_dto['FIRST_USER_NAME'],
    'SECOND_USER_ID': goal_user_dto['SECOND_USER_ID'],
    'SECOND_USER_NAME': goal_user_dto['SECOND_USER_NAME'],
    'EVAL_MONTH_1': goal_user_dto['EVAL_MONTH_1'],
    'EVAL_MONTH_2': goal_user_dto['EVAL_MONTH_2'],
    'EVAL_MONTH_3': goal_user_dto['EVAL_MONTH_3'],
    'EVAL_MONTH_4': goal_user_dto['EVAL_MONTH_4'],
    'EVAL_MONTH_5': goal_user_dto['EVAL_MONTH_5'],
    'EVAL_MONTH_6': goal_user_dto['EVAL_MONTH_6'],
    'EVAL_MONTH_7': goal_user_dto['EVAL_MONTH_7'],
    'EVAL_MONTH_8': goal_user_dto['EVAL_MONTH_8'],
    'EVAL_MONTH_9': goal_user_dto['EVAL_MONTH_9'],
    'EVAL_MONTH_10': goal_user_dto['EVAL_MONTH_10'],
    'EVAL_MONTH_11': goal_user_dto['EVAL_MONTH_11'],
    'EVAL_MONTH_12': goal_user_dto['EVAL_MONTH_12'],
    'EVAL_COMMENT': goal_user_dto['EVAL_COMMENT'],
    'HUMAN_POWER_SCORE': goal_user_dto['HUMAN_POWER_SCORE'],
    'CHALLENGE_GOAL_SCORE': goal_user_dto['CHALLENGE_GOAL_SCORE'],
    'EVALUATION_SCORE': goal_user_dto['EVALUATION_SCORE'],
    'LAST_INTERVIEW_DATE': goal_user_dto['LAST_INTERVIEW_DATE'],
    
    'CREATED_AT': system_date,
    'UPDATED_AT': system_date,
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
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
# * 関数名 | get_goal_grade(goal_id, grade_id) 
# * 概要   | 目標等級情報取得関数
# * 引数   | goal_id：目標ID、grade_id：等級ID
# * 戻り値 | 主キーに紐づく目標等級情報
# * 詳細   | 主キーに一致する目標等級情報を取得して返却 
# ******************************************************************************
def get_goal_grade(goal_id, grade_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_GRADE)
  
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('GRADE_ID').eq(grade_id),
    ScanIndexForward = True
  )
  
  return response['Items']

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