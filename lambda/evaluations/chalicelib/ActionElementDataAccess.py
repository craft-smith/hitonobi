import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'ActionElement'

#******************************************************************************
# * 関数名 | get_action_element(organization_key) 
# * 概要   | 行動要素情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく行動要素情報情報
# * 詳細   | 組織キーに一致する行動要素情報を取得して返却 
# ******************************************************************************
def get_action_element(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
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
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "ACT_EMT_ID": act_emt_id,
    },
  )

#******************************************************************************
# * 関数名 | entry_action_element(action_dto)
# * 概要   | 行動要素情報登録関数
# * 引数   | action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 行動要素情報を登録 
# ******************************************************************************
def entry_action_element(action_dto) :
  item = {
    'ACT_EMT_ID': action_dto[0]['ACT_EMT_ID'],
        'ORGANIZATION_KEY': action_dto[0]['ORGANIZATION_KEY'],
        'ACT_EMT_NAME': action_dto[0]['ACT_EMT_NAME'],
        'SHOW_ORDER': action_dto[0]['SHOW_ORDER'],
        'EXPIRATION': action_dto[0]['EXPIRATION'],
        'CREATED_AT': action_dto[0]['CREATED_AT'],
        'UPDATED_AT': action_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return
