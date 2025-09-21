import boto3
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime as dt

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Session'

# セッション情報を取得する
def get_session(user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  response = table.query(
    KeyConditionExpression=Key('USER_ID').eq(user_id)
  )
  return response['Items']

# セッション情報を削除する
def delete_session(user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "USER_ID": user_id,
    },
  )

# セッション情報を作成する
def create_session(session_id, user_id, password, organaization_key) :
  tdatetime = dt.now()
  create_at = tdatetime.strftime("%Y%m%d%H%M%S")
  yukokigen_at = create_at

  item = {
    "USER_ID": user_id,
    "SESSION_ID": session_id,
    "PASSWORD": password,
    "ORGANIZATION_KEY": organaization_key,
    "CREATED_AT": create_at,
    "YUKOKIGEN_AT": yukokigen_at
  }
  
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)

  return item