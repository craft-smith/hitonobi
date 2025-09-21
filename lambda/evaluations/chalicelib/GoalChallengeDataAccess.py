import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'GoalChallenge'

#******************************************************************************
# * 関数名 | get_goal_challenge(goal_id, user_id) 
# * 概要   | 目標チャレンジ情報取得関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーに一致する評価情報を取得して返却 
# ******************************************************************************
def get_goal_challenge(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('USER_ID').eq(user_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_goal_challenge_period_index(period_id) 
# * 概要   | 目標チャレンジ情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく目標チャレンジ情報
# * 詳細   | PERIOD_ID-indexに一致する目標チャレンジ情報を取得して返却 
# ******************************************************************************
def get_goal_challenge_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_goal_challenge(goal_id, user_id) 
# * 概要   | 目標チャレンジ情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標チャレンジ情報を削除 
# ******************************************************************************
def delete_goal_challenge(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | update_chggoal_score_self(group_id, eval_no, evaluation_actemt_dto) 
# * 概要   | 評価情報のチャレンジ目標の自己評価更新関数
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：チャレンジ目標評価情報
# * 戻り値 | なし
# * 詳細   | グループ番号に一致するチャレンジ目標の自己/一次評価を更新 
# ******************************************************************************
def update_chggoal_score_self(eval_no, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set CHG_GOAL_1_SELF_SCORE_' + str(eval_no) + ' = :chg_self_1, ' + 
                        'CHG_GOAL_2_SELF_SCORE_' + str(eval_no) + ' = :chg_self_2, ' +
                        'CHG_GOAL_3_SELF_SCORE_' + str(eval_no) + ' = :chg_self_3, ' +
                        'CHG_GOAL_4_SELF_SCORE_' + str(eval_no) + ' = :chg_self_4, ' +
                        'CHG_GOAL_1_FIRST_SCORE_' + str(eval_no) + ' = :chg_first_1, ' +
                        'CHG_GOAL_2_FIRST_SCORE_' + str(eval_no) + ' = :chg_first_2, ' +
                        'CHG_GOAL_3_FIRST_SCORE_' + str(eval_no) + ' = :chg_first_3, ' +
                        'CHG_GOAL_4_FIRST_SCORE_' + str(eval_no) + ' = :chg_first_4, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':chg_self_1' : str(evaluation_actemt_dto[0]['CHG_GOAL_1_SELF_SCORE']),
        ':chg_self_2' : str(evaluation_actemt_dto[0]['CHG_GOAL_2_SELF_SCORE']),
        ':chg_self_3' : str(evaluation_actemt_dto[0]['CHG_GOAL_3_SELF_SCORE']),
        ':chg_self_4' : str(evaluation_actemt_dto[0]['CHG_GOAL_4_SELF_SCORE']),
        ':chg_first_1' : str(evaluation_actemt_dto[0]['CHG_GOAL_1_FIRST_SCORE']),
        ':chg_first_2' : str(evaluation_actemt_dto[0]['CHG_GOAL_2_FIRST_SCORE']),
        ':chg_first_3' : str(evaluation_actemt_dto[0]['CHG_GOAL_3_FIRST_SCORE']),
        ':chg_first_4' : str(evaluation_actemt_dto[0]['CHG_GOAL_4_FIRST_SCORE']),
        ':update_at' : update_at,
    }
  )
  return

#******************************************************************************
# * 関数名 | update_chggoal_score_first(group_id, eval_no, evaluation_actemt_dto) 
# * 概要   | 評価情報のチャレンジ目標の一次評価更新関数
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：チャレンジ目標評価情報
# * 戻り値 | なし
# * 詳細   | グループ番号に一致するチャレンジ目標の自己/一次評価を更新 
# ******************************************************************************
def update_chggoal_score_first(eval_no, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set CHG_GOAL_1_FIRST_SCORE_' + str(eval_no) + ' = :chg_first_1, ' + 
                        'CHG_GOAL_2_FIRST_SCORE_' + str(eval_no) + ' = :chg_first_2, ' +
                        'CHG_GOAL_3_FIRST_SCORE_' + str(eval_no) + ' = :chg_first_3, ' +
                        'CHG_GOAL_4_FIRST_SCORE_' + str(eval_no) + ' = :chg_first_4, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':chg_first_1' : str(evaluation_actemt_dto[0]['CHG_GOAL_1_FIRST_SCORE']),
        ':chg_first_2' : str(evaluation_actemt_dto[0]['CHG_GOAL_2_FIRST_SCORE']),
        ':chg_first_3' : str(evaluation_actemt_dto[0]['CHG_GOAL_3_FIRST_SCORE']),
        ':chg_first_4' : str(evaluation_actemt_dto[0]['CHG_GOAL_4_FIRST_SCORE']),
        ':update_at' : update_at,
    }
  )
  return

#******************************************************************************
# * 関数名 | update_total_score(goal_id, user_id, evaluation_actemt_dto) 
# * 概要   | 評価情報の合計値関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、evaluation_actemt_dto：合計値情報
# * 戻り値 | なし
# * 詳細   | 自己/一次評価の合計値を更新 
# ******************************************************************************
def update_total_score(goal_id, user_id, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set CHG_GOAL_1_SELF_SCORE_TOTAL = :chg_goal1_self_total, ' + 
                        'CHG_GOAL_2_SELF_SCORE_TOTAL = :chg_goal2_self_total, ' +
                        'CHG_GOAL_3_SELF_SCORE_TOTAL = :chg_goal3_self_total, ' +
                        'CHG_GOAL_4_SELF_SCORE_TOTAL = :chg_goal4_self_total, ' +
                        'CHG_GOAL_1_FIRST_SCORE_TOTAL = :chg_goal1_first_total, ' +
                        'CHG_GOAL_2_FIRST_SCORE_TOTAL = :chg_goal2_first_total, ' +
                        'CHG_GOAL_3_FIRST_SCORE_TOTAL = :chg_goal3_first_total, ' +
                        'CHG_GOAL_4_FIRST_SCORE_TOTAL = :chg_goal4_first_total, ' +
                        'CHG_GOAL_1_SECOND_SCORE_TOTAL = :chg_goal1_second_total, ' +
                        'CHG_GOAL_2_SECOND_SCORE_TOTAL = :chg_goal2_second_total, ' +
                        'CHG_GOAL_3_SECOND_SCORE_TOTAL = :chg_goal3_second_total, ' +
                        'CHG_GOAL_4_SECOND_SCORE_TOTAL = :chg_goal4_second_total, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':chg_goal1_self_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_1_SELF_SCORE_TOTAL']),
        ':chg_goal2_self_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_2_SELF_SCORE_TOTAL']),
        ':chg_goal3_self_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_3_SELF_SCORE_TOTAL']),
        ':chg_goal4_self_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_4_SELF_SCORE_TOTAL']),
        ':chg_goal1_first_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_1_FIRST_SCORE_TOTAL']),
        ':chg_goal2_first_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_2_FIRST_SCORE_TOTAL']),
        ':chg_goal3_first_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_3_FIRST_SCORE_TOTAL']),
        ':chg_goal4_first_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_4_FIRST_SCORE_TOTAL']),
        ':chg_goal1_second_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_1_SECOND_SCORE_TOTAL']),
        ':chg_goal2_second_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_2_SECOND_SCORE_TOTAL']),
        ':chg_goal3_second_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_3_SECOND_SCORE_TOTAL']),
        ':chg_goal4_second_total' : str(evaluation_actemt_dto[0]['CHG_GOAL_4_SECOND_SCORE_TOTAL']),
        ':update_at' : evaluation_actemt_dto[0]['UPDATED_AT'],
    }
  )
  
