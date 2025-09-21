import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'UserGrade'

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

