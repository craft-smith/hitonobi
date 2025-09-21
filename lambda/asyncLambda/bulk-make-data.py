import boto3
import datetime
import time
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime
from dateutil.relativedelta import relativedelta 

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME_ORGANIZATION = 'Organization'
TABLE_NAME_EVALUATION = 'Evaluation'
TABLE_NAME_GOAL_USER = 'GoalUser'
TABLE_NAME_GOAL_CONTENT = 'GoalContent'
TABLE_NAME_GOAL_CHALLENGE = 'GoalChallenge'
TABLE_NAME_GOAL_ACTION_POINT = 'GoalActionPoint'
TABLE_NAME_GOAL_ACTION_TOTAL = 'GoalActionTotal'

EXEC_RUN = '1'  #実行中
EXEC_STOP = '9' #実行停止
EXEC_FAIL = '2' #実行失敗

USE_IN = '1' #使用中

def error(lambdaName, errorMsg):
  loggingDateStr=(datetime.now()).strftime('%Y/%m/%d %H:%M:%S')
  print(loggingDateStr + " " + lambdaName + " [error] " + errorMsg)
  return

#******************************************************************************
# * 関数名 | bulk-make-data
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
    
    #旧評価情報取得
    eval_data = get_evaluation_period_index(period_id)
    
    #登録処理
    for eval_row in eval_data:
      entry_goal_user(eval_row)
      entry_goal_content(eval_row)
      entry_goal_challenge(eval_row)
      entry_goal_action_point(eval_row)
      entry_goal_action_total(eval_row)
          
    #目標作成状態更新(9:実行停止)
    edit_goal_make_status(organization_key, EXEC_STOP)
  
  except Exception as e:
    #目標作成状態更新(2:実行失敗)
    edit_goal_make_status(organization_key, EXEC_FAIL)
    error("bulk-copy-period", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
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
# * 関数名 | get_evaluation_period_index(period_id) 
# * 概要   | 評価情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する評価情報を取得して返却 
# ******************************************************************************
def get_evaluation_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_EVALUATION)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | entry_goal_user(eval_dto) 
# * 概要   | 目標ユーザーテーブル作成関数
# * 引数   | eval_dto
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_user(eval_dto) :
    
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': eval_dto['GOAL_ID'],
    'USER_ID': eval_dto['USER_ID'],
    'ORGANIZATION_KEY': eval_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': eval_dto['PERIOD_ID'],
    'PERIOD_NAME': eval_dto['PERIOD_NAME'],
    'PERIOD_START_DATE': eval_dto['PERIOD_START_DATE'],
    'PERIOD_END_DATE': eval_dto['PERIOD_END_DATE'],
    'GOAL_INTERVAL': eval_dto['GOAL_INTERVAL'],
    'DEPARTMENT_KEY': eval_dto['DEPARTMENT_KEY'],
    'DEPARTMENT_NAME': eval_dto['DEPARTMENT_NAME'],
    'USER_RANK': eval_dto['USER_RANK'],
    'POSITION_NAME': eval_dto['POSITION_NAME'],
    'USER_NAME': eval_dto['USER_NAME'],
    'USER_NAME_FURIGANA': eval_dto['USER_NAME_FURIGANA'],
    'USER_AVATER': eval_dto['USER_AVATER'],
    'GRADE_ID': eval_dto['GRADE_ID'],
    'EVAL_STATUS': eval_dto['EVAL_STATUS'], # 0:評価前 
    'GOAL_EDIT_FLG': eval_dto['GOAL_EDIT_FLG'], # 0:編集許可
    'EVAL_NUM': eval_dto['EVAL_NUM'],
    'EVAL_NO_COMPLETE_SELF': eval_dto['EVAL_NO_COMPLETE_SELF'],
    'EVAL_NO_COMPLETE_FIRST': eval_dto['EVAL_NO_COMPLETE_FIRST'],
    'EVAL_NO_COMPLETE_SECOND': eval_dto['EVAL_NO_COMPLETE_SECOND'],
    
    'TOTAL_GOAL_TITLE_1': eval_dto['TOTAL_GOAL_TITLE_1'],
    'TOTAL_GOAL_TITLE_2': eval_dto['TOTAL_GOAL_TITLE_2'],
    'TOTAL_GOAL_TITLE_3': eval_dto['TOTAL_GOAL_TITLE_3'],
    'HUMAN_POWER_TITLE': eval_dto['HUMAN_POWER_TITLE'],
    'CHALLENGE_GOAL_TITLE': eval_dto['CHALLENGE_GOAL_TITLE'],
    'TOTAL_TARGET_TITLE': eval_dto['TOTAL_TARGET_TITLE'],
    'COMMENT_TITLE': eval_dto['COMMENT_TITLE'],
    'LAST_CONFIRM_TITLE': eval_dto['LAST_CONFIRM_TITLE'],
    'CHALLENGE_GOAL_GUIDE': eval_dto['CHALLENGE_GOAL_GUIDE'],
    'TASK_SELF_TITLE_1': eval_dto['TASK_SELF_TITLE_1'],
    'TASK_SELF_TITLE_2': eval_dto['TASK_SELF_TITLE_2'],
    'TASK_SELF_TITLE_3': eval_dto['TASK_SELF_TITLE_3'],
    'TASK_MANAGE_TITLE_1': eval_dto['TASK_MANAGE_TITLE_1'],
    'TASK_MANAGE_TITLE_2': eval_dto['TASK_MANAGE_TITLE_2'],
    'TASK_MANAGE_TITLE_3': eval_dto['TASK_MANAGE_TITLE_3'],
    'HUMAN_POWER_RATE': eval_dto['HUMAN_POWER_RATE'],
    'CHALLENGE_GOAL_RATE': eval_dto['CHALLENGE_GOAL_RATE'],
    
    'ACT_EMT_1_ID': eval_dto['ACT_EMT_1_ID'],
    'ACT_EMT_1_NAME': eval_dto['ACT_EMT_1_NAME'],
    'ACT_EMT_1_CONTENT1': eval_dto['ACT_EMT_1_CONTENT1'],
    'ACT_EMT_1_CONTENT2': eval_dto['ACT_EMT_1_CONTENT2'],
    'ACT_EMT_1_WEIGHT1': str(eval_dto['ACT_EMT_1_WEIGHT1']),
    'ACT_EMT_1_WEIGHT2': str(eval_dto['ACT_EMT_1_WEIGHT2']),
    
    'ACT_EMT_2_ID': eval_dto['ACT_EMT_2_ID'],
    'ACT_EMT_2_NAME': eval_dto['ACT_EMT_2_NAME'],
    'ACT_EMT_2_CONTENT1': eval_dto['ACT_EMT_2_CONTENT1'],
    'ACT_EMT_2_CONTENT2': eval_dto['ACT_EMT_2_CONTENT2'],
    'ACT_EMT_2_WEIGHT1': str(eval_dto['ACT_EMT_2_WEIGHT1']),
    'ACT_EMT_2_WEIGHT2': str(eval_dto['ACT_EMT_2_WEIGHT2']),
    
    'ACT_EMT_3_ID': eval_dto['ACT_EMT_3_ID'],
    'ACT_EMT_3_NAME': eval_dto['ACT_EMT_3_NAME'],
    'ACT_EMT_3_CONTENT1': eval_dto['ACT_EMT_3_CONTENT1'],
    'ACT_EMT_3_CONTENT2': eval_dto['ACT_EMT_3_CONTENT2'],
    'ACT_EMT_3_WEIGHT1': str(eval_dto['ACT_EMT_3_WEIGHT1']),
    'ACT_EMT_3_WEIGHT2': str(eval_dto['ACT_EMT_3_WEIGHT2']),
    
    'ACT_EMT_4_ID': eval_dto['ACT_EMT_4_ID'],
    'ACT_EMT_4_NAME': eval_dto['ACT_EMT_4_NAME'],
    'ACT_EMT_4_CONTENT1': eval_dto['ACT_EMT_4_CONTENT1'],
    'ACT_EMT_4_CONTENT2': eval_dto['ACT_EMT_4_CONTENT2'],
    'ACT_EMT_4_WEIGHT1': str(eval_dto['ACT_EMT_4_WEIGHT1']),
    'ACT_EMT_4_WEIGHT2': str(eval_dto['ACT_EMT_4_WEIGHT2']),
    
    'ACT_EMT_5_ID': eval_dto['ACT_EMT_5_ID'],
    'ACT_EMT_5_NAME': eval_dto['ACT_EMT_5_NAME'],
    'ACT_EMT_5_CONTENT1': eval_dto['ACT_EMT_5_CONTENT1'],
    'ACT_EMT_5_CONTENT2': eval_dto['ACT_EMT_5_CONTENT2'],
    'ACT_EMT_5_WEIGHT1': str(eval_dto['ACT_EMT_5_WEIGHT1']),
    'ACT_EMT_5_WEIGHT2': str(eval_dto['ACT_EMT_5_WEIGHT2']),
    
    'ACT_EMT_6_ID': eval_dto['ACT_EMT_6_ID'],
    'ACT_EMT_6_NAME': eval_dto['ACT_EMT_6_NAME'],
    'ACT_EMT_6_CONTENT1': eval_dto['ACT_EMT_6_CONTENT1'],
    'ACT_EMT_6_CONTENT2': eval_dto['ACT_EMT_6_CONTENT2'],
    'ACT_EMT_6_WEIGHT1': str(eval_dto['ACT_EMT_6_WEIGHT1']),
    'ACT_EMT_6_WEIGHT2': str(eval_dto['ACT_EMT_6_WEIGHT2']),
    
    'ACT_EMT_GOAL_VAL': str(eval_dto['ACT_EMT_GOAL_VAL']),
    
    'CHG_GOAL_1_CONTENT': eval_dto['CHG_GOAL_1_CONTENT'],
    'CHG_GOAL_1_GOAL_VAL': str(eval_dto['CHG_GOAL_1_GOAL_VAL']),
    'CHG_GOAL_1_WEIGHT': str(eval_dto['CHG_GOAL_1_WEIGHT']),
    
    'CHG_GOAL_2_CONTENT': eval_dto['CHG_GOAL_2_CONTENT'],
    'CHG_GOAL_2_GOAL_VAL': str(eval_dto['CHG_GOAL_2_GOAL_VAL']),
    'CHG_GOAL_2_WEIGHT': str(eval_dto['CHG_GOAL_2_WEIGHT']),
    
    'CHG_GOAL_3_CONTENT': eval_dto['CHG_GOAL_3_CONTENT'],
    'CHG_GOAL_3_GOAL_VAL': str(eval_dto['CHG_GOAL_3_GOAL_VAL']),
    'CHG_GOAL_3_WEIGHT': str(eval_dto['CHG_GOAL_3_WEIGHT']),
    
    'CHG_GOAL_4_CONTENT': eval_dto['CHG_GOAL_4_CONTENT'],
    'CHG_GOAL_4_GOAL_VAL': str(eval_dto['CHG_GOAL_4_GOAL_VAL']),
    'CHG_GOAL_4_WEIGHT': str(eval_dto['CHG_GOAL_4_WEIGHT']),
    
    'FIRST_USER_ID': eval_dto['FIRST_USER_ID'],
    'FIRST_USER_NAME': eval_dto['FIRST_USER_NAME'],
    'SECOND_USER_ID': eval_dto['SECOND_USER_ID'],
    'SECOND_USER_NAME': eval_dto['SECOND_USER_NAME'],
    
    'EVAL_MONTH_1': eval_dto['EVAL_MONTH_1'],
    'EVAL_MONTH_2': eval_dto['EVAL_MONTH_2'],
    'EVAL_MONTH_3': eval_dto['EVAL_MONTH_3'],
    'EVAL_MONTH_4': eval_dto['EVAL_MONTH_4'],
    'EVAL_MONTH_5': eval_dto['EVAL_MONTH_5'],
    'EVAL_MONTH_6': eval_dto['EVAL_MONTH_6'],
    'EVAL_MONTH_7': eval_dto['EVAL_MONTH_7'],
    'EVAL_MONTH_8': eval_dto['EVAL_MONTH_8'],
    'EVAL_MONTH_9': eval_dto['EVAL_MONTH_9'],
    'EVAL_MONTH_10': eval_dto['EVAL_MONTH_10'],
    'EVAL_MONTH_11': eval_dto['EVAL_MONTH_11'],
    'EVAL_MONTH_12': eval_dto['EVAL_MONTH_12'],
    
    'EVAL_COMMENT': eval_dto['EVAL_COMMENT'],
    'HUMAN_POWER_SCORE': eval_dto['HUMAN_POWER_SCORE'],
    'CHALLENGE_GOAL_SCORE': eval_dto['CHALLENGE_GOAL_SCORE'],
    'EVALUATION_SCORE': eval_dto['EVALUATION_SCORE'],
    'LAST_INTERVIEW_DATE': eval_dto['LAST_INTERVIEW_DATE'],
    
    'CREATED_AT': eval_dto['CREATED_AT'],
    'UPDATED_AT': eval_dto['UPDATED_AT'],
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  table.put_item(Item=item)
  
  return

