import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'GoalActionPoint'

#******************************************************************************
# * 関数名 | get_goal_actionpoint(goal_id, user_id) 
# * 概要   | 目標行動点数情報取得関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーに一致する評価情報を取得して返却 
# ******************************************************************************
def get_goal_actionpoint(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('USER_ID').eq(user_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_goal_actionpoint_period_index(period_id) 
# * 概要   | 目標行動点数情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく目標行動点数情報
# * 詳細   | PERIOD_ID-indexに一致する目標行動点数情報を取得して返却 
# ******************************************************************************
def get_goal_actionpoint_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_get_goal_actionpoint(goal_id, user_id) 
# * 概要   | 目標行動点数情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標行動点数情報を削除 
# ******************************************************************************
def delete_goal_actionpoint(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | update_actemt_score(eval_no, evaluation_actemt_dto) 
# * 概要   | 評価情報の行動要素の自己評価更新関数
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：行動要素評価情報
# * 戻り値 | なし
# * 詳細   | 行動要素番号に一致する評価情報の自己評価を更新 
# ******************************************************************************
def update_actemt_score_self(eval_no, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_' + str(eval_no) + '= :emt_self_1_1, ' + 
                        'ACT_EMT_1_GOAL2_SELF_SCORE_' + str(eval_no) + '= :emt_self_1_2, ' + 
                        'ACT_EMT_2_GOAL1_SELF_SCORE_' + str(eval_no) + '= :emt_self_2_1, ' + 
                        'ACT_EMT_2_GOAL2_SELF_SCORE_' + str(eval_no) + '= :emt_self_2_2, ' + 
                        'ACT_EMT_3_GOAL1_SELF_SCORE_' + str(eval_no) + '= :emt_self_3_1, ' + 
                        'ACT_EMT_3_GOAL2_SELF_SCORE_' + str(eval_no) + '= :emt_self_3_2, ' + 
                        'ACT_EMT_4_GOAL1_SELF_SCORE_' + str(eval_no) + '= :emt_self_4_1, ' + 
                        'ACT_EMT_4_GOAL2_SELF_SCORE_' + str(eval_no) + '= :emt_self_4_2, ' + 
                        'ACT_EMT_5_GOAL1_SELF_SCORE_' + str(eval_no) + '= :emt_self_5_1, ' + 
                        'ACT_EMT_5_GOAL2_SELF_SCORE_' + str(eval_no) + '= :emt_self_5_2, ' + 
                        'ACT_EMT_6_GOAL1_SELF_SCORE_' + str(eval_no) + '= :emt_self_6_1, ' + 
                        'ACT_EMT_6_GOAL2_SELF_SCORE_' + str(eval_no) + '= :emt_self_6_2, ' + 
                        'ACT_EMT_1_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_1_1, ' + 
                        'ACT_EMT_1_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_1_2, ' + 
                        'ACT_EMT_2_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_2_1, ' + 
                        'ACT_EMT_2_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_2_2, ' + 
                        'ACT_EMT_3_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_3_1, ' + 
                        'ACT_EMT_3_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_3_2, ' + 
                        'ACT_EMT_4_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_4_1, ' + 
                        'ACT_EMT_4_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_4_2, ' + 
                        'ACT_EMT_5_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_5_1, ' + 
                        'ACT_EMT_5_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_5_2, ' + 
                        'ACT_EMT_6_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_6_1, ' + 
                        'ACT_EMT_6_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_6_2, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':emt_self_1_1' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL1_SELF_SCORE']),
        ':emt_self_1_2' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL2_SELF_SCORE']),
        ':emt_self_2_1' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL1_SELF_SCORE']),
        ':emt_self_2_2' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL2_SELF_SCORE']),
        ':emt_self_3_1' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL1_SELF_SCORE']),
        ':emt_self_3_2' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL2_SELF_SCORE']),
        ':emt_self_4_1' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL1_SELF_SCORE']),
        ':emt_self_4_2' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL2_SELF_SCORE']),
        ':emt_self_5_1' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL1_SELF_SCORE']),
        ':emt_self_5_2' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL2_SELF_SCORE']),
        ':emt_self_6_1' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL1_SELF_SCORE']),
        ':emt_self_6_2' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL2_SELF_SCORE']),
        ':emt_first_1_1' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL1_FIRST_SCORE']),
        ':emt_first_1_2' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL2_FIRST_SCORE']),
        ':emt_first_2_1' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL1_FIRST_SCORE']),
        ':emt_first_2_2' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL2_FIRST_SCORE']),
        ':emt_first_3_1' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL1_FIRST_SCORE']),
        ':emt_first_3_2' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL2_FIRST_SCORE']),
        ':emt_first_4_1' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL1_FIRST_SCORE']),
        ':emt_first_4_2' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL2_FIRST_SCORE']),
        ':emt_first_5_1' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL1_FIRST_SCORE']),
        ':emt_first_5_2' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL2_FIRST_SCORE']),
        ':emt_first_6_1' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL1_FIRST_SCORE']),
        ':emt_first_6_2' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL2_FIRST_SCORE']),
        ':update_at' : update_at,
    }
  )
  return

