import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'GoalContent'

#******************************************************************************
# * 関数名 | get_goal_content(goal_id, user_id) 
# * 概要   | 目標内容情報取得関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーに一致する評価情報を取得して返却 
# ******************************************************************************
def get_goal_content(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('USER_ID').eq(user_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_goal_content_period_index(period_id) 
# * 概要   | 目標内容情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する目標内容情報を取得して返却 
# ******************************************************************************
def get_goal_content_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_goal_content(goal_id, user_id) 
# * 概要   | 目標内容情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する評価情報を削除 
# ******************************************************************************
def delete_goal_content(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | update_self_evaluation_totalgoal(evaluation_total_dto) 
# * 概要   | 自己評価の総合目標更新関数
# * 引数   | evaluation_total_dto：総合目標
# * 戻り値 | なし
# * 詳細   | 目標ID、ユーザIDに一致する自己評価の総合目標を更新 
# ******************************************************************************
def update_self_evaluation_totalgoal(evaluation_total_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_total_dto[0]['GOAL_ID'], 'USER_ID': evaluation_total_dto[0]['USER_ID']},
    UpdateExpression='set TOTAL_GOAL_1_CONTENT = :total_content_1, ' + 
                        'TOTAL_GOAL_2_CONTENT = :total_content_2, ' + 
                        'TOTAL_GOAL_3_CONTENT = :total_content_3, ' + 
                        'EVAL_STATUS = :eval_status, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':total_content_1' : evaluation_total_dto[0]['TOTAL_GOAL_1_CONTENT'],
        ':total_content_2' : evaluation_total_dto[0]['TOTAL_GOAL_2_CONTENT'],
        ':total_content_3' : evaluation_total_dto[0]['TOTAL_GOAL_3_CONTENT'],
        ':eval_status' : evaluation_total_dto[0]['EVAL_STATUS'],
        ':update_at' : evaluation_total_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_task_content(eval_no, evaluation_actemt_dto) 
# * 概要   | 評価情報の課題内容の評価更新関数
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：課題内容評価情報
# * 戻り値 | なし
# * 詳細   | 課題内容の自己/一次評価を更新 
# ******************************************************************************
def update_task_content(eval_no, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  task_self_val_1 = evaluation_actemt_dto[0]['TASK_SELF_CONTENT_1']
  task_self_val_2 = evaluation_actemt_dto[0]['TASK_SELF_CONTENT_2']
  task_self_val_3 = evaluation_actemt_dto[0]['TASK_SELF_CONTENT_3']
  task_manage_val_1 = evaluation_actemt_dto[0]['TASK_MANAGE_CONTENT_1']
  task_manage_val_2 = evaluation_actemt_dto[0]['TASK_MANAGE_CONTENT_2']
  task_manage_val_3 = evaluation_actemt_dto[0]['TASK_MANAGE_CONTENT_3']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  if eval_no == 1:
    #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_1 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_1 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_1 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_1 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_1 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_1 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 2:
    #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_2 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_2 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_2 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_2 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_2 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_2 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 3:
    #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_3 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_3 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_3 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_3 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_3 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_3 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 4:
    #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_4 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_4 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_4 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_4 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_4 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_4 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 5:
    #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_5 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_5 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_5 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_5 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_5 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_5 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 6:
    #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_6 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_6 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_6 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_6 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_6 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_6 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 7:
    #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_7 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_7 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_7 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_7 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_7 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_7 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 8:
    #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_8 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_8 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_8 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_8 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_8 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_8 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 9:
    #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_9 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_9 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_9 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_9 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_9 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_9 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 10:
    #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_10 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_10 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_10 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_10 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_10 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_10 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 11:
    #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_11 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_11 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_11 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_11 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_11 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_11 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  elif eval_no == 12:
    #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set TASK_SELF_1_CONTENT_12 = :self_1, ' + 
                            'TASK_SELF_2_CONTENT_12 = :self_2, ' +
                            'TASK_SELF_3_CONTENT_12 = :self_3, ' +
                            'TASK_MANAGE_1_CONTENT_12 = :manage_1, ' +
                            'TASK_MANAGE_2_CONTENT_12 = :manage_2, ' +
                            'TASK_MANAGE_3_CONTENT_12 = :manage_3, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':update_at' : update_at,
        }
      )
  
  return