#******************************************************************************
# * 関数名 | entry_goal_content(eval_dto) 
# * 概要   | 目標内容テーブル作成関数
# * 引数   | eval_dto
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_content(eval_dto) :
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': eval_dto['GOAL_ID'],
    'USER_ID': eval_dto['USER_ID'],
    'ORGANIZATION_KEY': eval_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': eval_dto['PERIOD_ID'],
    'DEPARTMENT_KEY': eval_dto['DEPARTMENT_KEY'],
    'USER_RANK': eval_dto['USER_RANK'],
    
    'TOTAL_GOAL_1_CONTENT': eval_dto['TOTAL_GOAL_1_CONTENT'],
    'TOTAL_GOAL_2_CONTENT': eval_dto['TOTAL_GOAL_2_CONTENT'],
    'TOTAL_GOAL_3_CONTENT': eval_dto['TOTAL_GOAL_3_CONTENT'],
    'TASK_SELF_1_CONTENT_1': eval_dto['TASK_SELF_1_CONTENT_1'],
    'TASK_SELF_1_CONTENT_2': eval_dto['TASK_SELF_1_CONTENT_2'],
    'TASK_SELF_1_CONTENT_3': eval_dto['TASK_SELF_1_CONTENT_3'],
    'TASK_SELF_1_CONTENT_4': eval_dto['TASK_SELF_1_CONTENT_4'],
    'TASK_SELF_1_CONTENT_5': eval_dto['TASK_SELF_1_CONTENT_5'],
    'TASK_SELF_1_CONTENT_6': eval_dto['TASK_SELF_1_CONTENT_6'],
    'TASK_SELF_1_CONTENT_7': eval_dto['TASK_SELF_1_CONTENT_7'],
    'TASK_SELF_1_CONTENT_8': eval_dto['TASK_SELF_1_CONTENT_8'],
    'TASK_SELF_1_CONTENT_9': eval_dto['TASK_SELF_1_CONTENT_9'],
    'TASK_SELF_1_CONTENT_10': eval_dto['TASK_SELF_1_CONTENT_10'],
    'TASK_SELF_1_CONTENT_11': eval_dto['TASK_SELF_1_CONTENT_11'],
    'TASK_SELF_1_CONTENT_12': eval_dto['TASK_SELF_1_CONTENT_12'],
    'TASK_SELF_2_CONTENT_1': eval_dto['TASK_SELF_2_CONTENT_1'],
    'TASK_SELF_2_CONTENT_2': eval_dto['TASK_SELF_2_CONTENT_2'],
    'TASK_SELF_2_CONTENT_3': eval_dto['TASK_SELF_2_CONTENT_3'],
    'TASK_SELF_2_CONTENT_4': eval_dto['TASK_SELF_2_CONTENT_4'],
    'TASK_SELF_2_CONTENT_5': eval_dto['TASK_SELF_2_CONTENT_5'],
    'TASK_SELF_2_CONTENT_6': eval_dto['TASK_SELF_2_CONTENT_6'],
    'TASK_SELF_2_CONTENT_7': eval_dto['TASK_SELF_2_CONTENT_7'],
    'TASK_SELF_2_CONTENT_8': eval_dto['TASK_SELF_2_CONTENT_8'],
    'TASK_SELF_2_CONTENT_9': eval_dto['TASK_SELF_2_CONTENT_9'],
    'TASK_SELF_2_CONTENT_10': eval_dto['TASK_SELF_2_CONTENT_10'],
    'TASK_SELF_2_CONTENT_11': eval_dto['TASK_SELF_2_CONTENT_11'],
    'TASK_SELF_2_CONTENT_12': eval_dto['TASK_SELF_2_CONTENT_12'],
    'TASK_SELF_3_CONTENT_1': eval_dto['TASK_SELF_3_CONTENT_1'],
    'TASK_SELF_3_CONTENT_2': eval_dto['TASK_SELF_3_CONTENT_2'],
    'TASK_SELF_3_CONTENT_3': eval_dto['TASK_SELF_3_CONTENT_3'],
    'TASK_SELF_3_CONTENT_4': eval_dto['TASK_SELF_3_CONTENT_4'],
    'TASK_SELF_3_CONTENT_5': eval_dto['TASK_SELF_3_CONTENT_5'],
    'TASK_SELF_3_CONTENT_6': eval_dto['TASK_SELF_3_CONTENT_6'],
    'TASK_SELF_3_CONTENT_7': eval_dto['TASK_SELF_3_CONTENT_7'],
    'TASK_SELF_3_CONTENT_8': eval_dto['TASK_SELF_3_CONTENT_8'],
    'TASK_SELF_3_CONTENT_9': eval_dto['TASK_SELF_3_CONTENT_9'],
    'TASK_SELF_3_CONTENT_10': eval_dto['TASK_SELF_3_CONTENT_10'],
    'TASK_SELF_3_CONTENT_11': eval_dto['TASK_SELF_3_CONTENT_11'],
    'TASK_SELF_3_CONTENT_12': eval_dto['TASK_SELF_3_CONTENT_12'],
    'TASK_MANAGE_1_CONTENT_1': eval_dto['TASK_MANAGE_1_CONTENT_1'],
    'TASK_MANAGE_1_CONTENT_2': eval_dto['TASK_MANAGE_1_CONTENT_2'],
    'TASK_MANAGE_1_CONTENT_3': eval_dto['TASK_MANAGE_1_CONTENT_3'],
    'TASK_MANAGE_1_CONTENT_4': eval_dto['TASK_MANAGE_1_CONTENT_4'],
    'TASK_MANAGE_1_CONTENT_5': eval_dto['TASK_MANAGE_1_CONTENT_5'],
    'TASK_MANAGE_1_CONTENT_6': eval_dto['TASK_MANAGE_1_CONTENT_6'],
    'TASK_MANAGE_1_CONTENT_7': eval_dto['TASK_MANAGE_1_CONTENT_7'],
    'TASK_MANAGE_1_CONTENT_8': eval_dto['TASK_MANAGE_1_CONTENT_8'],
    'TASK_MANAGE_1_CONTENT_9': eval_dto['TASK_MANAGE_1_CONTENT_9'],
    'TASK_MANAGE_1_CONTENT_10': eval_dto['TASK_MANAGE_1_CONTENT_10'],
    'TASK_MANAGE_1_CONTENT_11': eval_dto['TASK_MANAGE_1_CONTENT_11'],
    'TASK_MANAGE_1_CONTENT_12': eval_dto['TASK_MANAGE_1_CONTENT_12'],
    'TASK_MANAGE_2_CONTENT_1': eval_dto['TASK_MANAGE_2_CONTENT_1'],
    'TASK_MANAGE_2_CONTENT_2': eval_dto['TASK_MANAGE_2_CONTENT_2'],
    'TASK_MANAGE_2_CONTENT_3': eval_dto['TASK_MANAGE_2_CONTENT_3'],
    'TASK_MANAGE_2_CONTENT_4': eval_dto['TASK_MANAGE_2_CONTENT_4'],
    'TASK_MANAGE_2_CONTENT_5': eval_dto['TASK_MANAGE_2_CONTENT_5'],
    'TASK_MANAGE_2_CONTENT_6': eval_dto['TASK_MANAGE_2_CONTENT_6'],
    'TASK_MANAGE_2_CONTENT_7': eval_dto['TASK_MANAGE_2_CONTENT_7'],
    'TASK_MANAGE_2_CONTENT_8': eval_dto['TASK_MANAGE_2_CONTENT_8'],
    'TASK_MANAGE_2_CONTENT_9': eval_dto['TASK_MANAGE_2_CONTENT_9'],
    'TASK_MANAGE_2_CONTENT_10': eval_dto['TASK_MANAGE_2_CONTENT_10'],
    'TASK_MANAGE_2_CONTENT_11': eval_dto['TASK_MANAGE_2_CONTENT_11'],
    'TASK_MANAGE_2_CONTENT_12': eval_dto['TASK_MANAGE_2_CONTENT_12'],
    'TASK_MANAGE_3_CONTENT_1': eval_dto['TASK_MANAGE_3_CONTENT_1'],
    'TASK_MANAGE_3_CONTENT_2': eval_dto['TASK_MANAGE_3_CONTENT_2'],
    'TASK_MANAGE_3_CONTENT_3': eval_dto['TASK_MANAGE_3_CONTENT_3'],
    'TASK_MANAGE_3_CONTENT_4': eval_dto['TASK_MANAGE_3_CONTENT_4'],
    'TASK_MANAGE_3_CONTENT_5': eval_dto['TASK_MANAGE_3_CONTENT_5'],
    'TASK_MANAGE_3_CONTENT_6': eval_dto['TASK_MANAGE_3_CONTENT_6'],
    'TASK_MANAGE_3_CONTENT_7': eval_dto['TASK_MANAGE_3_CONTENT_7'],
    'TASK_MANAGE_3_CONTENT_8': eval_dto['TASK_MANAGE_3_CONTENT_8'],
    'TASK_MANAGE_3_CONTENT_9': eval_dto['TASK_MANAGE_3_CONTENT_9'],
    'TASK_MANAGE_3_CONTENT_10': eval_dto['TASK_MANAGE_3_CONTENT_10'],
    'TASK_MANAGE_3_CONTENT_11': eval_dto['TASK_MANAGE_3_CONTENT_11'],
    'TASK_MANAGE_3_CONTENT_12': eval_dto['TASK_MANAGE_3_CONTENT_12'],
         
    'CREATED_AT': eval_dto['CREATED_AT'],
    'UPDATED_AT': eval_dto['UPDATED_AT'],
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_CONTENT)
  table.put_item(Item=item)
  
  return

