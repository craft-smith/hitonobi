import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Department'

#******************************************************************************
# * 関数名 | get_department_primary(department_key) 
# * 概要   | 部署情報取得関数
# * 引数   | department_key：部署キー
# * 戻り値 | 部署キーに紐づく部署情報情報
# * 詳細   | 部署キーに一致する部署情報を取得して返却 
# ******************************************************************************
def get_department_primary(department_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  response = table.query(
    KeyConditionExpression=Key("DEPARTMENT_KEY").eq(department_key)
  )
  return response['Items']
