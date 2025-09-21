import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Position'

#******************************************************************************
# * 関数名 | get_position_primary(position_id) 
# * 概要   | 役職情報取得関数
# * 引数   | position_id：役職ID
# * 戻り値 | 役職IDに紐づく役職情報情報
# * 詳細   | 役職IDに一致する役職情報を取得して返却 
# ******************************************************************************
def get_position_primary(position_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  response = table.query(
    KeyConditionExpression=Key("POSITION_ID").eq(position_id)
  )
  return response['Items']