#******************************************************************************
# * 関数名 | entry_goal_challenge(eval_dto) 
# * 概要   | 目標チャレンジテーブル作成関数
# * 引数   | eval_dto
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_challenge(eval_dto) :
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': eval_dto['GOAL_ID'],
    'USER_ID': eval_dto['USER_ID'],
    'ORGANIZATION_KEY': eval_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': eval_dto['PERIOD_ID'],
    'DEPARTMENT_KEY': eval_dto['DEPARTMENT_KEY'],
    'USER_RANK': eval_dto['USER_RANK'],
    
    'CHG_GOAL_1_SELF_SCORE_1': eval_dto['CHG_GOAL_1_SELF_SCORE_1'],
    'CHG_GOAL_1_SELF_SCORE_2': eval_dto['CHG_GOAL_1_SELF_SCORE_2'],
    'CHG_GOAL_1_SELF_SCORE_3': eval_dto['CHG_GOAL_1_SELF_SCORE_3'],
    'CHG_GOAL_1_SELF_SCORE_4': eval_dto['CHG_GOAL_1_SELF_SCORE_4'],
    'CHG_GOAL_1_SELF_SCORE_5': eval_dto['CHG_GOAL_1_SELF_SCORE_5'],
    'CHG_GOAL_1_SELF_SCORE_6': eval_dto['CHG_GOAL_1_SELF_SCORE_6'],
    'CHG_GOAL_1_SELF_SCORE_7': eval_dto['CHG_GOAL_1_SELF_SCORE_7'],
    'CHG_GOAL_1_SELF_SCORE_8': eval_dto['CHG_GOAL_1_SELF_SCORE_8'],
    'CHG_GOAL_1_SELF_SCORE_9': eval_dto['CHG_GOAL_1_SELF_SCORE_9'],
    'CHG_GOAL_1_SELF_SCORE_10': eval_dto['CHG_GOAL_1_SELF_SCORE_10'],
    'CHG_GOAL_1_SELF_SCORE_11': eval_dto['CHG_GOAL_1_SELF_SCORE_11'],
    'CHG_GOAL_1_SELF_SCORE_12': eval_dto['CHG_GOAL_1_SELF_SCORE_12'],
    'CHG_GOAL_2_SELF_SCORE_1': eval_dto['CHG_GOAL_2_SELF_SCORE_1'],
    'CHG_GOAL_2_SELF_SCORE_2': eval_dto['CHG_GOAL_2_SELF_SCORE_2'],
    'CHG_GOAL_2_SELF_SCORE_3': eval_dto['CHG_GOAL_2_SELF_SCORE_3'],
    'CHG_GOAL_2_SELF_SCORE_4': eval_dto['CHG_GOAL_2_SELF_SCORE_4'],
    'CHG_GOAL_2_SELF_SCORE_5': eval_dto['CHG_GOAL_2_SELF_SCORE_5'],
    'CHG_GOAL_2_SELF_SCORE_6': eval_dto['CHG_GOAL_2_SELF_SCORE_6'],
    'CHG_GOAL_2_SELF_SCORE_7': eval_dto['CHG_GOAL_2_SELF_SCORE_7'],
    'CHG_GOAL_2_SELF_SCORE_8': eval_dto['CHG_GOAL_2_SELF_SCORE_8'],
    'CHG_GOAL_2_SELF_SCORE_9': eval_dto['CHG_GOAL_2_SELF_SCORE_9'],
    'CHG_GOAL_2_SELF_SCORE_10': eval_dto['CHG_GOAL_2_SELF_SCORE_10'],
    'CHG_GOAL_2_SELF_SCORE_11': eval_dto['CHG_GOAL_2_SELF_SCORE_11'],
    'CHG_GOAL_2_SELF_SCORE_12': eval_dto['CHG_GOAL_2_SELF_SCORE_12'],
    'CHG_GOAL_3_SELF_SCORE_1': eval_dto['CHG_GOAL_3_SELF_SCORE_1'],
    'CHG_GOAL_3_SELF_SCORE_2': eval_dto['CHG_GOAL_3_SELF_SCORE_2'],
    'CHG_GOAL_3_SELF_SCORE_3': eval_dto['CHG_GOAL_3_SELF_SCORE_3'],
    'CHG_GOAL_3_SELF_SCORE_4': eval_dto['CHG_GOAL_3_SELF_SCORE_4'],
    'CHG_GOAL_3_SELF_SCORE_5': eval_dto['CHG_GOAL_3_SELF_SCORE_5'],
    'CHG_GOAL_3_SELF_SCORE_6': eval_dto['CHG_GOAL_3_SELF_SCORE_6'],
    'CHG_GOAL_3_SELF_SCORE_7': eval_dto['CHG_GOAL_3_SELF_SCORE_7'],
    'CHG_GOAL_3_SELF_SCORE_8': eval_dto['CHG_GOAL_3_SELF_SCORE_8'],
    'CHG_GOAL_3_SELF_SCORE_9': eval_dto['CHG_GOAL_3_SELF_SCORE_9'],
    'CHG_GOAL_3_SELF_SCORE_10': eval_dto['CHG_GOAL_3_SELF_SCORE_10'],
    'CHG_GOAL_3_SELF_SCORE_11': eval_dto['CHG_GOAL_3_SELF_SCORE_11'],
    'CHG_GOAL_3_SELF_SCORE_12': eval_dto['CHG_GOAL_3_SELF_SCORE_12'],
    'CHG_GOAL_4_SELF_SCORE_1': eval_dto['CHG_GOAL_4_SELF_SCORE_1'],
    'CHG_GOAL_4_SELF_SCORE_2': eval_dto['CHG_GOAL_4_SELF_SCORE_2'],
    'CHG_GOAL_4_SELF_SCORE_3': eval_dto['CHG_GOAL_4_SELF_SCORE_3'],
    'CHG_GOAL_4_SELF_SCORE_4': eval_dto['CHG_GOAL_4_SELF_SCORE_4'],
    'CHG_GOAL_4_SELF_SCORE_5': eval_dto['CHG_GOAL_4_SELF_SCORE_5'],
    'CHG_GOAL_4_SELF_SCORE_6': eval_dto['CHG_GOAL_4_SELF_SCORE_6'],
    'CHG_GOAL_4_SELF_SCORE_7': eval_dto['CHG_GOAL_4_SELF_SCORE_7'],
    'CHG_GOAL_4_SELF_SCORE_8': eval_dto['CHG_GOAL_4_SELF_SCORE_8'],
    'CHG_GOAL_4_SELF_SCORE_9': eval_dto['CHG_GOAL_4_SELF_SCORE_9'],
    'CHG_GOAL_4_SELF_SCORE_10': eval_dto['CHG_GOAL_4_SELF_SCORE_10'],
    'CHG_GOAL_4_SELF_SCORE_11': eval_dto['CHG_GOAL_4_SELF_SCORE_11'],
    'CHG_GOAL_4_SELF_SCORE_12': eval_dto['CHG_GOAL_4_SELF_SCORE_12'],
    'CHG_GOAL_1_FIRST_SCORE_1': eval_dto['CHG_GOAL_1_FIRST_SCORE_1'],
    'CHG_GOAL_1_FIRST_SCORE_2': eval_dto['CHG_GOAL_1_FIRST_SCORE_2'],
    'CHG_GOAL_1_FIRST_SCORE_3': eval_dto['CHG_GOAL_1_FIRST_SCORE_3'],
    'CHG_GOAL_1_FIRST_SCORE_4': eval_dto['CHG_GOAL_1_FIRST_SCORE_4'],
    'CHG_GOAL_1_FIRST_SCORE_5': eval_dto['CHG_GOAL_1_FIRST_SCORE_5'],
    'CHG_GOAL_1_FIRST_SCORE_6': eval_dto['CHG_GOAL_1_FIRST_SCORE_6'],
    'CHG_GOAL_1_FIRST_SCORE_7': eval_dto['CHG_GOAL_1_FIRST_SCORE_7'],
    'CHG_GOAL_1_FIRST_SCORE_8': eval_dto['CHG_GOAL_1_FIRST_SCORE_8'],
    'CHG_GOAL_1_FIRST_SCORE_9': eval_dto['CHG_GOAL_1_FIRST_SCORE_9'],
    'CHG_GOAL_1_FIRST_SCORE_10': eval_dto['CHG_GOAL_1_FIRST_SCORE_10'],
    'CHG_GOAL_1_FIRST_SCORE_11': eval_dto['CHG_GOAL_1_FIRST_SCORE_11'],
    'CHG_GOAL_1_FIRST_SCORE_12': eval_dto['CHG_GOAL_1_FIRST_SCORE_12'],
    'CHG_GOAL_2_FIRST_SCORE_1': eval_dto['CHG_GOAL_2_FIRST_SCORE_1'],
    'CHG_GOAL_2_FIRST_SCORE_2': eval_dto['CHG_GOAL_2_FIRST_SCORE_2'],
    'CHG_GOAL_2_FIRST_SCORE_3': eval_dto['CHG_GOAL_2_FIRST_SCORE_3'],
    'CHG_GOAL_2_FIRST_SCORE_4': eval_dto['CHG_GOAL_2_FIRST_SCORE_4'],
    'CHG_GOAL_2_FIRST_SCORE_5': eval_dto['CHG_GOAL_2_FIRST_SCORE_5'],
    'CHG_GOAL_2_FIRST_SCORE_6': eval_dto['CHG_GOAL_2_FIRST_SCORE_6'],
    'CHG_GOAL_2_FIRST_SCORE_7': eval_dto['CHG_GOAL_2_FIRST_SCORE_7'],
    'CHG_GOAL_2_FIRST_SCORE_8': eval_dto['CHG_GOAL_2_FIRST_SCORE_8'],
    'CHG_GOAL_2_FIRST_SCORE_9': eval_dto['CHG_GOAL_2_FIRST_SCORE_9'],
    'CHG_GOAL_2_FIRST_SCORE_10': eval_dto['CHG_GOAL_2_FIRST_SCORE_10'],
    'CHG_GOAL_2_FIRST_SCORE_11': eval_dto['CHG_GOAL_2_FIRST_SCORE_11'],
    'CHG_GOAL_2_FIRST_SCORE_12': eval_dto['CHG_GOAL_2_FIRST_SCORE_12'],
    'CHG_GOAL_3_FIRST_SCORE_1': eval_dto['CHG_GOAL_3_FIRST_SCORE_1'],
    'CHG_GOAL_3_FIRST_SCORE_2': eval_dto['CHG_GOAL_3_FIRST_SCORE_2'],
    'CHG_GOAL_3_FIRST_SCORE_3': eval_dto['CHG_GOAL_3_FIRST_SCORE_3'],
    'CHG_GOAL_3_FIRST_SCORE_4': eval_dto['CHG_GOAL_3_FIRST_SCORE_4'],
    'CHG_GOAL_3_FIRST_SCORE_5': eval_dto['CHG_GOAL_3_FIRST_SCORE_5'],
    'CHG_GOAL_3_FIRST_SCORE_6': eval_dto['CHG_GOAL_3_FIRST_SCORE_6'],
    'CHG_GOAL_3_FIRST_SCORE_7': eval_dto['CHG_GOAL_3_FIRST_SCORE_7'],
    'CHG_GOAL_3_FIRST_SCORE_8': eval_dto['CHG_GOAL_3_FIRST_SCORE_8'],
    'CHG_GOAL_3_FIRST_SCORE_9': eval_dto['CHG_GOAL_3_FIRST_SCORE_9'],
    'CHG_GOAL_3_FIRST_SCORE_10': eval_dto['CHG_GOAL_3_FIRST_SCORE_10'],
    'CHG_GOAL_3_FIRST_SCORE_11': eval_dto['CHG_GOAL_3_FIRST_SCORE_11'],
    'CHG_GOAL_3_FIRST_SCORE_12': eval_dto['CHG_GOAL_3_FIRST_SCORE_12'],
    'CHG_GOAL_4_FIRST_SCORE_1': eval_dto['CHG_GOAL_4_FIRST_SCORE_1'],
    'CHG_GOAL_4_FIRST_SCORE_2': eval_dto['CHG_GOAL_4_FIRST_SCORE_2'],
    'CHG_GOAL_4_FIRST_SCORE_3': eval_dto['CHG_GOAL_4_FIRST_SCORE_3'],
    'CHG_GOAL_4_FIRST_SCORE_4': eval_dto['CHG_GOAL_4_FIRST_SCORE_4'],
    'CHG_GOAL_4_FIRST_SCORE_5': eval_dto['CHG_GOAL_4_FIRST_SCORE_5'],
    'CHG_GOAL_4_FIRST_SCORE_6': eval_dto['CHG_GOAL_4_FIRST_SCORE_6'],
    'CHG_GOAL_4_FIRST_SCORE_7': eval_dto['CHG_GOAL_4_FIRST_SCORE_7'],
    'CHG_GOAL_4_FIRST_SCORE_8': eval_dto['CHG_GOAL_4_FIRST_SCORE_8'],
    'CHG_GOAL_4_FIRST_SCORE_9': eval_dto['CHG_GOAL_4_FIRST_SCORE_9'],
    'CHG_GOAL_4_FIRST_SCORE_10': eval_dto['CHG_GOAL_4_FIRST_SCORE_10'],
    'CHG_GOAL_4_FIRST_SCORE_11': eval_dto['CHG_GOAL_4_FIRST_SCORE_11'],
    'CHG_GOAL_4_FIRST_SCORE_12': eval_dto['CHG_GOAL_4_FIRST_SCORE_12'],
    'CHG_GOAL_1_SELF_SCORE_TOTAL': eval_dto['CHG_GOAL_1_SELF_SCORE_TOTAL'],
    'CHG_GOAL_2_SELF_SCORE_TOTAL': eval_dto['CHG_GOAL_2_SELF_SCORE_TOTAL'],
    'CHG_GOAL_3_SELF_SCORE_TOTAL': eval_dto['CHG_GOAL_3_SELF_SCORE_TOTAL'],
    'CHG_GOAL_4_SELF_SCORE_TOTAL': eval_dto['CHG_GOAL_4_SELF_SCORE_TOTAL'],
    'CHG_GOAL_1_FIRST_SCORE_TOTAL': eval_dto['CHG_GOAL_1_FIRST_SCORE_TOTAL'],
    'CHG_GOAL_2_FIRST_SCORE_TOTAL': eval_dto['CHG_GOAL_2_FIRST_SCORE_TOTAL'],
    'CHG_GOAL_3_FIRST_SCORE_TOTAL': eval_dto['CHG_GOAL_3_FIRST_SCORE_TOTAL'],
    'CHG_GOAL_4_FIRST_SCORE_TOTAL': eval_dto['CHG_GOAL_4_FIRST_SCORE_TOTAL'],
    'CHG_GOAL_1_SECOND_SCORE_TOTAL': eval_dto['CHG_GOAL_1_SECOND_SCORE_TOTAL'],
    'CHG_GOAL_2_SECOND_SCORE_TOTAL': eval_dto['CHG_GOAL_2_SECOND_SCORE_TOTAL'],
    'CHG_GOAL_3_SECOND_SCORE_TOTAL': eval_dto['CHG_GOAL_3_SECOND_SCORE_TOTAL'],
    'CHG_GOAL_4_SECOND_SCORE_TOTAL': eval_dto['CHG_GOAL_4_SECOND_SCORE_TOTAL'],
         
    'CREATED_AT': eval_dto['CREATED_AT'],
    'UPDATED_AT': eval_dto['UPDATED_AT'],
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_CHALLENGE)
  table.put_item(Item=item)
  
  return

