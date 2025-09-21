import boto3
import datetime
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime
from dateutil.relativedelta import relativedelta 

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME_ORGANIZATION = 'Organization'
TABLE_NAME_GRADE = 'Grade'
TABLE_NAME_USER = 'User'
TABLE_NAME_USER_GRADE = 'UserGrade'
TABLE_NAME_DEPARTMENT = 'Department'
TABLE_NAME_POSITION = 'Position'
TABLE_NAME_ACT_EMT = 'ActionElement'
TABLE_NAME_PERIOD = 'Period'
TABLE_NAME_GOAL = 'Goal'
TABLE_NAME_TODO = 'Todo'
TABLE_NAME_GOAL_USER = 'GoalUser'
TABLE_NAME_GOAL_CONTENT = 'GoalContent'
TABLE_NAME_GOAL_CHALLENGE = 'GoalChallenge'
TABLE_NAME_GOAL_ACTION_POINT = 'GoalActionPoint'
TABLE_NAME_GOAL_ACTION_TOTAL = 'GoalActionTotal'
TABLE_NAME_GOAL_GRADE = 'GoalGrade'

MAX_EVAL_CNT = 200

EXEC_RUN = '1'  #実行中
EXEC_STOP = '9' #実行停止
EXEC_FAIL = '2' #実行失敗

def error(lambdaName, errorMsg):
  loggingDateStr=(datetime.now()).strftime('%Y/%m/%d %H:%M:%S')
  print(loggingDateStr + " " + lambdaName + " [error] " + errorMsg)
  return

