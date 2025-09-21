import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'User'

#******************************************************************************
# * 関数名 | get_user_partition_key(user_id) 
# * 概要   | ユーザ情報取得関数
# * 引数   | user_id：ユーザID
# * 戻り値 | パーティションキーに紐づくユーザ情報
# * 詳細   | パーティションキーに一致するユーザ情報を取得して返却 
# ******************************************************************************
def get_user_partition_key(user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key('USER_ID').eq(user_id)
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_user_department_index(department_key) 
# * 概要   | ユーザ情報取得関数
# * 引数   | department_key：部署キー
# * 戻り値 | DEPARTMENT_KEY-indexに紐づくユーザ情報
# * 詳細   | DEPARTMENT_KEY-indexに一致するユーザ情報を取得して返却 
# ******************************************************************************
def get_user_department_index(department_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='DEPARTMENT_KEY-index',
    KeyConditionExpression=Key("DEPARTMENT_KEY").eq(department_key),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | edit_user_rank(user_id, user_rank) 
# * 概要   | ユーザランク更新関数
# * 引数   | user_id：ユーザID、user_rank：ユーザランク
# * 戻り値 | なし
# * 詳細   | ユーザIDに一致するユーザランクを更新 
# ******************************************************************************
def edit_user_rank(user_id, user_rank) :
  table = dynamo_resource.Table(TABLE_NAME)

  table.update_item(
    Key= {'USER_ID': user_id},
    UpdateExpression='set USER_RANK = :rank',
    ExpressionAttributeValues={
        ':rank' : user_rank,
    }
  )

  return

#******************************************************************************
# * 関数名 | get_member(organization_key) 
# * 概要   | 組織キーに紐づくユーザ情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づくユーザ情報
# * 詳細   | 組織キーに紐づくユーザ情報を取得して返却
# ******************************************************************************
def get_member(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  items = table.query(
    IndexName='ORGANIZATION_KEY-END_WORKING_AT-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )

  items['Items'].sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return items['Items']

#******************************************************************************
# * 関数名 | update_user_belongs(user_id, department_name, position_name) 
# * 概要   | 年度情報の状態更新
# * 引数   | user_id：ユーザID、department_name：部署名、position_name：役職名
# * 戻り値 | なし
# * 詳細   | 年度IDに一致する年度情報の状態を更新 
# ******************************************************************************
def update_user_belongs(user_id, department_name, position_name, update_at) :
  table = dynamo_resource.Table(TABLE_NAME)  
  table.update_item(
    Key= {'USER_ID': user_id},
    UpdateExpression='set DEPARTMENT_NAME = :department_name, ' + 
                        'POSITION_NAME = :position_name, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':department_name' : department_name,
        ':position_name' : position_name,
        ':update_at' : update_at,
    }
  )
  return