#******************************************************************************
# * 関数名 | entry_goal_action_point(eval_dto) 
# * 概要   | 目標行動点数テーブル作成関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、period_id：年度ID、user_dto：ユーザーDTO
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_action_point(eval_dto) :
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': eval_dto['GOAL_ID'],
    'USER_ID': eval_dto['USER_ID'],
    'ORGANIZATION_KEY': eval_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': eval_dto['PERIOD_ID'],
    'DEPARTMENT_KEY': eval_dto['DEPARTMENT_KEY'],
    'USER_RANK': eval_dto['USER_RANK'],
    
    'ACT_EMT_1_GOAL1_SELF_SCORE_1': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_2': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_3': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_4': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_5': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_6': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_7': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_8': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_9': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_10': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_11': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_12': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_1': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_2': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_3': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_4': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_5': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_6': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_7': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_8': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_9': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_10': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_11': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_12': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_1': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_2': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_3': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_4': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_5': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_6': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_7': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_8': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_9': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_10': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_11': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_12': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_1': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_2': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_3': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_4': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_5': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_6': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_7': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_8': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_9': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_10': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_11': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_12': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_12'],   
    'ACT_EMT_3_GOAL1_SELF_SCORE_1': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_2': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_3': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_4': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_5': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_6': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_7': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_8': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_9': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_10': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_11': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_12': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_1': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_2': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_3': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_4': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_5': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_6': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_7': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_8': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_9': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_10': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_11': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_12': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_1': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_2': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_3': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_4': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_5': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_6': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_7': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_8': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_9': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_10': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_11': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_12': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_1': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_2': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_3': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_4': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_5': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_6': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_7': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_8': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_9': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_10': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_11': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_12': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_1': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_2': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_3': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_4': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_5': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_6': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_7': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_8': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_9': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_10': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_11': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_12': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_1': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_2': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_3': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_4': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_5': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_6': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_7': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_8': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_9': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_10': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_11': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_12': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_1': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_2': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_3': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_4': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_5': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_6': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_7': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_8': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_9': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_10': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_11': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_12': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_1': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_2': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_3': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_4': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_5': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_6': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_7': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_8': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_9': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_10': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_11': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_12': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_12'],
    
    'ACT_EMT_1_GOAL1_FIRST_SCORE_1': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_2': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_3': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_4': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_5': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_6': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_7': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_8': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_9': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_10': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_11': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_12': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_1': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_2': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_3': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_4': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_5': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_6': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_7': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_8': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_9': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_10': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_11': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_12': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_1': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_2': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_3': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_4': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_5': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_6': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_7': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_8': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_9': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_10': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_11': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_12': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_1': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_2': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_3': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_4': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_5': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_6': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_7': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_8': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_9': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_10': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_11': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_12': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_12'],   
    'ACT_EMT_3_GOAL1_FIRST_SCORE_1': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_2': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_3': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_4': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_5': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_6': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_7': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_8': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_9': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_10': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_11': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_12': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_1': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_2': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_3': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_4': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_5': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_6': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_7': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_8': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_9': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_10': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_11': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_12': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_1': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_2': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_3': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_4': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_5': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_6': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_7': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_8': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_9': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_10': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_11': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_12': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_1': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_2': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_3': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_4': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_5': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_6': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_7': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_8': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_9': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_10': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_11': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_12': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_1': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_2': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_3': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_4': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_5': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_6': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_7': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_8': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_9': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_10': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_11': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_12': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_1': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_2': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_3': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_4': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_5': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_6': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_7': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_8': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_9': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_10': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_11': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_12': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_1': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_2': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_3': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_4': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_5': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_6': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_7': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_8': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_9': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_10': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_11': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_12': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_1': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_2': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_3': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_4': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_5': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_6': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_7': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_8': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_9': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_10': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_11': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_12': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_12'],
         
    'CREATED_AT': eval_dto['CREATED_AT'],
    'UPDATED_AT': eval_dto['UPDATED_AT'],
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_ACTION_POINT)
  table.put_item(Item=item)
  
  return

