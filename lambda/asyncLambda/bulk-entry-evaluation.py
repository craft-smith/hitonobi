import boto3
import datetime
import time
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime
from dateutil.relativedelta import relativedelta 

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME_PERIOD = 'Period'
TABLE_NAME_GOAL = 'Goal'
TABLE_NAME_USER = 'User'
TABLE_NAME_USER_GRADE = 'UserGrade'
TABLE_NAME_EVALUATION = 'Evaluation'
TABLE_NAME_ORGANIZATION = 'Organization'
TABLE_NAME_POSITION = 'Position'
TABLE_NAME_DEPARTMENT = 'Department'
TABLE_NAME_GOAL_USER = 'GoalUser'
TABLE_NAME_GOAL_CONTENT = 'GoalContent'
TABLE_NAME_GOAL_CHALLENGE = 'GoalChallenge'
TABLE_NAME_GOAL_ACTION_POINT = 'GoalActionPoint'
TABLE_NAME_GOAL_ACTION_TOTAL = 'GoalActionTotal'
TABLE_NAME_GRADE = 'Grade'
TABLE_NAME_GOAL_GRADE = 'GoalGrade'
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
# * 関数名 | bulk-entry-evaluation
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
    department_key = event['DEPARTMENT_KEY']
    user_rank = event['USER_RANK']
    
    #年度情報取得
    period_data = get_period_primary(period_id)
    #評価年度連想配列作成
    eval_month_dto = make_eval_month_dto(period_data[0]['PERIOD_START_DATE'], period_data[0]['PERIOD_END_DATE'], int(period_data[0]['GOAL_INTERVAL']))
    #目標情報取得
    goal_id = period_id + department_key + user_rank
    goal_data = get_goal_primary(goal_id)
    
    if len(goal_data) > 0:
      #目標情報が存在する場合、組織キーをもとに等級情報を取得
      grade_data = get_grade(organization_key)
      for grade_row in grade_data:
        if grade_row['USER_RANK'] == goal_data[0]['USER_RANK']:
          #目標等級データ登録
          entry_goal_grade(goal_data[0], grade_row)
          
      #目標情報が存在する場合、部署キーをもとにユーザ情報取得
      user_data = get_user_department_index(department_key)
      for user_row in user_data:
        if user_row['USER_RANK'] == user_rank:
          #引数のユーザランクに合致するユーザが取得できた場合、ユーザ等級取得
          user_grade_data = get_user_grade(user_row['USER_ID'])
          for user_grade_row in user_grade_data:
            if user_grade_row['GRADE_VALID_FLG'] == '1': #1:有効
              #ユーザ所属情報取得・更新
              department_data = get_department_primary(user_row['DEPARTMENT_KEY'])
              position_data = get_position_primary(user_row['POSITION_ID'])
              update_user_belongs(user_row['USER_ID'], department_data[0]['DEPARTMENT_NAME'], position_data[0]['POSITION_NAME'])
              eval_data = get_goaluser_primary(goal_id, user_row['USER_ID'])
              if len(eval_data) == 0:
                #目標ユーザーテーブル作成
                entry_goal_user(goal_id, user_row['USER_ID'], user_grade_row['GRADE_ID'], period_id, \
                                period_data[0]['PERIOD_START_DATE'], period_data[0]['PERIOD_END_DATE'], \
                                int(period_data[0]['GOAL_INTERVAL']), period_data[0]['PERIOD_NAME'], eval_month_dto, user_row)
                #目標内容テーブル作成
                entry_goal_content(goal_id, user_row['USER_ID'], period_id, user_row)
                #目標チャレンジテーブル作成
                entry_goal_challenge(goal_id, user_row['USER_ID'], period_id, user_row)
                #目標行動点数テーブル作成
                entry_goal_action_point(goal_id, user_row['USER_ID'], period_id, user_row)
                #目標行動合計テーブル作成
                entry_goal_action_total(goal_id, user_row['USER_ID'], period_id, user_row)
    
    #目標作成状態更新(9:実行停止)
    edit_goal_make_status(organization_key, EXEC_STOP)
  
  except Exception as e:
    #目標作成状態更新(2:実行失敗)
    edit_goal_make_status(organization_key, EXEC_FAIL)
    error("bulk-entry-evaluation", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
  return

#******************************************************************************
# * 関数名 | get_grade(organization_key) 
# * 概要   | 等級情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく等級情報情報
# * 詳細   | 組織キーに一致する等級情報を取得して返却 
# ******************************************************************************
def get_grade(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME_GRADE)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  
  return response['Items']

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
# * 関数名 | entry_goal_grade(goal_dto, grade_dto)
# * 概要   | 目標等級情報登録関数
# * 引数   | goal_dto: 目標情報、grade_dto：等級情報
# * 戻り値 | なし
# * 詳細   | 目標情報を登録 
# ******************************************************************************
def entry_goal_grade(goal_dto, grade_dto) :
  #目標等級情報取得
  goal_grade_data = get_goal_grade(goal_dto['GOAL_ID'], grade_dto['GRADE_ID'])
  if len(goal_grade_data) == 0:
    #目標等級情報が存在しない場合、新規登録
    item = {
      'GOAL_ID': goal_dto['GOAL_ID'],
      'GRADE_ID': grade_dto['GRADE_ID'],
      'GRADE_NAME': grade_dto['GRADE_NAME'],
      
      'ORGANIZATION_KEY': goal_dto['ORGANIZATION_KEY'],
      'PERIOD_ID': goal_dto['PERIOD_ID'],
      'PERIOD_NAME': goal_dto['PERIOD_NAME'],
      'DEPARTMENT_KEY': goal_dto['DEPARTMENT_KEY'],
      'DEPARTMENT_NAME': goal_dto['DEPARTMENT_NAME'],
      'USER_RANK': goal_dto['USER_RANK'],
      'GOAL_STATUS': goal_dto['GOAL_STATUS'],
      
      'TOTAL_GOAL_TITLE_1': goal_dto['TOTAL_GOAL_TITLE_1'],
      'TOTAL_GOAL_TITLE_2': goal_dto['TOTAL_GOAL_TITLE_2'],
      'TOTAL_GOAL_TITLE_3': goal_dto['TOTAL_GOAL_TITLE_3'],
      'HUMAN_POWER_TITLE': goal_dto['HUMAN_POWER_TITLE'],
      'CHALLENGE_GOAL_TITLE': goal_dto['CHALLENGE_GOAL_TITLE'],
      'TOTAL_TARGET_TITLE': goal_dto['TOTAL_TARGET_TITLE'],
      'COMMENT_TITLE': goal_dto['COMMENT_TITLE'],
      'LAST_CONFIRM_TITLE': goal_dto['LAST_CONFIRM_TITLE'],
      
      'CHALLENGE_GOAL_GUIDE': goal_dto['CHALLENGE_GOAL_GUIDE'],
      'TASK_SELF_TITLE_1': goal_dto['TASK_SELF_TITLE_1'],
      'TASK_SELF_TITLE_2': goal_dto['TASK_SELF_TITLE_2'],
      'TASK_SELF_TITLE_3': goal_dto['TASK_SELF_TITLE_3'],
      'TASK_MANAGE_TITLE_1': goal_dto['TASK_MANAGE_TITLE_1'],
      'TASK_MANAGE_TITLE_2': goal_dto['TASK_MANAGE_TITLE_2'],
      'TASK_MANAGE_TITLE_3': goal_dto['TASK_MANAGE_TITLE_3'],
              
      'HUMAN_POWER_RATE': goal_dto['HUMAN_POWER_RATE'],
      'CHALLENGE_GOAL_RATE': goal_dto['CHALLENGE_GOAL_RATE'],
      
      'ACT_EMT_1_ID': goal_dto['ACT_EMT_1_ID'],
      'ACT_EMT_1_NAME': goal_dto['ACT_EMT_1_NAME'],
      'ACT_EMT_1_CONTENT1': goal_dto['ACT_EMT_1_CONTENT1'],
      'ACT_EMT_1_CONTENT2': goal_dto['ACT_EMT_1_CONTENT2'],
      'ACT_EMT_1_WEIGHT1': str(goal_dto['ACT_EMT_1_WEIGHT1']),
      'ACT_EMT_1_WEIGHT2': str(goal_dto['ACT_EMT_1_WEIGHT2']),
      
      'ACT_EMT_2_ID': goal_dto['ACT_EMT_2_ID'],
      'ACT_EMT_2_NAME': goal_dto['ACT_EMT_2_NAME'],
      'ACT_EMT_2_CONTENT1': goal_dto['ACT_EMT_2_CONTENT1'],
      'ACT_EMT_2_CONTENT2': goal_dto['ACT_EMT_2_CONTENT2'],
      'ACT_EMT_2_WEIGHT1': str(goal_dto['ACT_EMT_2_WEIGHT1']),
      'ACT_EMT_2_WEIGHT2': str(goal_dto['ACT_EMT_2_WEIGHT2']),
      
      'ACT_EMT_3_ID': goal_dto['ACT_EMT_3_ID'],
      'ACT_EMT_3_NAME': goal_dto['ACT_EMT_3_NAME'],
      'ACT_EMT_3_CONTENT1': goal_dto['ACT_EMT_3_CONTENT1'],
      'ACT_EMT_3_CONTENT2': goal_dto['ACT_EMT_3_CONTENT2'],
      'ACT_EMT_3_WEIGHT1': str(goal_dto['ACT_EMT_3_WEIGHT1']),
      'ACT_EMT_3_WEIGHT2': str(goal_dto['ACT_EMT_3_WEIGHT2']),
      
      'ACT_EMT_4_ID': goal_dto['ACT_EMT_4_ID'],
      'ACT_EMT_4_NAME': goal_dto['ACT_EMT_4_NAME'],
      'ACT_EMT_4_CONTENT1': goal_dto['ACT_EMT_4_CONTENT1'],
      'ACT_EMT_4_CONTENT2': goal_dto['ACT_EMT_4_CONTENT2'],
      'ACT_EMT_4_WEIGHT1': str(goal_dto['ACT_EMT_4_WEIGHT1']),
      'ACT_EMT_4_WEIGHT2': str(goal_dto['ACT_EMT_4_WEIGHT2']),
      
      'ACT_EMT_5_ID': goal_dto['ACT_EMT_5_ID'],
      'ACT_EMT_5_NAME': goal_dto['ACT_EMT_5_NAME'],
      'ACT_EMT_5_CONTENT1': goal_dto['ACT_EMT_5_CONTENT1'],
      'ACT_EMT_5_CONTENT2': goal_dto['ACT_EMT_5_CONTENT2'],
      'ACT_EMT_5_WEIGHT1': str(goal_dto['ACT_EMT_5_WEIGHT1']),
      'ACT_EMT_5_WEIGHT2': str(goal_dto['ACT_EMT_5_WEIGHT2']),
      
      'ACT_EMT_6_ID': goal_dto['ACT_EMT_6_ID'],
      'ACT_EMT_6_NAME': goal_dto['ACT_EMT_6_NAME'],
      'ACT_EMT_6_CONTENT1': goal_dto['ACT_EMT_6_CONTENT1'],
      'ACT_EMT_6_CONTENT2': goal_dto['ACT_EMT_6_CONTENT2'],
      'ACT_EMT_6_WEIGHT1': str(goal_dto['ACT_EMT_6_WEIGHT1']),
      'ACT_EMT_6_WEIGHT2': str(goal_dto['ACT_EMT_6_WEIGHT2']),
      
      'ACT_EMT_GOAL_VAL': str(goal_dto['ACT_EMT_GOAL_VAL']),
      
      'CHG_GOAL_1_CONTENT': goal_dto['CHG_GOAL_1_CONTENT'],
      'CHG_GOAL_1_GOAL_VAL': str(goal_dto['CHG_GOAL_1_GOAL_VAL']),
      'CHG_GOAL_1_WEIGHT': str(goal_dto['CHG_GOAL_1_WEIGHT']),
      'CHG_GOAL_2_CONTENT': goal_dto['CHG_GOAL_2_CONTENT'],
      'CHG_GOAL_2_GOAL_VAL': str(goal_dto['CHG_GOAL_2_GOAL_VAL']),
      'CHG_GOAL_2_WEIGHT': str(goal_dto['CHG_GOAL_2_WEIGHT']),
      'CHG_GOAL_3_CONTENT': goal_dto['CHG_GOAL_3_CONTENT'],
      'CHG_GOAL_3_GOAL_VAL': str(goal_dto['CHG_GOAL_3_GOAL_VAL']),
      'CHG_GOAL_3_WEIGHT': str(goal_dto['CHG_GOAL_3_WEIGHT']),
      'CHG_GOAL_4_CONTENT': goal_dto['CHG_GOAL_4_CONTENT'],
      'CHG_GOAL_4_GOAL_VAL': str(goal_dto['CHG_GOAL_4_GOAL_VAL']),
      'CHG_GOAL_4_WEIGHT': str(goal_dto['CHG_GOAL_4_WEIGHT']),
      
      'CREATED_AT': goal_dto['CREATED_AT'],
      'UPDATED_AT': goal_dto['UPDATED_AT']
    }
    table = dynamo_resource.Table(TABLE_NAME_GOAL_GRADE)
    table.put_item(Item=item)
  return

#******************************************************************************
# * 関数名 | get_department_primary(department_key) 
# * 概要   | 部署情報取得関数
# * 引数   | department_key：部署キー
# * 戻り値 | 部署キーに紐づく部署情報情報
# * 詳細   | 部署キーに一致する部署情報を取得して返却 
# ******************************************************************************
def get_department_primary(department_key) :
  table = dynamo_resource.Table(TABLE_NAME_DEPARTMENT)
  response = table.query(
    KeyConditionExpression=Key("DEPARTMENT_KEY").eq(department_key)
  )
  return response['Items']

#******************************************************************************
# * 関数名 | get_position_primary(position_id) 
# * 概要   | 役職情報取得関数
# * 引数   | position_id：役職ID
# * 戻り値 | 役職IDに紐づく役職情報情報
# * 詳細   | 役職IDに一致する役職情報を取得して返却 
# ******************************************************************************
def get_position_primary(position_id) :
  table = dynamo_resource.Table(TABLE_NAME_POSITION)
  response = table.query(
    KeyConditionExpression=Key("POSITION_ID").eq(position_id)
  )
  return response['Items']

#******************************************************************************
# * 関数名 | update_user_belongs(user_id, department_name, position_name) 
# * 概要   | 年度情報の状態更新
# * 引数   | user_id：ユーザID、department_name：部署名、position_name：役職名
# * 戻り値 | なし
# * 詳細   | 年度IDに一致する年度情報の状態を更新 
# ******************************************************************************
def update_user_belongs(user_id, department_name, position_name) :
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  table = dynamo_resource.Table(TABLE_NAME_USER)  
  table.update_item(
    Key= {'USER_ID': user_id},
    UpdateExpression='set DEPARTMENT_NAME = :department_name, ' + 
                        'POSITION_NAME = :position_name, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':department_name' : department_name,
        ':position_name' : position_name,
        ':update_at' : system_date,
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
# * 関数名 | entry_goal_user(goal_id, user_id, grade_id, period_id, period_start_date, period_end_date, goal_interval, period_name, eval_month_dto, user_dto) 
# * 概要   | 目標ユーザーテーブル作成関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、grade_id：等級ID、
#            period_start_date：開始日、period_end_date：終了日、goal_interval：評価間隔、eval_month_dto：評価年月DTO、user_dto：ユーザーDTO
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_user(goal_id, user_id, grade_id, period_id, period_start_date, period_end_date, goal_interval, period_name, eval_month_dto, user_dto) :

  #目標情報取得
  goal_dto = get_goal_primary(goal_id)
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': goal_id,
    'USER_ID': user_id,
    'ORGANIZATION_KEY': user_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': period_id,
    'PERIOD_NAME': period_name,
    'PERIOD_START_DATE': period_start_date,
    'PERIOD_END_DATE': period_end_date,
    'GOAL_INTERVAL': goal_interval,
    'DEPARTMENT_KEY': user_dto['DEPARTMENT_KEY'],
    'DEPARTMENT_NAME': user_dto['DEPARTMENT_NAME'],
    'USER_RANK': user_dto['USER_RANK'],
    'POSITION_NAME': user_dto['POSITION_NAME'],
    'USER_NAME': user_dto['USER_NAME'],
    'USER_NAME_FURIGANA': user_dto['USER_NAME_FURIGANA'],
    'USER_AVATER': user_dto['USER_AVATER'],
    'GRADE_ID': grade_id,
    'EVAL_STATUS': '0', # 0:評価前 
    'GOAL_EDIT_FLG': '0', # 0:編集許可
    'EVAL_NUM': eval_month_dto[0]['EVAL_NUM'],
    'EVAL_NO_COMPLETE_SELF': '0',
    'EVAL_NO_COMPLETE_FIRST': '0',
    'EVAL_NO_COMPLETE_SECOND': '0',
    
    'TOTAL_GOAL_TITLE_1': goal_dto[0]['TOTAL_GOAL_TITLE_1'],
    'TOTAL_GOAL_TITLE_2': goal_dto[0]['TOTAL_GOAL_TITLE_2'],
    'TOTAL_GOAL_TITLE_3': goal_dto[0]['TOTAL_GOAL_TITLE_3'],
    'HUMAN_POWER_TITLE': goal_dto[0]['HUMAN_POWER_TITLE'],
    'CHALLENGE_GOAL_TITLE': goal_dto[0]['CHALLENGE_GOAL_TITLE'],
    'TOTAL_TARGET_TITLE': goal_dto[0]['TOTAL_TARGET_TITLE'],
    'COMMENT_TITLE': goal_dto[0]['COMMENT_TITLE'],
    'LAST_CONFIRM_TITLE': goal_dto[0]['LAST_CONFIRM_TITLE'],
    'CHALLENGE_GOAL_GUIDE': goal_dto[0]['CHALLENGE_GOAL_GUIDE'],
    'TASK_SELF_TITLE_1': goal_dto[0]['TASK_SELF_TITLE_1'],
    'TASK_SELF_TITLE_2': goal_dto[0]['TASK_SELF_TITLE_2'],
    'TASK_SELF_TITLE_3': goal_dto[0]['TASK_SELF_TITLE_3'],
    'TASK_MANAGE_TITLE_1': goal_dto[0]['TASK_MANAGE_TITLE_1'],
    'TASK_MANAGE_TITLE_2': goal_dto[0]['TASK_MANAGE_TITLE_2'],
    'TASK_MANAGE_TITLE_3': goal_dto[0]['TASK_MANAGE_TITLE_3'],
    'HUMAN_POWER_RATE': goal_dto[0]['HUMAN_POWER_RATE'],
    'CHALLENGE_GOAL_RATE': goal_dto[0]['CHALLENGE_GOAL_RATE'],
    
    'ACT_EMT_1_ID': goal_dto[0]['ACT_EMT_1_ID'],
    'ACT_EMT_1_NAME': goal_dto[0]['ACT_EMT_1_NAME'],
    'ACT_EMT_1_CONTENT1': goal_dto[0]['ACT_EMT_1_CONTENT1'],
    'ACT_EMT_1_CONTENT2': goal_dto[0]['ACT_EMT_1_CONTENT2'],
    'ACT_EMT_1_WEIGHT1': str(goal_dto[0]['ACT_EMT_1_WEIGHT1']),
    'ACT_EMT_1_WEIGHT2': str(goal_dto[0]['ACT_EMT_1_WEIGHT2']),
    
    'ACT_EMT_2_ID': goal_dto[0]['ACT_EMT_2_ID'],
    'ACT_EMT_2_NAME': goal_dto[0]['ACT_EMT_2_NAME'],
    'ACT_EMT_2_CONTENT1': goal_dto[0]['ACT_EMT_2_CONTENT1'],
    'ACT_EMT_2_CONTENT2': goal_dto[0]['ACT_EMT_2_CONTENT2'],
    'ACT_EMT_2_WEIGHT1': str(goal_dto[0]['ACT_EMT_2_WEIGHT1']),
    'ACT_EMT_2_WEIGHT2': str(goal_dto[0]['ACT_EMT_2_WEIGHT2']),
    
    'ACT_EMT_3_ID': goal_dto[0]['ACT_EMT_3_ID'],
    'ACT_EMT_3_NAME': goal_dto[0]['ACT_EMT_3_NAME'],
    'ACT_EMT_3_CONTENT1': goal_dto[0]['ACT_EMT_3_CONTENT1'],
    'ACT_EMT_3_CONTENT2': goal_dto[0]['ACT_EMT_3_CONTENT2'],
    'ACT_EMT_3_WEIGHT1': str(goal_dto[0]['ACT_EMT_3_WEIGHT1']),
    'ACT_EMT_3_WEIGHT2': str(goal_dto[0]['ACT_EMT_3_WEIGHT2']),
    
    'ACT_EMT_4_ID': goal_dto[0]['ACT_EMT_4_ID'],
    'ACT_EMT_4_NAME': goal_dto[0]['ACT_EMT_4_NAME'],
    'ACT_EMT_4_CONTENT1': goal_dto[0]['ACT_EMT_4_CONTENT1'],
    'ACT_EMT_4_CONTENT2': goal_dto[0]['ACT_EMT_4_CONTENT2'],
    'ACT_EMT_4_WEIGHT1': str(goal_dto[0]['ACT_EMT_4_WEIGHT1']),
    'ACT_EMT_4_WEIGHT2': str(goal_dto[0]['ACT_EMT_4_WEIGHT2']),
    
    'ACT_EMT_5_ID': goal_dto[0]['ACT_EMT_5_ID'],
    'ACT_EMT_5_NAME': goal_dto[0]['ACT_EMT_5_NAME'],
    'ACT_EMT_5_CONTENT1': goal_dto[0]['ACT_EMT_5_CONTENT1'],
    'ACT_EMT_5_CONTENT2': goal_dto[0]['ACT_EMT_5_CONTENT2'],
    'ACT_EMT_5_WEIGHT1': str(goal_dto[0]['ACT_EMT_5_WEIGHT1']),
    'ACT_EMT_5_WEIGHT2': str(goal_dto[0]['ACT_EMT_5_WEIGHT2']),
    
    'ACT_EMT_6_ID': goal_dto[0]['ACT_EMT_6_ID'],
    'ACT_EMT_6_NAME': goal_dto[0]['ACT_EMT_6_NAME'],
    'ACT_EMT_6_CONTENT1': goal_dto[0]['ACT_EMT_6_CONTENT1'],
    'ACT_EMT_6_CONTENT2': goal_dto[0]['ACT_EMT_6_CONTENT2'],
    'ACT_EMT_6_WEIGHT1': str(goal_dto[0]['ACT_EMT_6_WEIGHT1']),
    'ACT_EMT_6_WEIGHT2': str(goal_dto[0]['ACT_EMT_6_WEIGHT2']),
    
    'ACT_EMT_GOAL_VAL': str(goal_dto[0]['ACT_EMT_GOAL_VAL']),
    
    'CHG_GOAL_1_CONTENT': goal_dto[0]['CHG_GOAL_1_CONTENT'],
    'CHG_GOAL_1_GOAL_VAL': str(goal_dto[0]['CHG_GOAL_1_GOAL_VAL']),
    'CHG_GOAL_1_WEIGHT': str(goal_dto[0]['CHG_GOAL_1_WEIGHT']),
    'CHG_GOAL_2_CONTENT': goal_dto[0]['CHG_GOAL_2_CONTENT'],
    'CHG_GOAL_2_GOAL_VAL': str(goal_dto[0]['CHG_GOAL_2_GOAL_VAL']),
    'CHG_GOAL_2_WEIGHT': str(goal_dto[0]['CHG_GOAL_2_WEIGHT']),
    'CHG_GOAL_3_CONTENT': goal_dto[0]['CHG_GOAL_3_CONTENT'],
    'CHG_GOAL_3_GOAL_VAL': str(goal_dto[0]['CHG_GOAL_3_GOAL_VAL']),
    'CHG_GOAL_3_WEIGHT': str(goal_dto[0]['CHG_GOAL_3_WEIGHT']),
    'CHG_GOAL_4_CONTENT': goal_dto[0]['CHG_GOAL_4_CONTENT'],
    'CHG_GOAL_4_GOAL_VAL': str(goal_dto[0]['CHG_GOAL_4_GOAL_VAL']),
    'CHG_GOAL_4_WEIGHT': str(goal_dto[0]['CHG_GOAL_4_WEIGHT']),
    
    'FIRST_USER_ID': GOAL_EMPTY_STRING,
    'FIRST_USER_NAME': GOAL_EMPTY_STRING,
    'SECOND_USER_ID': GOAL_EMPTY_STRING,
    'SECOND_USER_NAME': GOAL_EMPTY_STRING,
    
    'EVAL_MONTH_1': eval_month_dto[0]['EVAL_MONTH_1'],
    'EVAL_MONTH_2': eval_month_dto[0]['EVAL_MONTH_2'],
    'EVAL_MONTH_3': eval_month_dto[0]['EVAL_MONTH_3'],
    'EVAL_MONTH_4': eval_month_dto[0]['EVAL_MONTH_4'],
    'EVAL_MONTH_5': eval_month_dto[0]['EVAL_MONTH_5'],
    'EVAL_MONTH_6': eval_month_dto[0]['EVAL_MONTH_6'],
    'EVAL_MONTH_7': eval_month_dto[0]['EVAL_MONTH_7'],
    'EVAL_MONTH_8': eval_month_dto[0]['EVAL_MONTH_8'],
    'EVAL_MONTH_9': eval_month_dto[0]['EVAL_MONTH_9'],
    'EVAL_MONTH_10': eval_month_dto[0]['EVAL_MONTH_10'],
    'EVAL_MONTH_11': eval_month_dto[0]['EVAL_MONTH_11'],
    'EVAL_MONTH_12': eval_month_dto[0]['EVAL_MONTH_12'],
    
    'EVAL_COMMENT': GOAL_EMPTY_STRING,
    'HUMAN_POWER_SCORE': TOTAL_SCORE_INIT_STR_VAL,
    'CHALLENGE_GOAL_SCORE': TOTAL_SCORE_INIT_STR_VAL,
    'EVALUATION_SCORE': TOTAL_SCORE_INIT_STR_VAL,
    'LAST_INTERVIEW_DATE': GOAL_EMPTY_STRING,
    
    'CREATED_AT': system_date,
    'UPDATED_AT': system_date,
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  table.put_item(Item=item)
  
  return

#******************************************************************************
# * 関数名 | entry_goal_content(goal_id, user_id, period_id, user_dto) 
# * 概要   | 目標内容テーブル作成関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、period_id：年度ID、user_dto：ユーザーDTO
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_content(goal_id, user_id, period_id, user_dto) :
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': goal_id,
    'USER_ID': user_id,
    'ORGANIZATION_KEY': user_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': period_id,
    'DEPARTMENT_KEY': user_dto['DEPARTMENT_KEY'],
    'USER_RANK': user_dto['USER_RANK'],
    
    'TOTAL_GOAL_1_CONTENT': GOAL_EMPTY_STRING,
    'TOTAL_GOAL_2_CONTENT': GOAL_EMPTY_STRING,
    'TOTAL_GOAL_3_CONTENT': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_1': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_2': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_3': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_4': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_5': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_6': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_7': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_8': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_9': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_10': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_11': GOAL_EMPTY_STRING,
    'TASK_SELF_1_CONTENT_12': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_1': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_2': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_3': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_4': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_5': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_6': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_7': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_8': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_9': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_10': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_11': GOAL_EMPTY_STRING,
    'TASK_SELF_2_CONTENT_12': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_1': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_2': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_3': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_4': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_5': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_6': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_7': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_8': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_9': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_10': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_11': GOAL_EMPTY_STRING,
    'TASK_SELF_3_CONTENT_12': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_1': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_2': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_3': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_4': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_5': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_6': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_7': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_8': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_9': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_10': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_11': GOAL_EMPTY_STRING,
    'TASK_MANAGE_1_CONTENT_12': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_1': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_2': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_3': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_4': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_5': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_6': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_7': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_8': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_9': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_10': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_11': GOAL_EMPTY_STRING,
    'TASK_MANAGE_2_CONTENT_12': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_1': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_2': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_3': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_4': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_5': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_6': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_7': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_8': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_9': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_10': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_11': GOAL_EMPTY_STRING,
    'TASK_MANAGE_3_CONTENT_12': GOAL_EMPTY_STRING,
         
    'CREATED_AT': system_date,
    'UPDATED_AT': system_date,
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_CONTENT)
  table.put_item(Item=item)
  
  return

#******************************************************************************
# * 関数名 | entry_goal_challenge(goal_id, user_id, period_id, user_dto) 
# * 概要   | 目標チャレンジテーブル作成関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、period_id：年度ID、user_dto：ユーザーDTO
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_challenge(goal_id, user_id, period_id, user_dto) :
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': goal_id,
    'USER_ID': user_id,
    'ORGANIZATION_KEY': user_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': period_id,
    'DEPARTMENT_KEY': user_dto['DEPARTMENT_KEY'],
    'USER_RANK': user_dto['USER_RANK'],
    
    'CHG_GOAL_1_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'CHG_GOAL_1_SECOND_SCORE_TOTAL': SCORE_INIT_STR_VAL,
    'CHG_GOAL_2_SECOND_SCORE_TOTAL': SCORE_INIT_STR_VAL,
    'CHG_GOAL_3_SECOND_SCORE_TOTAL': SCORE_INIT_STR_VAL,
    'CHG_GOAL_4_SECOND_SCORE_TOTAL': SCORE_INIT_STR_VAL,
         
    'CREATED_AT': system_date,
    'UPDATED_AT': system_date,
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_CHALLENGE)
  table.put_item(Item=item)
  
  return

