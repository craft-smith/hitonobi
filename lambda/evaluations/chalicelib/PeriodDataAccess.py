import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Period'

#******************************************************************************
# * 関数名 | get_period(organization_key) 
# * 概要   | 年度情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく年度情報情報
# * 詳細   | 組織キーに一致する年度情報を取得して返却 
# ******************************************************************************
def get_period(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  return response['Items']

#******************************************************************************
# * 関数名 | get_period_primary(period_id) 
# * 概要   | 年度情報取得関数(主キー)
# * 引数   | period_id：年度ID
# * 戻り値 | 年度IDに紐づく年度情報情報
# * 詳細   | 年度IDに一致する年度情報を取得して返却 
# ******************************************************************************
def get_period_primary(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  response = table.query(
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id)
  )
  return response['Items']

#******************************************************************************
# * 関数名 | delete_period(period_id) 
# * 概要   | 年度情報削除関数
# * 引数   | period_id：年度キー
# * 戻り値 | なし
# * 詳細   | 主キーに一致する年度情報を削除 
# ******************************************************************************
def delete_period(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "PERIOD_ID": period_id,
    },
  )

#******************************************************************************
# * 関数名 | entry_period(period_dto)
# * 概要   | 年度情報登録関数
# * 引数   | period_dto：年度情報
# * 戻り値 | なし
# * 詳細   | 年度情報を登録 
# ******************************************************************************
def entry_period(period_dto) :
  item = {
    'PERIOD_ID': period_dto[0]['PERIOD_ID'],
        'ORGANIZATION_KEY': period_dto[0]['ORGANIZATION_KEY'],
        'PERIOD_NAME': period_dto[0]['PERIOD_NAME'],
        'PERIOD_START_DATE': period_dto[0]['PERIOD_START_DATE'],
        'PERIOD_END_DATE': period_dto[0]['PERIOD_END_DATE'],
        'GOAL_INTERVAL': period_dto[0]['GOAL_INTERVAL'],
        'PERIOD_STATUS': period_dto[0]['PERIOD_STATUS'],
        'SYMBOL_MARK_1': period_dto[0]['SYMBOL_MARK_1'],
        'SYMBOL_MARK_2': period_dto[0]['SYMBOL_MARK_2'],
        'SYMBOL_MARK_3': period_dto[0]['SYMBOL_MARK_3'],
        'SYMBOL_MARK_4': period_dto[0]['SYMBOL_MARK_4'],
        'SYMBOL_MARK_5': period_dto[0]['SYMBOL_MARK_5'],
        'SYMBOL_POINT_1': period_dto[0]['SYMBOL_POINT_1'],
        'SYMBOL_POINT_2': period_dto[0]['SYMBOL_POINT_2'],
        'SYMBOL_POINT_3': period_dto[0]['SYMBOL_POINT_3'],
        'SYMBOL_POINT_4': period_dto[0]['SYMBOL_POINT_4'],
        'SYMBOL_POINT_5': period_dto[0]['SYMBOL_POINT_5'],
        'SYMBOL_EXAMPLE_1': period_dto[0]['SYMBOL_EXAMPLE_1'],
        'SYMBOL_EXAMPLE_2': period_dto[0]['SYMBOL_EXAMPLE_2'],
        'SYMBOL_EXAMPLE_3': period_dto[0]['SYMBOL_EXAMPLE_3'],
        'SYMBOL_EXAMPLE_4': period_dto[0]['SYMBOL_EXAMPLE_4'],
        'SYMBOL_EXAMPLE_5': period_dto[0]['SYMBOL_EXAMPLE_5'],
        'SYMBOL_EXPIRATION_1': period_dto[0]['SYMBOL_EXPIRATION_1'],
        'SYMBOL_EXPIRATION_2': period_dto[0]['SYMBOL_EXPIRATION_2'],
        'SYMBOL_EXPIRATION_3': period_dto[0]['SYMBOL_EXPIRATION_3'],
        'SYMBOL_EXPIRATION_4': period_dto[0]['SYMBOL_EXPIRATION_4'],
        'SYMBOL_EXPIRATION_5': period_dto[0]['SYMBOL_EXPIRATION_5'],
        'CREATED_AT': period_dto[0]['CREATED_AT'],
        'UPDATED_AT': period_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return

#******************************************************************************
# * 関数名 | update_period_status(period_id, period_status, update_at) 
# * 概要   | 年度情報の状態更新
# * 引数   | period_id：年度ID、period_status：状態、update_at：更新日時
# * 戻り値 | なし
# * 詳細   | 年度IDに一致する年度情報の状態を更新 
# ******************************************************************************
def update_period_status(period_id, period_status, update_at) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'PERIOD_ID': period_id},
    UpdateExpression='set PERIOD_STATUS = :staus, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':staus' : period_status,
        ':update_at' : update_at,
    }
  )
  return