#******************************************************************************
# * 関数名 | entry_goal_action_total(eval_dto) 
# * 概要   | 目標行動合計テーブル作成関数
# * 引数   | eval_dto
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_action_total(eval_dto) :
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': eval_dto['GOAL_ID'],
    'USER_ID': eval_dto['USER_ID'],
    'ORGANIZATION_KEY': eval_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': eval_dto['PERIOD_ID'],
    'DEPARTMENT_KEY': eval_dto['DEPARTMENT_KEY'],
    'USER_RANK': eval_dto['USER_RANK'],
    
    'ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL': eval_dto['ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL'],
    
    'ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL': eval_dto['ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL'],
    
    'ACT_EMT_1_GOAL1_SECOND_SCORE': eval_dto['ACT_EMT_1_GOAL1_SECOND_SCORE'],
    'ACT_EMT_1_GOAL2_SECOND_SCORE': eval_dto['ACT_EMT_1_GOAL2_SECOND_SCORE'],
    'ACT_EMT_2_GOAL1_SECOND_SCORE': eval_dto['ACT_EMT_2_GOAL1_SECOND_SCORE'],
    'ACT_EMT_2_GOAL2_SECOND_SCORE': eval_dto['ACT_EMT_2_GOAL2_SECOND_SCORE'],
    'ACT_EMT_3_GOAL1_SECOND_SCORE': eval_dto['ACT_EMT_3_GOAL1_SECOND_SCORE'],
    'ACT_EMT_3_GOAL2_SECOND_SCORE': eval_dto['ACT_EMT_3_GOAL2_SECOND_SCORE'],
    'ACT_EMT_4_GOAL1_SECOND_SCORE': eval_dto['ACT_EMT_4_GOAL1_SECOND_SCORE'],
    'ACT_EMT_4_GOAL2_SECOND_SCORE': eval_dto['ACT_EMT_4_GOAL2_SECOND_SCORE'],
    'ACT_EMT_5_GOAL1_SECOND_SCORE': eval_dto['ACT_EMT_5_GOAL1_SECOND_SCORE'],
    'ACT_EMT_5_GOAL2_SECOND_SCORE': eval_dto['ACT_EMT_5_GOAL2_SECOND_SCORE'],
    'ACT_EMT_6_GOAL1_SECOND_SCORE': eval_dto['ACT_EMT_6_GOAL1_SECOND_SCORE'],
    'ACT_EMT_6_GOAL2_SECOND_SCORE': eval_dto['ACT_EMT_6_GOAL2_SECOND_SCORE'],
         
    'CREATED_AT': eval_dto['CREATED_AT'],
    'UPDATED_AT': eval_dto['UPDATED_AT'],
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_ACTION_TOTAL)
  table.put_item(Item=item)
  
  return