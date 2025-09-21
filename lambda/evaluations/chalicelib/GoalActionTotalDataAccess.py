import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'GoalActionTotal'

#******************************************************************************
# * 関数名 | get_goal_actiontotal(goal_id, user_id) 
# * 概要   | 目標行動合計情報取得関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーに一致する評価情報を取得して返却 
# ******************************************************************************
def get_goal_actiontotal(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('USER_ID').eq(user_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_goal_actiontotal_period_index(period_id) 
# * 概要   | 目標行動合計情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく目標行動合計情報
# * 詳細   | PERIOD_ID-indexに一致する目標行動合計情報を取得して返却 
# ******************************************************************************
def get_goal_actiontotal_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_goal_actiontotal(goal_id, user_id) 
# * 概要   | 目標行動合計情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標行動合計情報を削除 
# ******************************************************************************
def delete_goal_actiontotal(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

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
    UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL = :emt1_goal1_self_total, ' + 
                        'ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL = :emt1_goal2_self_total, ' +
                        'ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL = :emt2_goal1_self_total, ' +
                        'ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL = :emt2_goal2_self_total, ' +
                        'ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL = :emt3_goal1_self_total, ' +
                        'ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL = :emt3_goal2_self_total, ' +
                        'ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL = :emt4_goal1_self_total, ' +
                        'ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL = :emt4_goal2_self_total, ' +
                        'ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL = :emt5_goal1_self_total, ' +
                        'ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL = :emt5_goal2_self_total, ' +
                        'ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL = :emt6_goal1_self_total, ' +
                        'ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL = :emt6_goal2_self_total, ' +
                        'ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL = :emt1_goal1_first_total, ' +
                        'ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL = :emt1_goal2_first_total, ' +
                        'ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL = :emt2_goal1_first_total, ' +
                        'ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL = :emt2_goal2_first_total, ' +
                        'ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL = :emt3_goal1_first_total, ' +
                        'ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL = :emt3_goal2_first_total, ' +
                        'ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL = :emt4_goal1_first_total, ' +
                        'ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL = :emt4_goal2_first_total, ' +
                        'ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL = :emt5_goal1_first_total, ' +
                        'ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL = :emt5_goal2_first_total, ' +
                        'ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL = :emt6_goal1_first_total, ' +
                        'ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL = :emt6_goal2_first_total, ' +
                        'ACT_EMT_1_GOAL1_SECOND_SCORE = :emt1_goal1_second_score, ' +
                        'ACT_EMT_1_GOAL2_SECOND_SCORE = :emt1_goal2_second_score, ' +
                        'ACT_EMT_2_GOAL1_SECOND_SCORE = :emt2_goal1_second_score, ' +
                        'ACT_EMT_2_GOAL2_SECOND_SCORE = :emt2_goal2_second_score, ' +
                        'ACT_EMT_3_GOAL1_SECOND_SCORE = :emt3_goal1_second_score, ' +
                        'ACT_EMT_3_GOAL2_SECOND_SCORE = :emt3_goal2_second_score, ' +
                        'ACT_EMT_4_GOAL1_SECOND_SCORE = :emt4_goal1_second_score, ' +
                        'ACT_EMT_4_GOAL2_SECOND_SCORE = :emt4_goal2_second_score, ' +
                        'ACT_EMT_5_GOAL1_SECOND_SCORE = :emt5_goal1_second_score, ' +
                        'ACT_EMT_5_GOAL2_SECOND_SCORE = :emt5_goal2_second_score, ' +
                        'ACT_EMT_6_GOAL1_SECOND_SCORE = :emt6_goal1_second_score, ' +
                        'ACT_EMT_6_GOAL2_SECOND_SCORE = :emt6_goal2_second_score, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':emt1_goal1_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL']),
        ':emt1_goal2_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL']),
        ':emt2_goal1_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL']),
        ':emt2_goal2_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL']),
        ':emt3_goal1_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL']),
        ':emt3_goal2_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL']),
        ':emt4_goal1_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL']),
        ':emt4_goal2_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL']),
        ':emt5_goal1_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL']),
        ':emt5_goal2_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL']),
        ':emt6_goal1_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL']),
        ':emt6_goal2_self_total' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL']),
        ':emt1_goal1_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL']),
        ':emt1_goal2_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL']),
        ':emt2_goal1_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL']),
        ':emt2_goal2_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL']),
        ':emt3_goal1_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL']),
        ':emt3_goal2_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL']),
        ':emt4_goal1_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL']),
        ':emt4_goal2_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL']),
        ':emt5_goal1_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL']),
        ':emt5_goal2_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL']),
        ':emt6_goal1_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL']),
        ':emt6_goal2_first_total' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL']),
        ':emt1_goal1_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL1_SECOND_SCORE']),
        ':emt1_goal2_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL2_SECOND_SCORE']),
        ':emt2_goal1_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL1_SECOND_SCORE']),
        ':emt2_goal2_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL2_SECOND_SCORE']),
        ':emt3_goal1_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL1_SECOND_SCORE']),
        ':emt3_goal2_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL2_SECOND_SCORE']),
        ':emt4_goal1_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL1_SECOND_SCORE']),
        ':emt4_goal2_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL2_SECOND_SCORE']),
        ':emt5_goal1_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL1_SECOND_SCORE']),
        ':emt5_goal2_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL2_SECOND_SCORE']),
        ':emt6_goal1_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL1_SECOND_SCORE']),
        ':emt6_goal2_second_score' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL2_SECOND_SCORE']),
        ':update_at' : evaluation_actemt_dto[0]['UPDATED_AT'],
    }
  )