#******************************************************************************
# * 関数名 | entry_goal_action_point(goal_id, user_id, period_id, user_dto) 
# * 概要   | 目標行動点数テーブル作成関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、period_id：年度ID、user_dto：ユーザーDTO
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_action_point(goal_id, user_id, period_id, user_dto) :
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': goal_id,
    'USER_ID': user_id,
    'ORGANIZATION_KEY': user_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': period_id,
    'DEPARTMENT_KEY': user_dto['DEPARTMENT_KEY'],
    'USER_RANK': user_dto['USER_RANK'],
    
    'ACT_EMT_1_GOAL1_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_12': SCORE_INIT_STR_VAL,      
    'ACT_EMT_3_GOAL1_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_12': SCORE_INIT_STR_VAL, 
    'ACT_EMT_5_GOAL1_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_12': SCORE_INIT_STR_VAL, 
    'ACT_EMT_6_GOAL1_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_12': SCORE_INIT_STR_VAL, 
    
    'ACT_EMT_1_GOAL1_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL1_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_12': SCORE_INIT_STR_VAL,      
    'ACT_EMT_3_GOAL1_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_12': SCORE_INIT_STR_VAL, 
    'ACT_EMT_5_GOAL1_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_12': SCORE_INIT_STR_VAL, 
    'ACT_EMT_6_GOAL1_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_1': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_2': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_3': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_4': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_5': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_6': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_7': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_8': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_9': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_10': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_11': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_12': SCORE_INIT_STR_VAL,
         
    'CREATED_AT': system_date,
    'UPDATED_AT': system_date,
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_ACTION_POINT)
  table.put_item(Item=item)
  
  return

