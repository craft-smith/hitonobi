import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Organization'

#******************************************************************************
# * 関数名 | get_organization(organization_key) 
# * 概要   | 組織情報取得関数
# * 引数   | organization_key：組織キー
# * 戻り値 | 主キーに紐づく組織情報情報
# * 詳細   | 主キーに一致する組織情報を取得して返却 
# ******************************************************************************
def get_organization(organization_key) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key('ORGANIZATION_KEY').eq(organization_key)
  )
  
  return response['Items']


#******************************************************************************
# * 関数名 | edit_organization(organization_dto) 
# * 概要   | 組織情報更新関数
# * 引数   | organization_dto：組織情報
# * 戻り値 | なし
# * 詳細   | 組織キーに一致する組織情報を更新 
# ******************************************************************************
def edit_organization(organization_dto) :
  table = dynamo_resource.Table(TABLE_NAME)

  organization_key = organization_dto[0]['ORGANIZATION_KEY']
  organization_name = organization_dto[0]['ORGANIZATION_NAME']
  initial_password = organization_dto[0]['INITIAL_PASSWORD']
  comment_min_string = organization_dto[0]['COMMENT_MIN_STRING']
  
  user_rank_name_1 = organization_dto[0]['USER_RANK_NAME_1']
  user_rank_name_2 = organization_dto[0]['USER_RANK_NAME_2']
  user_rank_name_3 = organization_dto[0]['USER_RANK_NAME_3']
  user_rank_name_4 = organization_dto[0]['USER_RANK_NAME_4']
  user_rank_name_5 = organization_dto[0]['USER_RANK_NAME_5']
  total_goal_title_1 = organization_dto[0]['TOTAL_GOAL_TITLE_1']
  total_goal_title_2 = organization_dto[0]['TOTAL_GOAL_TITLE_2']
  total_goal_title_3 = organization_dto[0]['TOTAL_GOAL_TITLE_3']
  human_power_title = organization_dto[0]['HUMAN_POWER_TITLE']
  challengr_goal_title = organization_dto[0]['CHALLENGE_GOAL_TITLE']
  total_target_tirle = organization_dto[0]['TOTAL_TARGET_TITLE']
  comment_title = organization_dto[0]['COMMENT_TITLE']
  last_confirm_title = organization_dto[0]['LAST_CONFIRM_TITLE']
  task_self_title_1 = organization_dto[0]['TASK_SELF_TITLE_1']
  task_self_title_2 = organization_dto[0]['TASK_SELF_TITLE_2']
  task_self_title_3 = organization_dto[0]['TASK_SELF_TITLE_3']
  task_manage_title_1 = organization_dto[0]['TASK_MANAGE_TITLE_1']
  task_manage_title_2 = organization_dto[0]['TASK_MANAGE_TITLE_2']
  task_manage_title_3 = organization_dto[0]['TASK_MANAGE_TITLE_3']
  
  table.update_item(
    Key= {'ORGANIZATION_KEY': organization_key},
    UpdateExpression='set ORGANIZATION_NAME = :name, ' + 
                        'INITIAL_PASSWORD = :pass, ' + 
                        'COMMENT_MIN_STRING = :min, ' +
                        'USER_RANK_NAME_1 = :rank1, ' +
                        'USER_RANK_NAME_2 = :rank2, ' +
                        'USER_RANK_NAME_3 = :rank3, ' +
                        'USER_RANK_NAME_4 = :rank4, ' +
                        'USER_RANK_NAME_5 = :rank5, ' +
                        'TOTAL_GOAL_TITLE_1 = :total1, ' +
                        'TOTAL_GOAL_TITLE_2 = :total2, ' +
                        'TOTAL_GOAL_TITLE_3 = :total3, ' +
                        'HUMAN_POWER_TITLE = :human_title, ' +
                        'CHALLENGE_GOAL_TITLE = :challenge_title, ' +
                        'TOTAL_TARGET_TITLE = :total_target_tirle, ' +
                        'COMMENT_TITLE = :comment_title, ' +
                        'LAST_CONFIRM_TITLE = :last_confirm_title, ' +
                        'TASK_SELF_TITLE_1 = :self1, ' +
                        'TASK_SELF_TITLE_2 = :self2, ' +
                        'TASK_SELF_TITLE_3 = :self3, ' +
                        'TASK_MANAGE_TITLE_1 = :manage1, ' +
                        'TASK_MANAGE_TITLE_2 = :manage2, ' +
                        'TASK_MANAGE_TITLE_3 = :manage3',
    ExpressionAttributeValues={
        ':name' : organization_name,
        ':pass' : initial_password,
        ':min' : comment_min_string,
        ':rank1' : user_rank_name_1,
        ':rank2' : user_rank_name_2,
        ':rank3' : user_rank_name_3,
        ':rank4' : user_rank_name_4,
        ':rank5' : user_rank_name_5,
        ':total1' : total_goal_title_1,
        ':total2' : total_goal_title_2,
        ':total3' : total_goal_title_3,
        ':human_title' : human_power_title,
        ':challenge_title' : challengr_goal_title,
        ':total_target_tirle' : total_target_tirle,
        ':comment_title' : comment_title,
        ':last_confirm_title' : last_confirm_title,
        ':self1' : task_self_title_1,
        ':self2' : task_self_title_2,
        ':self3' : task_self_title_3,
        ':manage1' : task_manage_title_1,
        ':manage2' : task_manage_title_2,
        ':manage3' : task_manage_title_3,
    }
  )
  response = table.query(
    KeyConditionExpression=Key('ORGANIZATION_KEY').eq(organization_key)
  )
  
  return response['Items']
