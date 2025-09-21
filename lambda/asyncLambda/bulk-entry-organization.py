import boto3
import datetime
import json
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

EXEC_RUN = '1'  #実行中
EXEC_STOP = '9' #実行停止
EXEC_FAIL = '2' #実行失敗

def error(lambdaName, errorMsg):
  loggingDateStr=(datetime.now()).strftime('%Y/%m/%d %H:%M:%S')
  print(loggingDateStr + " " + lambdaName + " [error] " + errorMsg)
  return

#******************************************************************************
# * 関数名 | bulk-entry-organization
# * 概要   | 組織情報一括登録
# * 引数   | 組織キー、
# * 戻り値 | なし
# * 詳細   | 引数の値をもとに、組織情報のデータを一括削除
# ******************************************************************************
def lambda_handler(event, context):
  organization_key = event['ORGANIZATION_KEY']
  try:
    bucket_name = event['BUCKET_NAME']
    user_json = json.loads(event['USER_JSON'])
    grade_json = json.loads(event['GRADE_JSON'])
    department_json = json.loads(event['DEPARTMENT_JSON'])
    position_json = json.loads(event['POSITION_JSON'])
    
    #ユーザ作成状態更新(1:実行中)
    edit_user_make_status(organization_key, EXEC_RUN)
    
    data = get_primary_organization(organization_key)
    initial_password = ''
    for row in data:
      if row["ORGANIZATION_KEY"] == organization_key :
        initial_password = row["INITIAL_PASSWORD"]
        break
    
    #等級登録
    for grade_json_row in grade_json:
      grade_dto = [{
        'GRADE_ID': grade_json_row['GRADE_ID'],
        'ORGANIZATION_KEY': grade_json_row['ORGANIZATION_KEY'],
        'GRADE_NAME': grade_json_row['GRADE_NAME'],
        'USER_RANK': grade_json_row['USER_RANK'],
        'SHOW_ORDER': grade_json_row['SHOW_ORDER'],
        'EXPIRATION': grade_json_row['EXPIRATION'],
        'CREATED_AT': grade_json_row['CREATED_AT'], 
        'UPDATED_AT': grade_json_row['UPDATED_AT'],     
      }]
      
      has_entry_grade = False
      #登録済み等級取得
      grade_data = get_grade(organization_key)
      for grade_row in grade_data:
        if grade_row["GRADE_NAME"] == grade_json_row['GRADE_NAME']:
          has_entry_grade = True
          break
      
      #等級JSONの等級名が未登録の場合、新規登録
      if has_entry_grade == False:
        entry_grade(grade_dto)
    
    
    #部署登録
    for department_json_row in department_json:
      department_dto = [{
        'DEPARTMENT_KEY': department_json_row['DEPARTMENT_KEY'],
        'ORGANIZATION_KEY': department_json_row['ORGANIZATION_KEY'],
        'DEPARTMENT_NAME': department_json_row['DEPARTMENT_NAME'],
        'DEPARTMENT_NAME_FURIGANA': department_json_row['DEPARTMENT_NAME_FURIGANA'],
        'SHOW_ORDER': department_json_row['SHOW_ORDER'],
        'EXPIRATION': department_json_row['EXPIRATION'],
        'CREATED_AT': department_json_row['CREATED_AT'], 
        'UPDATED_AT': department_json_row['UPDATED_AT'],     
      }]
      
      has_entry_department = False
      #登録済み部署取得
      department_data = get_department(organization_key)
      for department_row in department_data:
        if department_row["DEPARTMENT_NAME"] == department_json_row['DEPARTMENT_NAME']:
          has_entry_department = True
          break
      
      #部署JSONの部署名が未登録の場合、新規登録
      if has_entry_department == False:
        entry_department(department_dto)
    
    
    #役職登録
    for position_json_row in position_json:
      position_dto = [{
        'POSITION_ID': position_json_row['POSITION_ID'],
        'ORGANIZATION_KEY': position_json_row['ORGANIZATION_KEY'],
        'POSITION_NAME': position_json_row['POSITION_NAME'],
        'POSITION_NAME_FURIGANA': position_json_row['POSITION_NAME_FURIGANA'],
        'SHOW_ORDER': position_json_row['SHOW_ORDER'],
        'EXPIRATION': position_json_row['EXPIRATION'],
        'CREATED_AT': position_json_row['CREATED_AT'], 
        'UPDATED_AT': position_json_row['UPDATED_AT'],     
      }]
      
      has_entry_position = False
      #登録済み役職取得
      position_data = get_position(organization_key)
      for position_row in position_data:
        if position_row["POSITION_NAME"] == position_json_row['POSITION_NAME']:
          has_entry_position = True
          break
      
      #役職JSONの役職名が未登録の場合、新規登録
      if has_entry_position == False:
        entry_position(position_dto)
        
        
    #ユーザー登録
    for user_json_row in user_json:
      user_dto = [{
        'USER_ID': user_json_row['USER_ID'],
        'LOGIN_ID': user_json_row['LOGIN_ID'],
        'PASSWORD': initial_password,
        'ORGANIZATION_KEY': user_json_row['ORGANIZATION_KEY'],
        'DEPARTMENT_KEY': user_json_row['DEPARTMENT_KEY'],
        'DEPARTMENT_NAME': user_json_row['DEPARTMENT_NAME'],
        'USER_FAMILY_NAME': user_json_row['USER_FAMILY_NAME'],
        'USER_FAMILY_NAME_FURIGANA': user_json_row['USER_FAMILY_NAME_FURIGANA'],
        'USER_FIRST_NAME': user_json_row['USER_FIRST_NAME'],
        'USER_FIRST_NAME_FURIGANA': user_json_row['USER_FIRST_NAME_FURIGANA'],
        'USER_NAME': user_json_row['USER_NAME'],
        'USER_NAME_FURIGANA': user_json_row['USER_NAME_FURIGANA'],
        'USER_RANK': user_json_row['USER_RANK'],
        'POSITION_ID': user_json_row['POSITION_ID'],
        'POSITION_NAME': user_json_row['POSITION_NAME'],
        'SHOW_TITLE': user_json_row['SHOW_TITLE'],
        'USER_AVATER': user_json_row['USER_AVATER'],
        'START_WORKING_AT': user_json_row['START_WORKING_AT'],
        'END_WORKING_AT': user_json_row['END_WORKING_AT'],
        'EXPIRATION': user_json_row['EXPIRATION'],
        'CREATED_AT': user_json_row['CREATED_AT'],
        'UPDATED_AT': user_json_row['UPDATED_AT'],
        'GRADE_ID': user_json_row['GRADE_ID'],
        'GRADE_NAME': user_json_row['GRADE_NAME'],
        'GRADE_JOIN_DATE': user_json_row['GRADE_JOIN_DATE'],
        'GRADE_LEAVE_DATE': user_json_row['GRADE_LEAVE_DATE']        
      }]
      
      has_entry_user = False
      #登録ユーザー取得
      user_data = get_member(organization_key)
      for user_row in user_data:
        if user_row["LOGIN_ID"] == user_json_row['LOGIN_ID']:
          has_entry_user = True
          break
      
      #ユーザーJSONのログインIDが未登録の場合、新規登録
      if has_entry_user == False:
        #等級ID判定
        grade_id = '';
        grade_data_get = get_grade(organization_key)
        for grade_data_get_row in grade_data_get:
          if grade_data_get_row["GRADE_NAME"] == user_json_row['GRADE_NAME']:
            grade_id = grade_data_get_row["GRADE_ID"]
            break
        
        #部署キー判定
        department_key = '';
        department_data_get = get_department(organization_key)
        for department_data_get_row in department_data_get:
          if department_data_get_row["DEPARTMENT_NAME"] == user_json_row['DEPARTMENT_NAME']:
            department_key = department_data_get_row["DEPARTMENT_KEY"]
            break
        
        #役職ID判定
        position_id = '';
        position_data_get = get_position(organization_key)
        for position_data_get_row in position_data_get:
          if position_data_get_row["POSITION_NAME"] == user_json_row['POSITION_NAME']:
            position_id = position_data_get_row["POSITION_ID"]
            break
        
        entry_user(user_dto, department_key, position_id)
        copy_noimage_thubnail(user_dto[0]['USER_ID'], bucket_name)
        entry_user_grade(user_dto, grade_id)
          
    #ユーザ作成状態更新(9:実行停止)
    edit_user_make_status(organization_key, EXEC_STOP)
    
  except Exception as e:
    edit_user_make_status(organization_key, EXEC_STOP)
    error("bulk-entry-organization", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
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
# * 関数名 | get_primary_organization(organization_key) 
# * 概要   | 組織キーに紐づく組織情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織情報
# * 詳細   | パーティションキーに一致する組織情報を取得して返却 
# ******************************************************************************
def get_primary_organization(organization_key) :
  
  table = dynamo_resource.Table(TABLE_NAME_ORGANIZATION)

  # 主キーに紐づく組織情報を取得
  items = table.query(
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
  )

  return items['Items']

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
# * 関数名 | entry_user(user_dto)
# * 概要   | ユーザ情報登録関数
# * 引数   | user_dto：ユーザ情報
# * 戻り値 | なし
# * 詳細   | ユーザ情報を登録 
# ******************************************************************************
def entry_user(user_dto, department_key, position_id) :
  item = {
    'USER_ID': user_dto[0]['USER_ID'],
        'LOGIN_ID': user_dto[0]['LOGIN_ID'],
        'PASSWORD': user_dto[0]['PASSWORD'],
        'ORGANIZATION_KEY': user_dto[0]['ORGANIZATION_KEY'],
        'DEPARTMENT_KEY': department_key,
        'DEPARTMENT_NAME': user_dto[0]['DEPARTMENT_NAME'],
        'USER_FAMILY_NAME': user_dto[0]['USER_FAMILY_NAME'],
        'USER_FAMILY_NAME_FURIGANA': user_dto[0]['USER_FAMILY_NAME_FURIGANA'],
        'USER_FIRST_NAME': user_dto[0]['USER_FIRST_NAME'],
        'USER_FIRST_NAME_FURIGANA': user_dto[0]['USER_FIRST_NAME_FURIGANA'],
        'USER_NAME': user_dto[0]['USER_NAME'],
        'USER_NAME_FURIGANA': user_dto[0]['USER_NAME_FURIGANA'],
        'USER_RANK': user_dto[0]['USER_RANK'],
        'POSITION_ID': position_id,
        'POSITION_NAME': user_dto[0]['POSITION_NAME'],
        'SHOW_TITLE': user_dto[0]['SHOW_TITLE'],
        'USER_AVATER': user_dto[0]['USER_AVATER'],
        'START_WORKING_AT': user_dto[0]['START_WORKING_AT'],
        'END_WORKING_AT': user_dto[0]['END_WORKING_AT'],
        'EXPIRATION': user_dto[0]['EXPIRATION'],
        'CREATED_AT': user_dto[0]['CREATED_AT'],
        'UPDATED_AT': user_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME_USER)
  table.put_item(Item=item)
  return

#******************************************************************************
# * 関数名 | copy_noimage_thubnail(avater_name)
# * 概要   | NO_IMAGEサムネイルコピー関数
# * 引数   | avater_name：サムネイルファイル名、bucket_name：S3バケット名
# * 戻り値 | なし
# * 詳細   | NO_IMAGE画像をS3から取得し、引数のサムネイルファイル名でNO_IMAGE画像をS3バケットに登録 
# ******************************************************************************
def copy_noimage_thubnail(avater_name, bucket_name) :
  
  s3 = boto3.resource('s3')
  bucket = s3.Bucket(bucket_name)

  file_path = 'avater/NO_IMAGE.jpg'
  obj = bucket.Object(file_path)
  response = obj.get()
  no_image = response['Body'].read()
  
  key = 'avater/' + avater_name + '.jpg'

  bucket.put_object(
      Body = no_image,
      Key = key,
      ContentType='image/jpg'
  )

  return

#******************************************************************************
# * 関数名 | entry_user_grade(usergrade_dto)
# * 概要   | ユーザ等級情報登録関数
# * 引数   | usergrade_dto：ユーザ等級情報
# * 戻り値 | なし
# * 詳細   | ユーザ等級情報を登録 
# ******************************************************************************
def entry_user_grade(usergrade_dto, grade_id) :
  item = {
    'USER_ID': usergrade_dto[0]['USER_ID'],
        'GRADE_ID': grade_id,
        'ORGANIZATION_KEY': usergrade_dto[0]['ORGANIZATION_KEY'],
        'GRADE_JOIN_DATE': usergrade_dto[0]['GRADE_JOIN_DATE'],
        'GRADE_LEAVE_DATE': usergrade_dto[0]['GRADE_LEAVE_DATE'],
        'GRADE_VALID_FLG': '1', #有効
        'CREATED_AT': usergrade_dto[0]['CREATED_AT'],
        'UPDATED_AT': usergrade_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME_USER_GRADE)
  table.put_item(Item=item)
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
# * 関数名 | entry_grade(position_dto)
# * 概要   | 等級情報登録関数
# * 引数   | grade_dto：等級情報
# * 戻り値 | なし
# * 詳細   | 等級情報を登録 
# ******************************************************************************
def entry_grade(grade_dto) :
  item = {
    'GRADE_ID': grade_dto[0]['GRADE_ID'],
        'ORGANIZATION_KEY': grade_dto[0]['ORGANIZATION_KEY'],
        'GRADE_NAME': grade_dto[0]['GRADE_NAME'],
        'USER_RANK': grade_dto[0]['USER_RANK'],
        'SHOW_ORDER': grade_dto[0]['SHOW_ORDER'],
        'EXPIRATION': grade_dto[0]['EXPIRATION'],
        'CREATED_AT': grade_dto[0]['CREATED_AT'],
        'UPDATED_AT': grade_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME_GRADE)
  table.put_item(Item=item)
  return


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
# * 関数名 | entry_department(department_dto)
# * 概要   | 部署情報登録関数
# * 引数   | department_dto：部署情報
# * 戻り値 | なし
# * 詳細   | 部署情報を登録 
# ******************************************************************************
def entry_department(department_dto) :
  item = {
    'DEPARTMENT_KEY': department_dto[0]['DEPARTMENT_KEY'],
        'ORGANIZATION_KEY': department_dto[0]['ORGANIZATION_KEY'],
        'DEPARTMENT_NAME': department_dto[0]['DEPARTMENT_NAME'],
        'DEPARTMENT_NAME_FURIGANA': department_dto[0]['DEPARTMENT_NAME_FURIGANA'],
        'SHOW_ORDER': department_dto[0]['SHOW_ORDER'],
        'EXPIRATION': department_dto[0]['EXPIRATION'],
        'CREATED_AT': department_dto[0]['CREATED_AT'],
        'UPDATED_AT': department_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME_DEPARTMENT)
  table.put_item(Item=item)
  return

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
# * 関数名 | entry_position(position_dto)
# * 概要   | 役職情報登録関数
# * 引数   | position_dto：役職情報
# * 戻り値 | なし
# * 詳細   | 役職情報を登録 
# ******************************************************************************
def entry_position(position_dto) :
  item = {
    'POSITION_ID': position_dto[0]['POSITION_ID'],
        'ORGANIZATION_KEY': position_dto[0]['ORGANIZATION_KEY'],
        'POSITION_NAME': position_dto[0]['POSITION_NAME'],
        'POSITION_NAME_FURIGANA': position_dto[0]['POSITION_NAME_FURIGANA'],
        'SHOW_ORDER': position_dto[0]['SHOW_ORDER'],
        'EXPIRATION': position_dto[0]['EXPIRATION'],
        'CREATED_AT': position_dto[0]['CREATED_AT'],
        'UPDATED_AT': position_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME_POSITION)
  table.put_item(Item=item)
  return