#******************************************************************************
# * 関数名 | entry_goal_action_total(goal_id, user_id, period_id, user_dto) 
# * 概要   | 目標行動合計テーブル作成関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、period_id：年度ID、user_dto：ユーザーDTO
# * 戻り値 | なし
# * 詳細   | 評価データ作成 
# ******************************************************************************
def entry_goal_action_total(goal_id, user_id, period_id, user_dto) :
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  #評価情報が存在しない場合に登録処理
  item = {
    'GOAL_ID': goal_id,
    'USER_ID': user_id,
    'ORGANIZATION_KEY': user_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': period_id,
    'DEPARTMENT_KEY': user_dto['DEPARTMENT_KEY'],
    'USER_RANK': user_dto['USER_RANK'],
    
    'ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    
    'ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL': TOTAL_SCORE_INIT_STR_VAL,
    
    'ACT_EMT_1_GOAL1_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_1_GOAL2_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL1_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_2_GOAL2_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL1_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_3_GOAL2_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL1_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_4_GOAL2_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL1_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_5_GOAL2_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL1_SECOND_SCORE': SCORE_INIT_STR_VAL,
    'ACT_EMT_6_GOAL2_SECOND_SCORE': SCORE_INIT_STR_VAL,
         
    'CREATED_AT': system_date,
    'UPDATED_AT': system_date,
  }
  table = dynamo_resource.Table(TABLE_NAME_GOAL_ACTION_TOTAL)
  table.put_item(Item=item)
  
  return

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
# * 関数名 | get_user_grade(user_id) 
# * 概要   | ユーザ等級情報取得関数
# * 引数   | user_id：ユーザID、grade_id：等級ID
# * 戻り値 | ユーザIDに紐づくユーザ等級情報情報
# * 詳細   | ユーザIDに一致するユーザ等級情報を取得して返却 
# ******************************************************************************
def get_user_grade(user_id) :
  table = dynamo_resource.Table(TABLE_NAME_USER_GRADE)
  response = table.query(
    KeyConditionExpression=Key("USER_ID").eq(user_id),
  )  
  return response['Items']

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
# * 関数名 | get_goal_primary(goal_id) 
# * 概要   | 目標情報取得関数(主キー)
# * 引数   | period_id：年度ID
# * 戻り値 | 目標IDに紐づく目標情報情報
# * 詳細   | 目標IDに一致する目標情報を取得して返却 
# ******************************************************************************
def get_goal_primary(goal_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL)
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id)
  )
  return response['Items']