#******************************************************************************
# * 関数名 | bulk-delete-organization
# * 概要   | 組織情報一括削除
# * 引数   | 組織キー
# * 戻り値 | なし
# * 詳細   | 引数の値をもとに、組織情報のデータを一括削除
# ******************************************************************************
def lambda_handler(event, context):
  organization_key = event['ORGANIZATION_KEY']
  try:
    bucket_name = event['BUCKET_NAME']
    
    #ユーザ作成状態更新(1:実行中)
    edit_user_make_status(organization_key, EXEC_RUN)
    
    user_data = get_member(organization_key)
    for user_row in user_data:
      #スタッフ情報削除
      delete_user(user_row["USER_ID"])
      #イメージ画像を削除
      delete_thubnail(user_row["USER_ID"], bucket_name)
      #ユーザ等級取得
      user_grade_data = get_user_grade(user_row['USER_ID'])
      for user_grade_row in user_grade_data :
        delete_user_grade(user_grade_row['USER_ID'], user_grade_row['GRADE_ID'])
    
    #等級情報削除
    grade_data = get_grade(organization_key)
    for grade_row in grade_data :
      delete_grade(grade_row['GRADE_ID'])
    
    #部署情報削除
    dep_data = get_department(organization_key)
    for dep_row in dep_data :
      delete_department(dep_row['DEPARTMENT_KEY'])
      
    #役職情報削除
    pos_data = get_position(organization_key)
    for pos_row in pos_data :
      delete_position(pos_row['POSITION_ID'])
      
    #行動要素削除
    act_data = get_action_element(organization_key)
    for act_row in act_data :
      delete_action_element(act_row['ACT_EMT_ID'])
    
    #評価関連情報削除
    period_data = get_period(organization_key)
    for period_row in period_data :
      goal_data = get_goal(period_row['PERIOD_ID'])
      for goal_row in goal_data :
        #目標情報削除
        delete_goal(goal_row['GOAL_ID'])
      
      goal_grade_data = get_goal_grade(period_row['PERIOD_ID'])
      for goal_grade_row in goal_grade_data :
        #目標等級情報削除
        delete_goal_grade(goal_grade_row['GOAL_ID'], goal_grade_row['GRADE_ID'])
      
      eval_data = get_goal_user(period_row['PERIOD_ID'])
      eval_cnt = 0
      for eval_row in eval_data :
        if eval_cnt < MAX_EVAL_CNT:
          #評価情報削除
          delete_goal_user(eval_row['GOAL_ID'], eval_row['USER_ID'])
          delete_goal_content(eval_row['GOAL_ID'], eval_row['USER_ID'])
          delete_goal_challenge(eval_row['GOAL_ID'], eval_row['USER_ID'])
          delete_goal_action_point(eval_row['GOAL_ID'], eval_row['USER_ID'])
          delete_goal_action_total(eval_row['GOAL_ID'], eval_row['USER_ID'])
          eval_cnt += 1
          
      todo_data = get_todo(period_row['PERIOD_ID'])
      for todo_row in todo_data :
        #ToDo情報削除
        delete_todo(todo_row['TODO_ID'], todo_row['TODO_EVAL_KBN'])
      
      #年度情報削除
      delete_period(period_row['PERIOD_ID'])
    
    #組織情報削除
    delete_organization(organization_key)
    
  except Exception as e:
    error("bulk-delete-organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
  return

#******************************************************************************
# * 関数名 | edit_user_make_status(organization_key, goal_make_status) 
# * 概要   | 目標作成状態更新関数
# * 引数   | organization_key：組織キー、goal_make_status：1:実行中 2:実行失敗 9:実行停止
# * 戻り値 | なし
# * 詳細   | 組織キーに一致する目標作成状態を更新 
# ******************************************************************************
def edit_user_make_status(organization_key, goal_make_status) :
  
  #システム日付(ミリ秒)
  now = datetime.now()
  system_date = now.strftime('%Y%m%d%H%M%S')
  
  table = dynamo_resource.Table(TABLE_NAME_ORGANIZATION)
  table.update_item(
    Key= {'ORGANIZATION_KEY': organization_key},
    UpdateExpression='set USER_MAKE_STATUS = :status, ' +          
                        'UPDATED_AT = :uat',
    ExpressionAttributeValues={
        ':status' : goal_make_status,
        ':uat' : system_date,
    }
  )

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
# * 関数名 | delete_grade(grade_id) 
# * 概要   | 等級情報削除関数
# * 引数   | grade_id：等級ID
# * 戻り値 | 主キーに紐づく等級情報
# * 詳細   | 主キーに一致する等級情報を取得して返却 
# ******************************************************************************
def delete_grade(grade_id) :
  table = dynamo_resource.Table(TABLE_NAME_GRADE)
  table.delete_item(
    Key={
      "GRADE_ID": grade_id,
    },
  )

#******************************************************************************
# * 関数名 | delete_organization(organization_key) 
# * 概要   | 組織情報削除関数
# * 引数   | organization_key：組織キー
# * 戻り値 | なし
# * 詳細   | 主キーに一致する組織情報を削除 
# ******************************************************************************
def delete_organization(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME_ORGANIZATION)
  table.delete_item(
    Key={
      "ORGANIZATION_KEY": organization_key,
    },
  )

#******************************************************************************
# * 関数名 | get_member(organization_key) 
# * 概要   | 組織キーに紐づくユーザ情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づくユーザ情報
# * 詳細   | 組織キーに紐づくユーザ情報を取得して返却
# ******************************************************************************
def get_member(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME_USER)
  
  items = table.query(
    IndexName='ORGANIZATION_KEY-END_WORKING_AT-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )

  items['Items'].sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return items['Items']

#******************************************************************************
# * 関数名 | delete_user(user_id) 
# * 概要   | ユーザ情報削除関数
# * 引数   | user_id：ユーザID
# * 戻り値 | なし
# * 詳細   | 主キーに一致するユーザ情報を削除 
# ******************************************************************************
def delete_user(user_id) :
  table = dynamo_resource.Table(TABLE_NAME_USER)
  table.delete_item(
    Key={
      "USER_ID": user_id,
    },
  )

#******************************************************************************
# * 関数名 | delete_thubnail(avater_name, bucket_name)
# * 概要   | サムネイル削除関数
# * 引数   | avater_name：サムネイルファイル名、bucket_name：バケット名
# * 戻り値 | なし
# * 詳細   | S3から引数のサムネイルファイル名に該当する画像を削除 
# ******************************************************************************
def delete_thubnail(avater_name, bucket_name) :
  
  s3_client = boto3.client('s3')
  bucket = bucket_name
  
  delFilename = 'avater/' + avater_name + '.jpg'
  s3_client.delete_object(Bucket=bucket, Key=delFilename)

  return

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
# * 関数名 | delete_user_grade(user_id, grade_id) 
# * 概要   | ユーザ等級情報削除関数
# * 引数   | user_id：ユーザID、grade_id：等級ID
# * 戻り値 | なし
# * 詳細   | 主キーに一致するユーザ等級情報を削除 
# ******************************************************************************
def delete_user_grade(user_id, grade_id) :
  table = dynamo_resource.Table(TABLE_NAME_USER_GRADE)
  table.delete_item(
    Key={
      "USER_ID": user_id,
      "GRADE_ID": grade_id
    },
  )

#******************************************************************************
# * 関数名 | get_department(organization_key) 
# * 概要   | 部署情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく部署情報情報
# * 詳細   | 組織キーに一致する部署情報を取得して返却 
# ******************************************************************************
def get_department(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME_DEPARTMENT)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_department(department_key) 
# * 概要   | 部所情報削除関数
# * 引数   | department_key：部署キー
# * 戻り値 | なし
# * 詳細   | 主キーに一致する部署情報を削除 
# ******************************************************************************
def delete_department(department_key) :
  table = dynamo_resource.Table(TABLE_NAME_DEPARTMENT)
  table.delete_item(
    Key={
      "DEPARTMENT_KEY": department_key,
    },
  )

#******************************************************************************
# * 関数名 | get_position(organization_key) 
# * 概要   | 役職情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく役職情報情報
# * 詳細   | 組織キーに一致する役職情報を取得して返却 
# ******************************************************************************
def get_position(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME_POSITION)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_position(position_id) 
# * 概要   | 役職情報削除関数
# * 引数   | position_id：役職ID
# * 戻り値 | 主キーに紐づく役職情報
# * 詳細   | 主キーに一致する役職情報を取得して返却 
# ******************************************************************************
def delete_position(position_id) :
  table = dynamo_resource.Table(TABLE_NAME_POSITION)
  table.delete_item(
    Key={
      "POSITION_ID": position_id,
    },
  )

#******************************************************************************
# * 関数名 | get_action_element(organization_key) 
# * 概要   | 行動要素情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく行動要素情報情報
# * 詳細   | 組織キーに一致する行動要素情報を取得して返却 
# ******************************************************************************
def get_action_element(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME_ACT_EMT)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_action_element(act_emt_id) 
# * 概要   | 行動要素情報削除関数
# * 引数   | act_emt_id：行動要素ID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する行動要素情報を削除 
# ******************************************************************************
def delete_action_element(act_emt_id) :
  table = dynamo_resource.Table(TABLE_NAME_ACT_EMT)
  table.delete_item(
    Key={
      "ACT_EMT_ID": act_emt_id,
    },
  )

#******************************************************************************
# * 関数名 | get_period(organization_key) 
# * 概要   | 年度情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく年度情報情報
# * 詳細   | 組織キーに一致する年度情報を取得して返却 
# ******************************************************************************
def get_period(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME_PERIOD)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  return response['Items']

#******************************************************************************
# * 関数名 | delete_period(period_id) 
# * 概要   | 年度情報削除関数
# * 引数   | period_id：年度キー
# * 戻り値 | なし
# * 詳細   | 主キーに一致する年度情報を削除 
# ******************************************************************************
def delete_period(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_PERIOD)
  table.delete_item(
    Key={
      "PERIOD_ID": period_id,
    },
  )

#******************************************************************************
# * 関数名 | get_goal(period_id) 
# * 概要   | 目標情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | PERIOD_ID-indexに紐づく目標情報
# * 詳細   | PERIOD_ID-indexに一致する目標情報を取得して返却  
# ******************************************************************************
def get_goal(period_id) :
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
# * 引数   | goal_dto：目標ID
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
# * 関数名 | get_goal_grade(period_id) 
# * 概要   | 目標等級情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する目標等級情報を取得して返却 
# ******************************************************************************
def get_goal_grade(period_id) :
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
# * 関数名 | get_evaluation(period_id) 
# * 概要   | 目標ユーザー情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する評価情報を取得して返却 
# ******************************************************************************
def get_goal_user(period_id) :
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
# * 関数名 | get_todo(period_id) 
# * 概要   | ToDo情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づくToDo情報
# * 詳細   | PERIOD_ID-indexに一致するToDo情報を取得して返却 
# ******************************************************************************
def get_todo(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_TODO)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_todo(todo_id, todo_eval_kbn) 
# * 概要   | ToDo情報削除関数(主キー)
# * 引数   | todo_id：ToDoID、todo_eval_kbn：評価区分(SELF/FIRST/SECOND)
# * 戻り値 | なし
# * 詳細   | 主キーに一致するTODO情報を削除 
# ******************************************************************************
def delete_todo(todo_id, todo_eval_kbn) :
  table = dynamo_resource.Table(TABLE_NAME_TODO)
  table.delete_item(
    Key={
      "TODO_ID": todo_id,
      "TODO_EVAL_KBN": todo_eval_kbn,
    },
  )