#******************************************************************************
# * 関数名 | update_actemt_score_first(eval_no, evaluation_actemt_dto) 
# * 概要   | 評価情報の行動要素の一次評価更新関数
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：行動要素評価情報
# * 戻り値 | なし
# * 詳細   | 行動要素番号に一致する評価情報の一次評価を更新 
# ******************************************************************************
def update_actemt_score_first(eval_no, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set ACT_EMT_1_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_1_1, ' + 
                        'ACT_EMT_1_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_1_2, ' + 
                        'ACT_EMT_2_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_2_1, ' + 
                        'ACT_EMT_2_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_2_2, ' + 
                        'ACT_EMT_3_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_3_1, ' + 
                        'ACT_EMT_3_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_3_2, ' + 
                        'ACT_EMT_4_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_4_1, ' + 
                        'ACT_EMT_4_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_4_2, ' + 
                        'ACT_EMT_5_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_5_1, ' + 
                        'ACT_EMT_5_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_5_2, ' + 
                        'ACT_EMT_6_GOAL1_FIRST_SCORE_' + str(eval_no) + '= :emt_first_6_1, ' + 
                        'ACT_EMT_6_GOAL2_FIRST_SCORE_' + str(eval_no) + '= :emt_first_6_2, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':emt_first_1_1' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL1_FIRST_SCORE']),
        ':emt_first_1_2' : str(evaluation_actemt_dto[0]['ACT_EMT_1_GOAL2_FIRST_SCORE']),
        ':emt_first_2_1' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL1_FIRST_SCORE']),
        ':emt_first_2_2' : str(evaluation_actemt_dto[0]['ACT_EMT_2_GOAL2_FIRST_SCORE']),
        ':emt_first_3_1' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL1_FIRST_SCORE']),
        ':emt_first_3_2' : str(evaluation_actemt_dto[0]['ACT_EMT_3_GOAL2_FIRST_SCORE']),
        ':emt_first_4_1' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL1_FIRST_SCORE']),
        ':emt_first_4_2' : str(evaluation_actemt_dto[0]['ACT_EMT_4_GOAL2_FIRST_SCORE']),
        ':emt_first_5_1' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL1_FIRST_SCORE']),
        ':emt_first_5_2' : str(evaluation_actemt_dto[0]['ACT_EMT_5_GOAL2_FIRST_SCORE']),
        ':emt_first_6_1' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL1_FIRST_SCORE']),
        ':emt_first_6_2' : str(evaluation_actemt_dto[0]['ACT_EMT_6_GOAL2_FIRST_SCORE']),
        ':update_at' : update_at,
    }
  )
  return