#******************************************************************************
# * 関数名 | get_user_partition_key(user_id) 
# * 概要   | ユーザ情報取得関数
# * 引数   | user_id：ユーザID
# * 戻り値 | パーティションキーに紐づくユーザ情報
# * 詳細   | パーティションキーに一致するユーザ情報を取得して返却 
# ******************************************************************************
def get_user_partition_key(user_id) :
  table = dynamo_resource.Table(TABLE_NAME_USER)
  
  response = table.query(
    KeyConditionExpression=Key('USER_ID').eq(user_id)
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_user_department_index(department_key) 
# * 概要   | ユーザ情報取得関数(DEPARTMENT_KEY-index)
# * 引数   | department_key：部署キー
# * 戻り値 | DEPARTMENT_KEY-indexに紐づくユーザ情報
# * 詳細   | DEPARTMENT_KEY-indexに一致するユーザ情報を取得して返却 
# ******************************************************************************
def get_user_department_index(department_key) :
  table = dynamo_resource.Table(TABLE_NAME_USER)
  response = table.query(
    IndexName='DEPARTMENT_KEY-index',
    KeyConditionExpression=Key("DEPARTMENT_KEY").eq(department_key),
    ScanIndexForward = True
  )
  return response['Items']

#******************************************************************************
# * 関数名 | get_goaluser_primary(goal_id, user_id) 
# * 概要   | 評価情報取得関数(主キー)
# * 引数   | goal_id：目標ID、user_id：ユーザID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーに一致する評価情報を取得して返却 
# ******************************************************************************
def get_goaluser_primary(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME_GOAL_USER)
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('USER_ID').eq(user_id)
  )
  return response['Items']