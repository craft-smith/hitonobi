import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Department'

#******************************************************************************
# * 関数名 | get_department_partition_key(department_key) 
# * 概要   | 部署情報取得関数
# * 引数   | department_key：部署キー
# * 戻り値 | パーティションキーに紐づく部署情報
# * 詳細   | パーティションキーに一致する部署情報を取得して返却 
# ******************************************************************************
def get_department_partition_key(department_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key('DEPARTMENT_KEY').eq(department_key)
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_department(organization_key) 
# * 概要   | 部署情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく部署情報情報
# * 詳細   | 組織キーに一致する部署情報を取得して返却 
# ******************************************************************************
def get_department(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_department(position_id) 
# * 概要   | 部所情報削除関数
# * 引数   | department_key：部署キー
# * 戻り値 | なし
# * 詳細   | 主キーに一致する部署情報を削除 
# ******************************************************************************
def delete_department(department_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "DEPARTMENT_KEY": department_key,
    },
  )

#******************************************************************************
# * 関数名 | entry_department(department_dto)
# * 概要   | 部署情報登録関数
# * 引数   | department_dto：部署情報
# * 戻り値 | なし
# * 詳細   | 部署情報を登録 
# ******************************************************************************
def entry_department(department_dto) :
  item = {
    'DEPARTMENT_KEY': department_dto[0]['DEPARTMENT_KEY'],
        'ORGANIZATION_KEY': department_dto[0]['ORGANIZATION_KEY'],
        'DEPARTMENT_NAME': department_dto[0]['DEPARTMENT_NAME'],
        'DEPARTMENT_NAME_FURIGANA': department_dto[0]['DEPARTMENT_NAME_FURIGANA'],
        'SHOW_ORDER': department_dto[0]['SHOW_ORDER'],
        'EXPIRATION': department_dto[0]['EXPIRATION'],
        'CREATED_AT': department_dto[0]['CREATED_AT'],
        'UPDATED_AT': department_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return
