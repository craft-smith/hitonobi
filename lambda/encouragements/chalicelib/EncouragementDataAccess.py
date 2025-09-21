import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Encouragements'

#******************************************************************************
# * 関数名 | get_myself_comments(user_id, send_time_from, send_time_to) 
# * 概要   | ユーザIDに紐づくプラスの氣取得関数
# * 引数   | user_id：ユーザID、send_time_from：日時From、send_time_to：日時To
# * 戻り値 | プラスの氣情報
# * 詳細   | 引数の条件に一致するプラスの氣情報を取得して返却 
# ******************************************************************************
def get_myself_comments(user_id, send_time_from, send_time_to) :
  
  table = dynamo_resource.Table(TABLE_NAME)

  # 送信したプラスの氣を取得
  items = table.query(
    IndexName='SEND_USER_ID-SEND_TIME-index',
    KeyConditionExpression=Key("SEND_USER_ID").eq(user_id) & Key("SEND_TIME").between(send_time_from,send_time_to),
  )

  items_to = table.query(
    IndexName='TO_USER_ID-SEND_TIME-index',
    KeyConditionExpression=Key("TO_USER_ID").eq(user_id) & Key("SEND_TIME").between(send_time_from,send_time_to),
    ScanIndexForward = True
  )
  # 自分自信のプラスの氣を結合
  for item in items_to['Items']:
    items['Items'].append(item)

  # プラスの氣送信時刻でソート  
  items['Items'].sort(key=lambda x: x['SEND_TIME'])

  return items['Items']


#******************************************************************************
# * 関数名 | get_comments(organization_key, send_time_from, send_time_to) 
# * 概要   | 組織キーに紐づくプラスの氣取得関数
# * 引数   | organization_key：ユーザID、send_time_from：日時From、send_time_to：日時To
# * 戻り値 | プラスの氣情報
# * 詳細   | 引数の条件に一致するプラスの氣情報を取得して返却 
# ******************************************************************************
def get_comments(organization_key, send_time_from, send_time_to) :
  
  table = dynamo_resource.Table(TABLE_NAME)

  # 送信したプラスの氣を取得
  items = table.query(
    IndexName='ORGANIZATION_KEY-SEND_TIME-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key) & Key("SEND_TIME").between(send_time_from,send_time_to),
  )

  # プラスの氣送信時刻でソート  
  items['Items'].sort(key=lambda x: x['SEND_TIME'])

  return items['Items']

#******************************************************************************
# * 関数名 | get_primary_comment(send_key) 
# * 概要   | パーティションキーに紐づくプラスの氣取得関数
# * 引数   | send_key：送信キー
# * 戻り値 | プラスの氣情報
# * 詳細   | パーティションキーに一致するプラスの氣情報を取得して返却 
# ******************************************************************************
def get_primary_comment(send_key) :
  
  table = dynamo_resource.Table(TABLE_NAME)

  # 送信したプラスの氣を取得
  items = table.query(
    KeyConditionExpression=Key("SEND_KEY").eq(send_key),
  )

  return items['Items']

#******************************************************************************
# * 関数名 | entry_send_comment(encouragements_dto)
# * 概要   | プラスの氣登録関数
# * 引数   | encouragements_dto：プラスの氣送信情報
# * 戻り値 | なし
# * 詳細   | プラスの氣送信情報を登録 
# ******************************************************************************
def entry_send_comment(encouragements_dto) :
  item = {
    'SEND_KEY': encouragements_dto[0]['SEND_KEY'],
    'SEND_TIME': encouragements_dto[0]['SEND_TIME'],
    'ORGANIZATION_KEY': encouragements_dto[0]['ORGANIZATION_KEY'],
    'SEND_USER_ID': encouragements_dto[0]['SEND_USER_ID'],
    'SEND_USER_NAME': encouragements_dto[0]['SEND_USER_NAME'],
    'SEND_USER_NAME_FURIGANA': encouragements_dto[0]['SEND_USER_NAME_FURIGANA'],
    'SEND_USER_POSITION': encouragements_dto[0]['SEND_USER_POSITION'],
    'SEND_USER_AVATER': encouragements_dto[0]['SEND_USER_AVATER'],
    'SEND_START_WORKING_AT': encouragements_dto[0]['SEND_START_WORKING_AT'],
    'SEND_USER_DEPARTMENT_KEY': encouragements_dto[0]['SEND_USER_DEPARTMENT_KEY'],
    'SEND_USER_DEPARTMENT_NAME': encouragements_dto[0]['SEND_USER_DEPARTMENT_NAME'],
    'TO_USER_ID': encouragements_dto[0]['TO_USER_ID'],
    'TO_USER_NAME': encouragements_dto[0]['TO_USER_NAME'],
    'TO_USER_NAME_FURIGANA': encouragements_dto[0]['TO_USER_NAME_FURIGANA'],
    'TO_USER_POSITION': encouragements_dto[0]['TO_USER_POSITION'],
    'TO_USER_AVATER': encouragements_dto[0]['TO_USER_AVATER'],
    'TO_START_WORKING_AT': encouragements_dto[0]['TO_START_WORKING_AT'],
    'TO_USER_DEPARTMENT_KEY': encouragements_dto[0]['TO_USER_DEPARTMENT_KEY'],
    'TO_USER_DEPARTMENT_NAME': encouragements_dto[0]['TO_USER_DEPARTMENT_NAME'],
    'SEND_COMMENT': encouragements_dto[0]['SEND_COMMENT'],
    'NICE_COUNT': encouragements_dto[0]['NICE_COUNT'],
    'REPLY_FLG': encouragements_dto[0]['REPLY_FLG'],
    'SHOW_TITLE': encouragements_dto[0]['SHOW_TITLE'],
    'SHOW_SUBTITLE': encouragements_dto[0]['SHOW_SUBTITLE'],
    'SHOW_SEND_TIME': encouragements_dto[0]['SHOW_SEND_TIME']
  }

  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)

  return

#******************************************************************************
# * 関数名 | delete_send_comment(send_key)
# * 概要   | プラスの氣削除関数
# * 引数   | send_key：送信キー
# * 戻り値 | なし
# * 詳細   | プラスの氣送信情報を削除 
# ******************************************************************************
def delete_send_comment(send_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key= {'SEND_KEY': send_key}
  )
  return

#******************************************************************************
# * 関数名 | edit_comment_nice_count(send_key, nice_count) 
# * 概要   | いいね更新関数
# * 引数   | organization_dto：組織情報
# * 戻り値 | なし
# * 詳細   | 組織キーに一致する組織情報を更新 
# ******************************************************************************
def edit_comment_nice_count(send_key, nice_count) :
  table = dynamo_resource.Table(TABLE_NAME)

  # いいね数を更新
  table.update_item(
    Key= {'SEND_KEY': send_key},
    UpdateExpression='set NICE_COUNT = :N',
    ExpressionAttributeValues={
        ':N' : nice_count
    }
  )

  # 送信したプラスの氣を取得
  items = table.query(
    KeyConditionExpression=Key("SEND_KEY").eq(send_key),
  )

  return items['Items']
