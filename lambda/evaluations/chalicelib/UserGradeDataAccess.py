import boto3
from boto3.dynamodb.conditions import Key, Attr
from chalicelib import CommonUtil

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'UserGrade'

#******************************************************************************
# * 関数名 | get_user_grade_organization(organization_key, grade_id) 
# * 概要   | ユーザ等級情報取得関数
# * 引数   | organization_key：組織キー、grade_id：等級ID
# * 戻り値 | 組織キーと等級IDに紐づくユーザ等級情報情報
# * 詳細   | 組織キーと等級IDに一致するユーザ等級情報を取得して返却 
# ******************************************************************************
def get_user_grade_organization(organization_key, grade_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-GRADE_ID-index',
    KeyConditionExpression=Key('ORGANIZATION_KEY').eq(organization_key) & Key('GRADE_ID').eq(grade_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_user_grade(user_id) 
# * 概要   | ユーザ等級情報取得関数
# * 引数   | user_id：ユーザID、grade_id：等級ID
# * 戻り値 | ユーザIDに紐づくユーザ等級情報情報
# * 詳細   | ユーザIDに一致するユーザ等級情報を取得して返却 
# ******************************************************************************
def get_user_grade(user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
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
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "USER_ID": user_id,
      "GRADE_ID": grade_id
    },
  )

#******************************************************************************
# * 関数名 | entry_user_grade(usergrade_dto)
# * 概要   | ユーザ等級情報登録関数
# * 引数   | usergrade_dto：ユーザ等級情報
# * 戻り値 | なし
# * 詳細   | ユーザ等級情報を登録 
# ******************************************************************************
def entry_user_grade(usergrade_dto) :
  item = {
    'USER_ID': usergrade_dto[0]['USER_ID'],
        'GRADE_ID': usergrade_dto[0]['GRADE_ID'],
        'ORGANIZATION_KEY': usergrade_dto[0]['ORGANIZATION_KEY'],
        'GRADE_JOIN_DATE': usergrade_dto[0]['GRADE_JOIN_DATE'],
        'GRADE_LEAVE_DATE': usergrade_dto[0]['GRADE_LEAVE_DATE'],
        'GRADE_VALID_FLG': usergrade_dto[0]['GRADE_VALID_FLG'],
        'CREATED_AT': usergrade_dto[0]['CREATED_AT'],
        'UPDATED_AT': usergrade_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return

#******************************************************************************
# * 関数名 | edit_valid_data(user_id, grade_id, grade_valid_flg, grade_leave_date) 
# * 概要   | 有効状態更新関数
# * 引数   | user_id：ユーザID、grade_id：等級ID、grade_valid_flg：等級有効フラグ、grade_leave_date：等級離任日
# * 戻り値 | なし
# * 詳細   | ユーザID及び等級IDに一致するユーザ等級情報の有効フラグと離任日を更新 
# ******************************************************************************
def edit_valid_data(user_id, grade_id, grade_valid_flg, grade_leave_date) :
  table = dynamo_resource.Table(TABLE_NAME)

  table.update_item(
    Key= {'USER_ID': user_id, 'GRADE_ID': grade_id },
    UpdateExpression='set GRADE_VALID_FLG = :valid, GRADE_LEAVE_DATE = :leave',
    ExpressionAttributeValues={
        ':valid' : grade_valid_flg,
        ':leave' : grade_leave_date,
    }
  )
  return

#******************************************************************************
# * 関数名 | get_user_grade_organization_key(organization_key) 
# * 概要   | ユーザー等級情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づくユーザー等級情報情報
# * 詳細   | 組織キーに一致する等級有効フラグが「1:有効」のユーザー等級情報を取得して返却 
# ******************************************************************************
def get_user_grade_organization_key(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-GRADE_VALID_FLG-index',
    KeyConditionExpression=Key('ORGANIZATION_KEY').eq(organization_key) & Key('GRADE_VALID_FLG').eq(CommonUtil.VALID_FLG_ON),
    ScanIndexForward = True
  )
  
  return response['Items']