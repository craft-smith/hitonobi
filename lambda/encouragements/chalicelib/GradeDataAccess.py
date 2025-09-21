import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Grade'

#******************************************************************************
# * 関数名 | get_grade_partition_key(grade_id) 
# * 概要   | 等級情報取得関数
# * 引数   | grade_id：等級ID
# * 戻り値 | 等級IDに紐づく等級情報
# * 詳細   | パーティションキーに一致する等級情報を取得して返却 
# ******************************************************************************
def get_grade_partition_key(grade_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key('GRADE_ID').eq(grade_id)
  )
  
  return response['Items']

