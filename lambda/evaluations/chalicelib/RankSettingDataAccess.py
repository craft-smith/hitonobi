import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'RankSetting'

#******************************************************************************
# * 関数名 | get_rank_setting(organization_key) 
# * 概要   | ランク設定情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づくランク設定情報
# * 詳細   | 組織キーに一致するランク設定情報を取得して返却 
# ******************************************************************************
def get_rank_setting(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_rank_setting(rank_setting_id) 
# * 概要   | ランク設定情報削除関数
# * 引数   | rank_setting_id：ランク設定ID
# * 戻り値 | なし
# * 詳細   | 主キーに一致するランク設定情報を削除 
# ******************************************************************************
def delete_rank_setting(rank_setting_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "RANK_SETTING_ID": rank_setting_id,
    },
  )

#******************************************************************************
# * 関数名 | entry_rank_setting(rank_dto)
# * 概要   | ランク設定情報登録関数
# * 引数   | rank_dto：ランク設定情報
# * 戻り値 | なし
# * 詳細   | ランク設定情報を登録 
# ******************************************************************************
def entry_rank_setting(rank_dto) :
  item = {
    'RANK_SETTING_ID': rank_dto[0]['RANK_SETTING_ID'],
    'ORGANIZATION_KEY': rank_dto[0]['ORGANIZATION_KEY'],
    'RANK_SETTING_NAME': rank_dto[0]['RANK_SETTING_NAME'],
    'RANK_SCORE_START': rank_dto[0]['RANK_SCORE_START'],
    'RANK_SCORE_END': rank_dto[0]['RANK_SCORE_END'],
    'SHOW_ORDER': rank_dto[0]['SHOW_ORDER'],
    'CREATED_AT': rank_dto[0]['CREATED_AT'],
    'UPDATED_AT': rank_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return
