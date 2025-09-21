import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Nice'

#******************************************************************************
# * 関数名 | get_primary_nice(send_key) 
# * 概要   | パーティションキーに紐づくいいね取得関数
# * 引数   | send_key：送信キー
# * 戻り値 | いいね情報
# * 詳細   | パーティションキーに一致するいいね情報を取得して返却 
# ******************************************************************************
def get_primary_nice(send_key) :
  
  table = dynamo_resource.Table(TABLE_NAME)

  # 主キーに紐づくいいね情報を取得
  items = table.query(
    KeyConditionExpression=Key("SEND_KEY").eq(send_key),
  )

  return items['Items']

#******************************************************************************
# * 関数名 | entry_send_nice(nice_dto)
# * 概要   | いいね登録関数
# * 引数   | nice_dto：いいね送信情報
# * 戻り値 | なし
# * 詳細   | いいね送信情報を登録 
# ******************************************************************************
def entry_send_nice(nice_dto) :
  item = {
    'SEND_KEY': nice_dto[0]['SEND_KEY'],
    'NICE_TIME': nice_dto[0]['NICE_TIME'],
    'ORGANIZATION_KEY': nice_dto[0]['ORGANIZATION_KEY'],
    'NICE_USER_ID': nice_dto[0]['NICE_USER_ID'],
    'NICE_USER_NAME': nice_dto[0]['NICE_USER_NAME'],
    'NICE_USER_NAME_FURIGANA': nice_dto[0]['NICE_USER_NAME_FURIGANA'],
    'NICE_USER_POSITION': nice_dto[0]['NICE_USER_POSITION'],
    'NICE_USER_AVATER': nice_dto[0]['NICE_USER_AVATER'],
    'NICE_START_WORKING_AT': nice_dto[0]['NICE_START_WORKING_AT']
  }

  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)

  return
