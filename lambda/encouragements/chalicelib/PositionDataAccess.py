import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Position'

#******************************************************************************
# * 関数名 | get_position(organization_key) 
# * 概要   | 役職情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく役職情報情報
# * 詳細   | 組織キーに一致する役職情報を取得して返却 
# ******************************************************************************
def get_position(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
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
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "POSITION_ID": position_id,
    },
  )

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
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return
