import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'User'

#******************************************************************************
# * 関数名 | get_user(login_id, password) 
# * 概要   | ユーザ情報取得関数
# * 引数   | login_id：ログインID、password：パスワード（AES192）
# * 戻り値 | 主キーに紐づくユーザ情報
# * 詳細   | 主キーに一致するユーザ情報を取得して返却 
# ******************************************************************************
def get_user(login_id, password) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='LOGIN_ID-PASSWORD-index',
    KeyConditionExpression=Key('LOGIN_ID').eq(login_id) & Key('PASSWORD').eq(password),
    ScanIndexForward = True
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
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key('USER_ID').eq(user_id)
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_user(user_id) 
# * 概要   | ユーザ情報削除関数
# * 引数   | user_id：ユーザID
# * 戻り値 | 主キーに紐づくユーザ情報
# * 詳細   | 主キーに一致するユーザ情報を取得して返却 
# ******************************************************************************
def delete_user(user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "USER_ID": user_id,
    },
  )

#******************************************************************************
# * 関数名 | entry_user(user_dto)
# * 概要   | ユーザ情報登録関数
# * 引数   | user_dto：ユーザ情報
# * 戻り値 | なし
# * 詳細   | ユーザ情報を登録 
# ******************************************************************************
def entry_user(user_dto) :
  item = {
    'USER_ID': user_dto[0]['USER_ID'],
        'LOGIN_ID': user_dto[0]['LOGIN_ID'],
        'PASSWORD': user_dto[0]['PASSWORD'],
        'ORGANIZATION_KEY': user_dto[0]['ORGANIZATION_KEY'],
        'DEPARTMENT_KEY': user_dto[0]['DEPARTMENT_KEY'],
        'DEPARTMENT_NAME': user_dto[0]['DEPARTMENT_NAME'],
        'USER_FAMILY_NAME': user_dto[0]['USER_FAMILY_NAME'],
        'USER_FAMILY_NAME_FURIGANA': user_dto[0]['USER_FAMILY_NAME_FURIGANA'],
        'USER_FIRST_NAME': user_dto[0]['USER_FIRST_NAME'],
        'USER_FIRST_NAME_FURIGANA': user_dto[0]['USER_FIRST_NAME_FURIGANA'],
        'USER_NAME': user_dto[0]['USER_NAME'],
        'USER_NAME_FURIGANA': user_dto[0]['USER_NAME_FURIGANA'],
        'USER_RANK': user_dto[0]['USER_RANK'],
        'POSITION_ID': user_dto[0]['POSITION_ID'],
        'POSITION_NAME': user_dto[0]['POSITION_NAME'],
        'SHOW_TITLE': user_dto[0]['SHOW_TITLE'],
        'USER_AVATER': user_dto[0]['USER_AVATER'],
        'START_WORKING_AT': user_dto[0]['START_WORKING_AT'],
        'END_WORKING_AT': user_dto[0]['END_WORKING_AT'],
        'EXPIRATION': user_dto[0]['EXPIRATION'],
        'CREATED_AT': user_dto[0]['CREATED_AT'],
        'UPDATED_AT': user_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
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
# * 関数名 | password_change(user_id, password) 
# * 概要   | パスワード更新関数
# * 引数   | user_id：ユーザID、password: パスワード
# * 戻り値 | なし
# * 詳細   | ユーザIDに一致するパスワードを更新 
# ******************************************************************************
def password_change(user_id, password) :
  table = dynamo_resource.Table(TABLE_NAME)

  table.update_item(
    Key= {'USER_ID': user_id},
    UpdateExpression='set PASSWORD = :pass',
    ExpressionAttributeValues={
        ':pass' : password,
    }
  )
   
  return

#******************************************************************************
# * 関数名 | edit_expiration(user_id, password, expiration) 
# * 概要   | 使用状態更新関数
# * 引数   | user_id：ユーザID、password：パスワード, expiration：使用状態
# * 戻り値 | なし
# * 詳細   | ユーザID及びパスワードに一致するユーザ情報の使用状態を更新 
# ******************************************************************************
def edit_expiration(user_id, expiration) :
  table = dynamo_resource.Table(TABLE_NAME)

  table.update_item(
    Key= {'USER_ID': user_id},
    UpdateExpression='set EXPIRATION = :exp',
    ExpressionAttributeValues={
        ':exp' : expiration,
    }
  )

  return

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