#******************************************************************************
# * 関数名 | update_chggoal_second_score(group_id, evaluation_actemt_dto) 
# * 概要   | 評価情報のチャレンジ目標の二次評価更新関数
# * 引数   | group_id：グループ番号、evaluation_actemt_dto：チャレンジ目標評価情報
# * 戻り値 | なし
# * 詳細   | グループ番号に一致するチャレンジ目標の二次評価を更新 
# ******************************************************************************
def update_chggoal_second_score(group_id, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  chg_second_val = evaluation_actemt_dto[0]['CHG_GOAL_SECOND_SCORE']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  #チャレンジ目標1
  if group_id == 1 :
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set CHG_GOAL_1_SECOND_SCORE_TOTAL = :chg_second, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':chg_second' : str(chg_second_val),
          ':update_at' : update_at,
      }
    )
  #チャレンジ目標2
  elif group_id == 2 :
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set CHG_GOAL_2_SECOND_SCORE_TOTAL = :chg_second, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':chg_second' : str(chg_second_val),
          ':update_at' : update_at,
      }
    )
  #チャレンジ目標3
  elif group_id == 3 :
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set CHG_GOAL_3_SECOND_SCORE_TOTAL = :chg_second, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':chg_second' : str(chg_second_val),
          ':update_at' : update_at,
      }
    )
  #チャレンジ目標4
  elif group_id == 4 :
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set CHG_GOAL_4_SECOND_SCORE_TOTAL = :chg_second, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':chg_second' : str(chg_second_val),
          ':update_at' : update_at,
      }
    )