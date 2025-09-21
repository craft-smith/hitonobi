import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Organization'

#******************************************************************************
# * 関数名 | get_organizations() 
# * 概要   | 組織情報取得関数
# * 引数   | なし
# * 戻り値 | 組織情報情報
# * 詳細   | 組織情報を取得して返却 
# ******************************************************************************
def get_organizations() :
  table = dynamo_resource.Table(TABLE_NAME)
  response = table.scan()
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_primary_organization(organization_key) 
# * 概要   | 組織キーに紐づく組織情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織情報
# * 詳細   | パーティションキーに一致する組織情報を取得して返却 
# ******************************************************************************
def get_primary_organization(organization_key) :
  
  table = dynamo_resource.Table(TABLE_NAME)

  # 主キーに紐づく組織情報を取得
  items = table.query(
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key),
  )

  return items['Items']

#******************************************************************************
# * 関数名 | delete_organization(organization_key) 
# * 概要   | 組織情報削除関数
# * 引数   | organization_key：組織キー
# * 戻り値 | なし
# * 詳細   | 主キーに一致する組織情報を削除 
# ******************************************************************************
def delete_organization(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "ORGANIZATION_KEY": organization_key,
    },
  )

#******************************************************************************
# * 関数名 | entry_organization(organization_dto)
# * 概要   | 組織情報登録関数
# * 引数   | organization_dto：組織情報
# * 戻り値 | なし
# * 詳細   | 組織情報を登録 
# ******************************************************************************
def entry_organization(organization_dto) :
  item = {
    'ORGANIZATION_KEY': organization_dto[0]['ORGANIZATION_KEY'],
    'ORGANIZATION_NAME': organization_dto[0]['ORGANIZATION_NAME'],
    'INITIAL_PASSWORD': organization_dto[0]['INITIAL_PASSWORD'],
    'COMMENT_MIN_STRING': organization_dto[0]['COMMENT_MIN_STRING'],
    'START_OPERATING_DATE': organization_dto[0]['START_OPERATING_DATE'],
    'END_OPERATING_DATE': organization_dto[0]['END_OPERATING_DATE'],
    'EXPIRATION': organization_dto[0]['EXPIRATION'],
    'USER_RANK_NAME_1': organization_dto[0]['USER_RANK_NAME_1'],
    'USER_RANK_NAME_2': organization_dto[0]['USER_RANK_NAME_2'],
    'USER_RANK_NAME_3': organization_dto[0]['USER_RANK_NAME_3'],
    'USER_RANK_NAME_4': organization_dto[0]['USER_RANK_NAME_4'],
    'USER_RANK_NAME_5': organization_dto[0]['USER_RANK_NAME_5'],
    'SYMBOL_MARK_1': organization_dto[0]['SYMBOL_MARK_1'],
    'SYMBOL_MARK_2': organization_dto[0]['SYMBOL_MARK_2'],
    'SYMBOL_MARK_3': organization_dto[0]['SYMBOL_MARK_3'],
    'SYMBOL_MARK_4': organization_dto[0]['SYMBOL_MARK_4'],
    'SYMBOL_MARK_5': organization_dto[0]['SYMBOL_MARK_5'],
    'SYMBOL_POINT_1': organization_dto[0]['SYMBOL_POINT_1'],
    'SYMBOL_POINT_2': organization_dto[0]['SYMBOL_POINT_2'],
    'SYMBOL_POINT_3': organization_dto[0]['SYMBOL_POINT_3'],
    'SYMBOL_POINT_4': organization_dto[0]['SYMBOL_POINT_4'],
    'SYMBOL_POINT_5': organization_dto[0]['SYMBOL_POINT_5'],
    'SYMBOL_EXAMPLE_1': organization_dto[0]['SYMBOL_EXAMPLE_1'],
    'SYMBOL_EXAMPLE_2': organization_dto[0]['SYMBOL_EXAMPLE_2'],
    'SYMBOL_EXAMPLE_3': organization_dto[0]['SYMBOL_EXAMPLE_3'],
    'SYMBOL_EXAMPLE_4': organization_dto[0]['SYMBOL_EXAMPLE_4'],
    'SYMBOL_EXAMPLE_5': organization_dto[0]['SYMBOL_EXAMPLE_5'],
    'SYMBOL_EXPIRATION_1': organization_dto[0]['SYMBOL_EXPIRATION_1'],
    'SYMBOL_EXPIRATION_2': organization_dto[0]['SYMBOL_EXPIRATION_2'],
    'SYMBOL_EXPIRATION_3': organization_dto[0]['SYMBOL_EXPIRATION_3'],
    'SYMBOL_EXPIRATION_4': organization_dto[0]['SYMBOL_EXPIRATION_4'],
    'SYMBOL_EXPIRATION_5': organization_dto[0]['SYMBOL_EXPIRATION_5'],
    'TOTAL_GOAL_TITLE_1': organization_dto[0]['TOTAL_GOAL_TITLE_1'],
    'TOTAL_GOAL_TITLE_2': organization_dto[0]['TOTAL_GOAL_TITLE_2'],
    'TOTAL_GOAL_TITLE_3': organization_dto[0]['TOTAL_GOAL_TITLE_3'],
    'HUMAN_POWER_TITLE': organization_dto[0]['HUMAN_POWER_TITLE'],
    'CHALLENGE_GOAL_TITLE': organization_dto[0]['CHALLENGE_GOAL_TITLE'],
    'TOTAL_TARGET_TITLE': organization_dto[0]['TOTAL_TARGET_TITLE'],
    'COMMENT_TITLE': organization_dto[0]['COMMENT_TITLE'],
    'LAST_CONFIRM_TITLE': organization_dto[0]['LAST_CONFIRM_TITLE'],
    'TASK_SELF_TITLE_1': organization_dto[0]['TASK_SELF_TITLE_1'],
    'TASK_SELF_TITLE_2': organization_dto[0]['TASK_SELF_TITLE_2'],
    'TASK_SELF_TITLE_3': organization_dto[0]['TASK_SELF_TITLE_3'],
    'TASK_MANAGE_TITLE_1': organization_dto[0]['TASK_MANAGE_TITLE_1'],
    'TASK_MANAGE_TITLE_2': organization_dto[0]['TASK_MANAGE_TITLE_2'],
    'TASK_MANAGE_TITLE_3': organization_dto[0]['TASK_MANAGE_TITLE_3'],
    'USER_MAKE_STATUS': organization_dto[0]['USER_MAKE_STATUS'],
    'GOAL_MAKE_STATUS': organization_dto[0]['GOAL_MAKE_STATUS'],
    'CREATED_AT': organization_dto[0]['CREATED_AT'],
    'UPDATED_AT': organization_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return

