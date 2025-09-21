import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Grade'

#******************************************************************************
# * 関数名 | get_grade(organization_key) 
# * 概要   | 等級情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく等級情報情報
# * 詳細   | 組織キーに一致する等級情報を取得して返却 
# ******************************************************************************
def get_grade(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  
  return response['Items']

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

#******************************************************************************
# * 関数名 | delete_grade(position_id) 
# * 概要   | 等級情報削除関数
# * 引数   | position_id：等級ID
# * 戻り値 | 主キーに紐づく等級情報
# * 詳細   | 主キーに一致する等級情報を取得して返却 
# ******************************************************************************
def delete_grade(grade_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "GRADE_ID": grade_id,
    },
  )

#******************************************************************************
# * 関数名 | entry_grade(position_dto)
# * 概要   | 等級情報登録関数
# * 引数   | grade_dto：等級情報
# * 戻り値 | なし
# * 詳細   | 等級情報を登録 
# ******************************************************************************
def entry_grade(grade_dto) :
  item = {
    'GRADE_ID': grade_dto[0]['GRADE_ID'],
        'ORGANIZATION_KEY': grade_dto[0]['ORGANIZATION_KEY'],
        'GRADE_NAME': grade_dto[0]['GRADE_NAME'],
        'USER_RANK': grade_dto[0]['USER_RANK'],
        'SHOW_ORDER': grade_dto[0]['SHOW_ORDER'],
        'EXPIRATION': grade_dto[0]['EXPIRATION'],
        'CREATED_AT': grade_dto[0]['CREATED_AT'],
        'UPDATED_AT': grade_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return