#******************************************************************************
# * 関数名 | update_actemt_second_score(group_id, evaluation_actemt_dto) 
# * 概要   | 評価情報の行動要素の二次評価更新関数
# * 引数   | group_id：行動要素番号、evaluation_actemt_dto：行動要素評価情報
# * 戻り値 | なし
# * 詳細   | 行動要素番号に一致する評価情報の二次評価を更新 
# ******************************************************************************
def update_actemt_second_score(group_id, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  emt_second_val_1 = evaluation_actemt_dto[0]['ACT_EMT_GOAL1_SECOND_SCORE']
  emt_second_val_2 = evaluation_actemt_dto[0]['ACT_EMT_GOAL2_SECOND_SCORE']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  #行動要素1
  if group_id == 1 :
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set ACT_EMT_1_GOAL1_SECOND_SCORE = :emt_second_1, ' + 
                          'ACT_EMT_1_GOAL2_SECOND_SCORE = :emt_second_2, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emt_second_1' : str(emt_second_val_1),
          ':emt_second_2' : str(emt_second_val_2),
          ':update_at' : update_at,
      }
    )
  #行動要素2
  elif group_id == 2:
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set ACT_EMT_2_GOAL1_SECOND_SCORE = :emt_second_1, ' + 
                          'ACT_EMT_2_GOAL2_SECOND_SCORE = :emt_second_2, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emt_second_1' : str(emt_second_val_1),
          ':emt_second_2' : str(emt_second_val_2),
          ':update_at' : update_at,
      }
    )
  #行動要素3
  elif group_id == 3:
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set ACT_EMT_3_GOAL1_SECOND_SCORE = :emt_second_1, ' + 
                          'ACT_EMT_3_GOAL2_SECOND_SCORE = :emt_second_2, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emt_second_1' : str(emt_second_val_1),
          ':emt_second_2' : str(emt_second_val_2),
          ':update_at' : update_at,
      }
    )
  #行動要素4
  elif group_id == 4:
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set ACT_EMT_4_GOAL1_SECOND_SCORE = :emt_second_1, ' + 
                          'ACT_EMT_4_GOAL2_SECOND_SCORE = :emt_second_2, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emt_second_1' : str(emt_second_val_1),
          ':emt_second_2' : str(emt_second_val_2),
          ':update_at' : update_at,
      }
    )
  #行動要素5
  elif group_id == 5:
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set ACT_EMT_5_GOAL1_SECOND_SCORE = :emt_second_1, ' + 
                          'ACT_EMT_5_GOAL2_SECOND_SCORE = :emt_second_2, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emt_second_1' : str(emt_second_val_1),
          ':emt_second_2' : str(emt_second_val_2),
          ':update_at' : update_at,
      }
    )
  #行動要素6
  elif group_id == 6:
    table.update_item(
      Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
      UpdateExpression='set ACT_EMT_6_GOAL1_SECOND_SCORE = :emt_second_1, ' + 
                          'ACT_EMT_6_GOAL2_SECOND_SCORE = :emt_second_2, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emt_second_1' : str(emt_second_val_1),
          ':emt_second_2' : str(emt_second_val_2),
          ':update_at' : update_at,
      }
    )