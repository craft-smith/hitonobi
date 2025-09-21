import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Evaluation'

#******************************************************************************
# * 関数名 | get_evaluation(goal_id, user_id) 
# * 概要   | 評価情報取得関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーに一致する評価情報を取得して返却 
# ******************************************************************************
def get_evaluation(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('USER_ID').eq(user_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_evaluation_period_index(period_id) 
# * 概要   | 評価情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する評価情報を取得して返却 
# ******************************************************************************
def get_evaluation_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_evaluation(goal_id, user_id) 
# * 概要   | 評価情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する評価情報を削除 
# ******************************************************************************
def delete_evaluation(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )
  
#******************************************************************************
# * 関数名 | update_evaluation_action(group_id, evaluation_action_dto) 
# * 概要   | 評価情報の行動要素更新関数
# * 引数   | group_id：行動要素番号、evaluation_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 行動要素番号に一致する評価情報の行動要素を更新 
# ******************************************************************************
def update_evaluation_action(group_id, evaluation_action_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  #行動要素1
  if group_id == 1 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'USER_ID': evaluation_action_dto[0]['USER_ID']},
      UpdateExpression='set ACT_EMT_1_ID = :emtid, ' + 
                          'ACT_EMT_1_NAME = :name, ' + 
                          'ACT_EMT_1_CONTENT1 = :content1, ' +
                          'ACT_EMT_1_CONTENT2 = :content2, ' +
                          'ACT_EMT_1_WEIGHT1 = :weight1, ' +
                          'ACT_EMT_1_WEIGHT2 = :weight2, ' +
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emtid' : evaluation_action_dto[0]['ACT_EMT_ID'],
          ':name' : evaluation_action_dto[0]['ACT_EMT_NAME'],
          ':content1' : evaluation_action_dto[0]['ACT_EMT_CONTENT1'],
          ':content2' : evaluation_action_dto[0]['ACT_EMT_CONTENT2'],
          ':weight1' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT1']),
          ':weight2' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT2']),
          ':update_at' : evaluation_action_dto[0]['UPDATED_AT'],
      }
    )
  #行動要素2
  elif group_id == 2 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'USER_ID': evaluation_action_dto[0]['USER_ID']},
      UpdateExpression='set ACT_EMT_2_ID = :emtid, ' + 
                          'ACT_EMT_2_NAME = :name, ' + 
                          'ACT_EMT_2_CONTENT1 = :content1, ' +
                          'ACT_EMT_2_CONTENT2 = :content2, ' +
                          'ACT_EMT_2_WEIGHT1 = :weight1, ' +
                          'ACT_EMT_2_WEIGHT2 = :weight2, ' +
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emtid' : evaluation_action_dto[0]['ACT_EMT_ID'],
          ':name' : evaluation_action_dto[0]['ACT_EMT_NAME'],
          ':content1' : evaluation_action_dto[0]['ACT_EMT_CONTENT1'],
          ':content2' : evaluation_action_dto[0]['ACT_EMT_CONTENT2'],
          ':weight1' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT1']),
          ':weight2' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT2']),
          ':update_at' : evaluation_action_dto[0]['UPDATED_AT'],
      }
    )
  #行動要素3
  elif group_id == 3 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'USER_ID': evaluation_action_dto[0]['USER_ID']},
      UpdateExpression='set ACT_EMT_3_ID = :emtid, ' + 
                          'ACT_EMT_3_NAME = :name, ' + 
                          'ACT_EMT_3_CONTENT1 = :content1, ' +
                          'ACT_EMT_3_CONTENT2 = :content2, ' +
                          'ACT_EMT_3_WEIGHT1 = :weight1, ' +
                          'ACT_EMT_3_WEIGHT2 = :weight2, ' +
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emtid' : evaluation_action_dto[0]['ACT_EMT_ID'],
          ':name' : evaluation_action_dto[0]['ACT_EMT_NAME'],
          ':content1' : evaluation_action_dto[0]['ACT_EMT_CONTENT1'],
          ':content2' : evaluation_action_dto[0]['ACT_EMT_CONTENT2'],
          ':weight1' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT1']),
          ':weight2' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT2']),
          ':update_at' : evaluation_action_dto[0]['UPDATED_AT'],
      }
    )
  #行動要素4
  elif group_id == 4 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'USER_ID': evaluation_action_dto[0]['USER_ID']},
      UpdateExpression='set ACT_EMT_4_ID = :emtid, ' + 
                          'ACT_EMT_4_NAME = :name, ' + 
                          'ACT_EMT_4_CONTENT1 = :content1, ' +
                          'ACT_EMT_4_CONTENT2 = :content2, ' +
                          'ACT_EMT_4_WEIGHT1 = :weight1, ' +
                          'ACT_EMT_4_WEIGHT2 = :weight2, ' +
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emtid' : evaluation_action_dto[0]['ACT_EMT_ID'],
          ':name' : evaluation_action_dto[0]['ACT_EMT_NAME'],
          ':content1' : evaluation_action_dto[0]['ACT_EMT_CONTENT1'],
          ':content2' : evaluation_action_dto[0]['ACT_EMT_CONTENT2'],
          ':weight1' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT1']),
          ':weight2' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT2']),
          ':update_at' : evaluation_action_dto[0]['UPDATED_AT'],
      }
    )
  #行動要素5
  elif group_id == 5 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'USER_ID': evaluation_action_dto[0]['USER_ID']},
      UpdateExpression='set ACT_EMT_5_ID = :emtid, ' + 
                          'ACT_EMT_5_NAME = :name, ' + 
                          'ACT_EMT_5_CONTENT1 = :content1, ' +
                          'ACT_EMT_5_CONTENT2 = :content2, ' +
                          'ACT_EMT_5_WEIGHT1 = :weight1, ' +
                          'ACT_EMT_5_WEIGHT2 = :weight2, ' +
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emtid' : evaluation_action_dto[0]['ACT_EMT_ID'],
          ':name' : evaluation_action_dto[0]['ACT_EMT_NAME'],
          ':content1' : evaluation_action_dto[0]['ACT_EMT_CONTENT1'],
          ':content2' : evaluation_action_dto[0]['ACT_EMT_CONTENT2'],
          ':weight1' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT1']),
          ':weight2' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT2']),
          ':update_at' : evaluation_action_dto[0]['UPDATED_AT'],
      }
    )
  #行動要素6
  elif group_id == 6 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'USER_ID': evaluation_action_dto[0]['USER_ID']},
      UpdateExpression='set ACT_EMT_6_ID = :emtid, ' + 
                          'ACT_EMT_6_NAME = :name, ' + 
                          'ACT_EMT_6_CONTENT1 = :content1, ' +
                          'ACT_EMT_6_CONTENT2 = :content2, ' +
                          'ACT_EMT_6_WEIGHT1 = :weight1, ' +
                          'ACT_EMT_6_WEIGHT2 = :weight2, ' +
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':emtid' : evaluation_action_dto[0]['ACT_EMT_ID'],
          ':name' : evaluation_action_dto[0]['ACT_EMT_NAME'],
          ':content1' : evaluation_action_dto[0]['ACT_EMT_CONTENT1'],
          ':content2' : evaluation_action_dto[0]['ACT_EMT_CONTENT2'],
          ':weight1' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT1']),
          ':weight2' : str(evaluation_action_dto[0]['ACT_EMT_WEIGHT2']),
          ':update_at' : evaluation_action_dto[0]['UPDATED_AT'],
      }
    )
  
  return

#******************************************************************************
# * 関数名 | update_evaluation_allaction(evaluation_action_dto) 
# * 概要   | 評価情報の全ての行動要素更新関数
# * 引数   | evaluation_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報の全ての行動要素を更新 
# ******************************************************************************
def update_evaluation_allaction(evaluation_action_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'USER_ID': evaluation_action_dto[0]['USER_ID']},
    UpdateExpression='set ACT_EMT_1_ID = :a1emtid, ' + 
                        'ACT_EMT_1_NAME = :a1name, ' + 
                        'ACT_EMT_1_CONTENT1 = :a1content1, ' +
                        'ACT_EMT_1_CONTENT2 = :a1content2, ' +
                        'ACT_EMT_1_WEIGHT1 = :a1weight1, ' +
                        'ACT_EMT_1_WEIGHT2 = :a1weight2, ' +
                        'ACT_EMT_2_ID = :a2emtid, ' + 
                        'ACT_EMT_2_NAME = :a2name, ' + 
                        'ACT_EMT_2_CONTENT1 = :a2content1, ' +
                        'ACT_EMT_2_CONTENT2 = :a2content2, ' +
                        'ACT_EMT_2_WEIGHT1 = :a2weight1, ' +
                        'ACT_EMT_2_WEIGHT2 = :a2weight2, ' +
                        'ACT_EMT_3_ID = :a3emtid, ' + 
                        'ACT_EMT_3_NAME = :a3name, ' + 
                        'ACT_EMT_3_CONTENT1 = :a3content1, ' +
                        'ACT_EMT_3_CONTENT2 = :a3content2, ' +
                        'ACT_EMT_3_WEIGHT1 = :a3weight1, ' +
                        'ACT_EMT_3_WEIGHT2 = :a3weight2, ' +
                        'ACT_EMT_4_ID = :a4emtid, ' + 
                        'ACT_EMT_4_NAME = :a4name, ' + 
                        'ACT_EMT_4_CONTENT1 = :a4content1, ' +
                        'ACT_EMT_4_CONTENT2 = :a4content2, ' +
                        'ACT_EMT_4_WEIGHT1 = :a4weight1, ' +
                        'ACT_EMT_4_WEIGHT2 = :a4weight2, ' +
                        'ACT_EMT_5_ID = :a5emtid, ' + 
                        'ACT_EMT_5_NAME = :a5name, ' + 
                        'ACT_EMT_5_CONTENT1 = :a5content1, ' +
                        'ACT_EMT_5_CONTENT2 = :a5content2, ' +
                        'ACT_EMT_5_WEIGHT1 = :a5weight1, ' +
                        'ACT_EMT_5_WEIGHT2 = :a5weight2, ' +
                        'ACT_EMT_6_ID = :a6emtid, ' + 
                        'ACT_EMT_6_NAME = :a6name, ' + 
                        'ACT_EMT_6_CONTENT1 = :a6content1, ' +
                        'ACT_EMT_6_CONTENT2 = :a6content2, ' +
                        'ACT_EMT_6_WEIGHT1 = :a6weight1, ' +
                        'ACT_EMT_6_WEIGHT2 = :a6weight2, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':a1emtid' : evaluation_action_dto[0]['ACT_EMT_1_ID'],
        ':a1name' : evaluation_action_dto[0]['ACT_EMT_1_NAME'],
        ':a1content1' : evaluation_action_dto[0]['ACT_EMT_1_CONTENT1'],
        ':a1content2' : evaluation_action_dto[0]['ACT_EMT_1_CONTENT2'],
        ':a1weight1' : str(evaluation_action_dto[0]['ACT_EMT_1_WEIGHT1']),
        ':a1weight2' : str(evaluation_action_dto[0]['ACT_EMT_1_WEIGHT2']),
        ':a2emtid' : evaluation_action_dto[0]['ACT_EMT_2_ID'],
        ':a2name' : evaluation_action_dto[0]['ACT_EMT_2_NAME'],
        ':a2content1' : evaluation_action_dto[0]['ACT_EMT_2_CONTENT1'],
        ':a2content2' : evaluation_action_dto[0]['ACT_EMT_2_CONTENT2'],
        ':a2weight1' : str(evaluation_action_dto[0]['ACT_EMT_2_WEIGHT1']),
        ':a2weight2' : str(evaluation_action_dto[0]['ACT_EMT_2_WEIGHT2']),
        ':a3emtid' : evaluation_action_dto[0]['ACT_EMT_3_ID'],
        ':a3name' : evaluation_action_dto[0]['ACT_EMT_3_NAME'],
        ':a3content1' : evaluation_action_dto[0]['ACT_EMT_3_CONTENT1'],
        ':a3content2' : evaluation_action_dto[0]['ACT_EMT_3_CONTENT2'],
        ':a3weight1' : str(evaluation_action_dto[0]['ACT_EMT_3_WEIGHT1']),
        ':a3weight2' : str(evaluation_action_dto[0]['ACT_EMT_3_WEIGHT2']),
        ':a4emtid' : evaluation_action_dto[0]['ACT_EMT_4_ID'],
        ':a4name' : evaluation_action_dto[0]['ACT_EMT_4_NAME'],
        ':a4content1' : evaluation_action_dto[0]['ACT_EMT_4_CONTENT1'],
        ':a4content2' : evaluation_action_dto[0]['ACT_EMT_4_CONTENT2'],
        ':a4weight1' : str(evaluation_action_dto[0]['ACT_EMT_4_WEIGHT1']),
        ':a4weight2' : str(evaluation_action_dto[0]['ACT_EMT_4_WEIGHT2']),
        ':a5emtid' : evaluation_action_dto[0]['ACT_EMT_5_ID'],
        ':a5name' : evaluation_action_dto[0]['ACT_EMT_5_NAME'],
        ':a5content1' : evaluation_action_dto[0]['ACT_EMT_5_CONTENT1'],
        ':a5content2' : evaluation_action_dto[0]['ACT_EMT_5_CONTENT2'],
        ':a5weight1' : str(evaluation_action_dto[0]['ACT_EMT_5_WEIGHT1']),
        ':a5weight2' : str(evaluation_action_dto[0]['ACT_EMT_5_WEIGHT2']),
        ':a6emtid' : evaluation_action_dto[0]['ACT_EMT_6_ID'],
        ':a6name' : evaluation_action_dto[0]['ACT_EMT_6_NAME'],
        ':a6content1' : evaluation_action_dto[0]['ACT_EMT_6_CONTENT1'],
        ':a6content2' : evaluation_action_dto[0]['ACT_EMT_6_CONTENT2'],
        ':a6weight1' : str(evaluation_action_dto[0]['ACT_EMT_6_WEIGHT1']),
        ':a6weight2' : str(evaluation_action_dto[0]['ACT_EMT_6_WEIGHT2']),
        ':update_at' : evaluation_action_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_evaluation_action_other(evaluation_other_dto) 
# * 概要   | 評価情報の行動内容その他情報更新関数
# * 引数   | evaluation_other_dto：行動内容その他情報
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報の行動内容その他情報を更新 
# ******************************************************************************
def update_evaluation_action_other(evaluation_other_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_other_dto[0]['GOAL_ID'], 'USER_ID': evaluation_other_dto[0]['USER_ID']},
    UpdateExpression='set HUMAN_POWER_TITLE = :human_title, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':human_title' : evaluation_other_dto[0]['HUMAN_POWER_TITLE'],
        ':update_at' : evaluation_other_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_challenge_action(group_id, evaluation_challenge_dto) 
# * 概要   | 目標情報の行動要素更新関数
# * 引数   | group_id：チャレンジ番号、evaluation_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | チャレンジ番号に一致する評価情報のチャレンジ情報を更新 
# ******************************************************************************
def update_challenge_action(group_id, evaluation_challenge_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  #チャレンジ情報1
  if group_id == 1 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_challenge_dto[0]['GOAL_ID'], 'USER_ID': evaluation_challenge_dto[0]['USER_ID']},
      UpdateExpression='set CHG_GOAL_1_CONTENT = :content, ' + 
                          'CHG_GOAL_1_GOAL_VAL = :goalval, ' + 
                          'CHG_GOAL_1_WEIGHT = :weight, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':content' : evaluation_challenge_dto[0]['CHG_GOAL_CONTENT'],
          ':goalval' : evaluation_challenge_dto[0]['CHG_GOAL_GOAL_VAL'],
          ':weight' : evaluation_challenge_dto[0]['CHG_GOAL_WEIGHT'],
          ':update_at' : evaluation_challenge_dto[0]['UPDATED_AT'],
      }
    )
  
  #チャレンジ情報2
  if group_id == 2 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_challenge_dto[0]['GOAL_ID'], 'USER_ID': evaluation_challenge_dto[0]['USER_ID']},
      UpdateExpression='set CHG_GOAL_2_CONTENT = :content, ' + 
                          'CHG_GOAL_2_GOAL_VAL = :goalval, ' + 
                          'CHG_GOAL_2_WEIGHT = :weight, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':content' : evaluation_challenge_dto[0]['CHG_GOAL_CONTENT'],
          ':goalval' : evaluation_challenge_dto[0]['CHG_GOAL_GOAL_VAL'],
          ':weight' : evaluation_challenge_dto[0]['CHG_GOAL_WEIGHT'],
          ':update_at' : evaluation_challenge_dto[0]['UPDATED_AT'],
      }
    )
  
  #チャレンジ情報3
  if group_id == 3 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_challenge_dto[0]['GOAL_ID'], 'USER_ID': evaluation_challenge_dto[0]['USER_ID']},
      UpdateExpression='set CHG_GOAL_3_CONTENT = :content, ' + 
                          'CHG_GOAL_3_GOAL_VAL = :goalval, ' + 
                          'CHG_GOAL_3_WEIGHT = :weight, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':content' : evaluation_challenge_dto[0]['CHG_GOAL_CONTENT'],
          ':goalval' : evaluation_challenge_dto[0]['CHG_GOAL_GOAL_VAL'],
          ':weight' : evaluation_challenge_dto[0]['CHG_GOAL_WEIGHT'],
          ':update_at' : evaluation_challenge_dto[0]['UPDATED_AT'],
      }
    )
  
  #チャレンジ情報4
  if group_id == 4 :
    table.update_item(
      Key= {'GOAL_ID': evaluation_challenge_dto[0]['GOAL_ID'], 'USER_ID': evaluation_challenge_dto[0]['USER_ID']},
      UpdateExpression='set CHG_GOAL_4_CONTENT = :content, ' + 
                          'CHG_GOAL_4_GOAL_VAL = :goalval, ' + 
                          'CHG_GOAL_4_WEIGHT = :weight, ' + 
                          'UPDATED_AT = :update_at' ,
      ExpressionAttributeValues={
          ':content' : evaluation_challenge_dto[0]['CHG_GOAL_CONTENT'],
          ':goalval' : evaluation_challenge_dto[0]['CHG_GOAL_GOAL_VAL'],
          ':weight' : evaluation_challenge_dto[0]['CHG_GOAL_WEIGHT'],
          ':update_at' : evaluation_challenge_dto[0]['UPDATED_AT'],
      }
    )
  
  return

#******************************************************************************
# * 関数名 | update_evaluation_allchallenge(evaluation_challenge_dto) 
# * 概要   | 評価情報の全てのチャレンジ情報更新関数
# * 引数   | evaluation_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報の全てのチャレンジ情報を更新 
# ******************************************************************************
def update_evaluation_allchallenge(evaluation_challenge_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_challenge_dto[0]['GOAL_ID'], 'USER_ID': evaluation_challenge_dto[0]['USER_ID']},
    UpdateExpression='set CHG_GOAL_1_CONTENT = :chg1content, ' + 
                        'CHG_GOAL_1_GOAL_VAL = :chg1goalval, ' + 
                        'CHG_GOAL_1_WEIGHT = :chg1weight, ' + 
                        'CHG_GOAL_2_CONTENT = :chg2content, ' +
                        'CHG_GOAL_2_GOAL_VAL = :chg2goalval, ' + 
                        'CHG_GOAL_2_WEIGHT = :chg2weight, ' +
                        'CHG_GOAL_3_CONTENT = :chg3content, ' +
                        'CHG_GOAL_3_GOAL_VAL = :chg3goalval, ' + 
                        'CHG_GOAL_3_WEIGHT = :chg3weight, ' +
                        'CHG_GOAL_4_CONTENT = :chg4content, ' +
                        'CHG_GOAL_4_GOAL_VAL = :chg4goalval, ' + 
                        'CHG_GOAL_4_WEIGHT = :chg4weight, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':chg1content' : evaluation_challenge_dto[0]['CHG_GOAL_1_CONTENT'],
        ':chg1goalval' : str(evaluation_challenge_dto[0]['CHG_GOAL_1_GOAL_VAL']),
        ':chg1weight' : str(evaluation_challenge_dto[0]['CHG_GOAL_1_WEIGHT']),
        ':chg2content' : evaluation_challenge_dto[0]['CHG_GOAL_2_CONTENT'],
        ':chg2goalval' : str(evaluation_challenge_dto[0]['CHG_GOAL_2_GOAL_VAL']),
        ':chg2weight' : str(evaluation_challenge_dto[0]['CHG_GOAL_2_WEIGHT']),
        ':chg3content' : evaluation_challenge_dto[0]['CHG_GOAL_3_CONTENT'],
        ':chg3goalval' : str(evaluation_challenge_dto[0]['CHG_GOAL_3_GOAL_VAL']),
        ':chg3weight' : str(evaluation_challenge_dto[0]['CHG_GOAL_3_WEIGHT']),
        ':chg4content' : evaluation_challenge_dto[0]['CHG_GOAL_4_CONTENT'],
        ':chg4goalval' : str(evaluation_challenge_dto[0]['CHG_GOAL_4_GOAL_VAL']),
        ':chg4weight' : str(evaluation_challenge_dto[0]['CHG_GOAL_4_WEIGHT']),
        ':update_at' : evaluation_challenge_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_evaluation_rate(eval_rate_dto) 
# * 概要   | 評価情報の比率更新関数
# * 引数   | eval_rate_dto：比率情報
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報の比率情報を更新 
# ******************************************************************************
def update_evaluation_rate(eval_rate_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': eval_rate_dto[0]['GOAL_ID'], 'USER_ID': eval_rate_dto[0]['USER_ID']},
    UpdateExpression='set HUMAN_POWER_RATE = :human_rate, ' + 
                        'CHALLENGE_GOAL_RATE = :challenge_rate, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':human_rate' : str(eval_rate_dto[0]['HUMAN_POWER_RATE']),
        ':challenge_rate' : str(eval_rate_dto[0]['CHALLENGE_GOAL_RATE']),
        ':update_at' : eval_rate_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_evaluation_challenge_other(evaluation_other_dto) 
# * 概要   | 評価情報のチャレンジ目標設定その他情報更新関数
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報のチャレンジ目標設定その他情報を更新 
# ******************************************************************************
def update_evaluation_challenge_other(evaluation_other_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_other_dto[0]['GOAL_ID'], 'USER_ID': evaluation_other_dto[0]['USER_ID']},
    UpdateExpression='set CHALLENGE_GOAL_TITLE = :goal_title, ' + 
                        'CHALLENGE_GOAL_GUIDE = :goal_guide, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':goal_title' : evaluation_other_dto[0]['CHALLENGE_GOAL_TITLE'],
        ':goal_guide' : evaluation_other_dto[0]['CHALLENGE_GOAL_GUIDE'],
        ':update_at' : evaluation_other_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_evaluation_challenge_title(evaluation_other_dto) 
# * 概要   | 評価情報のチャレンジ目標設定タイトル更新関数
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報のチャレンジ目標設定タイトルを更新 
# ******************************************************************************
def update_evaluation_challenge_title(evaluation_other_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_other_dto[0]['GOAL_ID'], 'USER_ID': evaluation_other_dto[0]['USER_ID']},
    UpdateExpression='set CHALLENGE_GOAL_TITLE = :goal_title, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':goal_title' : evaluation_other_dto[0]['CHALLENGE_GOAL_TITLE'],
        ':update_at' : evaluation_other_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_evaluation_challenge_guide(evaluation_other_dto) 
# * 概要   | 評価情報のチャレンジ目標設定凡例更新関数
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報のチャレンジ目標設定凡例を更新 
# ******************************************************************************
def update_evaluation_challenge_guide(evaluation_other_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_other_dto[0]['GOAL_ID'], 'USER_ID': evaluation_other_dto[0]['USER_ID']},
    UpdateExpression='set CHALLENGE_GOAL_GUIDE = :goal_guide, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':goal_guide' : evaluation_other_dto[0]['CHALLENGE_GOAL_GUIDE'],
        ':update_at' : evaluation_other_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_evaluation_total_goal(evaluation_total_dto) 
# * 概要   | 評価情報の総合目標、他情報更新関数
# * 引数   | evaluation_total_dto：総合目標、他
# * 戻り値 | なし
# * 詳細   | 目標ID、ユーザIDに一致する評価情報の総合目標、他情報を更新 
# ******************************************************************************
def update_evaluation_total_goal(evaluation_total_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_total_dto[0]['GOAL_ID'], 'USER_ID': evaluation_total_dto[0]['USER_ID']},
    UpdateExpression='set TOTAL_GOAL_TITLE_1 = :total_title_1, ' + 
                        'TOTAL_GOAL_TITLE_2 = :total_title_2, ' + 
                        'TOTAL_GOAL_TITLE_3 = :total_title_3, ' + 
                        'TASK_SELF_TITLE_1 = :self_title_1, ' + 
                        'TASK_SELF_TITLE_2 = :self_title_2, ' + 
                        'TASK_SELF_TITLE_3 = :self_title_3, ' + 
                        'TASK_MANAGE_TITLE_1 = :manage_title_1, ' + 
                        'TASK_MANAGE_TITLE_2 = :manage_title_2, ' + 
                        'TASK_MANAGE_TITLE_3 = :manage_title_3, ' + 
                        'TOTAL_TARGET_TITLE = :total_target_tirle, ' + 
                        'COMMENT_TITLE = :comment_title, ' + 
                        'LAST_CONFIRM_TITLE = :last_confirm_title, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':total_title_1' : evaluation_total_dto[0]['TOTAL_GOAL_TITLE_1'],
        ':total_title_2' : evaluation_total_dto[0]['TOTAL_GOAL_TITLE_2'],
        ':total_title_3' : evaluation_total_dto[0]['TOTAL_GOAL_TITLE_3'],
        ':self_title_1' : evaluation_total_dto[0]['TASK_SELF_TITLE_1'],
        ':self_title_2' : evaluation_total_dto[0]['TASK_SELF_TITLE_2'],
        ':self_title_3' : evaluation_total_dto[0]['TASK_SELF_TITLE_3'],
        ':manage_title_1' : evaluation_total_dto[0]['TASK_MANAGE_TITLE_1'],
        ':manage_title_2' : evaluation_total_dto[0]['TASK_MANAGE_TITLE_2'],
        ':manage_title_3' : evaluation_total_dto[0]['TASK_MANAGE_TITLE_3'],
        ':total_target_tirle' : evaluation_total_dto[0]['TOTAL_TARGET_TITLE'],
        ':comment_title' : evaluation_total_dto[0]['COMMENT_TITLE'],
        ':last_confirm_title' : evaluation_total_dto[0]['LAST_CONFIRM_TITLE'],
        ':update_at' : evaluation_total_dto[0]['UPDATED_AT'],
    }
  )
  return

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
  
#******************************************************************************
# * 関数名 | update_actemt_score_old(group_id, eval_no, evaluation_actemt_dto) 
# * 概要   | 評価情報の行動要素の評価更新関数
# * 引数   | group_id：行動要素番号、eval_no：評価番号、evaluation_actemt_dto：行動要素評価情報
# * 戻り値 | なし
# * 詳細   | 行動要素番号に一致する評価情報の自己/一次評価を更新 
# ******************************************************************************
def update_actemt_score_old(group_id, eval_no, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  emt_self_val_1 = evaluation_actemt_dto[0]['ACT_EMT_GOAL1_SELF_SCORE']
  emt_self_val_2 = evaluation_actemt_dto[0]['ACT_EMT_GOAL2_SELF_SCORE']
  emt_first_val_1 = evaluation_actemt_dto[0]['ACT_EMT_GOAL1_FIRST_SCORE']
  emt_first_val_2 = evaluation_actemt_dto[0]['ACT_EMT_GOAL2_FIRST_SCORE']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  #行動要素1
  if group_id == 1 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_1 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_1 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_1 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_1 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_2 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_2 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_2 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_2 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_3 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_3 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_3 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_3 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_4 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_4 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_4 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_4 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_5 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_5 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_5 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_5 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_6 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_6 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_6 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_6 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_7 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_7 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_7 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_7 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_8 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_8 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_8 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_8 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_9 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_9 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_9 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_9 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_10 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_10 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_10 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_10 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_11 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_11 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_11 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_11 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_12 = :emt_self_1, ' + 
                            'ACT_EMT_1_GOAL2_SELF_SCORE_12 = :emt_self_2, ' + 
                            'ACT_EMT_1_GOAL1_FIRST_SCORE_12 = :emt_first_1, ' +
                            'ACT_EMT_1_GOAL2_FIRST_SCORE_12 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
  #行動要素2
  elif group_id == 2 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_1 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_1 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_1 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_1 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_2 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_2 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_2 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_2 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_3 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_3 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_3 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_3 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_4 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_4 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_4 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_4 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_5 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_5 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_5 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_5 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_6 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_6 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_6 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_6 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_7 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_7 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_7 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_7 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_8 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_8 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_8 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_8 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_9 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_9 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_9 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_9 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_10 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_10 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_10 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_10 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_11 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_11 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_11 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_11 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_2_GOAL1_SELF_SCORE_12 = :emt_self_1, ' + 
                            'ACT_EMT_2_GOAL2_SELF_SCORE_12 = :emt_self_2, ' + 
                            'ACT_EMT_2_GOAL1_FIRST_SCORE_12 = :emt_first_1, ' +
                            'ACT_EMT_2_GOAL2_FIRST_SCORE_12 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
  #行動要素3
  elif group_id == 3 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_1 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_1 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_1 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_1 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_2 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_2 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_2 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_2 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_3 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_3 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_3 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_3 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_4 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_4 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_4 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_4 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_5 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_5 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_5 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_5 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_6 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_6 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_6 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_6 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_7 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_7 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_7 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_7 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_8 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_8 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_8 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_8 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_9 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_9 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_9 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_9 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_10 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_10 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_10 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_10 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_11 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_11 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_11 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_11 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_3_GOAL1_SELF_SCORE_12 = :emt_self_1, ' + 
                            'ACT_EMT_3_GOAL2_SELF_SCORE_12 = :emt_self_2, ' + 
                            'ACT_EMT_3_GOAL1_FIRST_SCORE_12 = :emt_first_1, ' +
                            'ACT_EMT_3_GOAL2_FIRST_SCORE_12 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
  #行動要素4
  elif group_id == 4 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_1 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_1 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_1 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_1 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_2 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_2 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_2 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_2 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_3 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_3 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_3 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_3 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_4 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_4 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_4 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_4 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_5 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_5 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_5 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_5 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_6 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_6 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_6 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_6 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_7 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_7 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_7 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_7 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_8 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_8 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_8 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_8 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_9 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_9 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_9 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_9 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_10 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_10 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_10 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_10 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_11 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_11 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_11 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_11 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_4_GOAL1_SELF_SCORE_12 = :emt_self_1, ' + 
                            'ACT_EMT_4_GOAL2_SELF_SCORE_12 = :emt_self_2, ' + 
                            'ACT_EMT_4_GOAL1_FIRST_SCORE_12 = :emt_first_1, ' +
                            'ACT_EMT_4_GOAL2_FIRST_SCORE_12 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
  #行動要素5
  elif group_id == 5 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_1 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_1 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_1 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_1 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_2 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_2 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_2 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_2 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_3 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_3 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_3 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_3 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_4 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_4 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_4 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_4 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_5 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_5 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_5 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_5 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_6 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_6 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_6 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_6 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_7 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_7 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_7 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_7 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_8 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_8 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_8 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_8 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_9 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_9 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_9 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_9 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_10 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_10 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_10 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_10 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_11 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_11 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_11 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_11 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_5_GOAL1_SELF_SCORE_12 = :emt_self_1, ' + 
                            'ACT_EMT_5_GOAL2_SELF_SCORE_12 = :emt_self_2, ' + 
                            'ACT_EMT_5_GOAL1_FIRST_SCORE_12 = :emt_first_1, ' +
                            'ACT_EMT_5_GOAL2_FIRST_SCORE_12 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
  #行動要素6
  elif group_id == 6 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_1 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_1 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_1 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_1 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_2 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_2 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_2 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_2 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_3 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_3 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_3 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_3 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_4 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_4 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_4 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_4 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_5 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_5 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_5 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_5 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_6 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_6 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_6 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_6 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_7 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_7 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_7 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_7 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_8 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_8 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_8 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_8 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_9 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_9 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_9 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_9 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_10 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_10 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_10 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_10 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_11 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_11 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_11 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_11 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set ACT_EMT_6_GOAL1_SELF_SCORE_12 = :emt_self_1, ' + 
                            'ACT_EMT_6_GOAL2_SELF_SCORE_12 = :emt_self_2, ' + 
                            'ACT_EMT_6_GOAL1_FIRST_SCORE_12 = :emt_first_1, ' +
                            'ACT_EMT_6_GOAL2_FIRST_SCORE_12 = :emt_first_2, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':emt_self_1' : emt_self_val_1,
            ':emt_self_2' : emt_self_val_2,
            ':emt_first_1' : emt_first_val_1,
            ':emt_first_2' : emt_first_val_2,
            ':update_at' : update_at,
        }
      )
      return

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
# * 関数名 | update_chggoal_score_old(group_id, eval_no, evaluation_actemt_dto) 
# * 概要   | 評価情報のチャレンジ目標の評価更新関数
# * 引数   | group_id：グループ番号、eval_no：評価番号、evaluation_actemt_dto：チャレンジ目標評価情報
# * 戻り値 | なし
# * 詳細   | グループ番号に一致するチャレンジ目標の自己/一次評価を更新 
# ******************************************************************************
def update_chggoal_score_old(group_id, eval_no, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  goal_id = evaluation_actemt_dto[0]['GOAL_ID']
  user_id = evaluation_actemt_dto[0]['USER_ID']
  chg_self_val = evaluation_actemt_dto[0]['CHG_GOAL_SELF_SCORE']
  chg_first_val = evaluation_actemt_dto[0]['CHG_GOAL_FIRST_SCORE']
  update_at = evaluation_actemt_dto[0]['UPDATED_AT']
  
  #グループ番号1
  if group_id == 1 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_1 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_1 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_2 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_2 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_3 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_3 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_4 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_4 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_5 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_5 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_6 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_6 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_7 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_7 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_8 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_8 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_9 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_9 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_10 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_10 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_11 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_11 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_1_SELF_SCORE_12 = :chg_self, ' + 
                            'CHG_GOAL_1_FIRST_SCORE_12 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
  #グループ番号2
  elif group_id == 2 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_1 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_1 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_2 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_2 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_3 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_3 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_4 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_4 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_5 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_5 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_6 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_6 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_7 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_7 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_8 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_8 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_9 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_9 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_10 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_10 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_11 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_11 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_2_SELF_SCORE_12 = :chg_self, ' + 
                            'CHG_GOAL_2_FIRST_SCORE_12 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
  #グループ番号3
  elif group_id == 3 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_1 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_1 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_2 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_2 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_3 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_3 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_4 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_4 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_5 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_5 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_6 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_6 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_7 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_7 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_8 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_8 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_9 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_9 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_10 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_10 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_11 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_11 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_3_SELF_SCORE_12 = :chg_self, ' + 
                            'CHG_GOAL_3_FIRST_SCORE_12 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
  #グループ番号4
  elif group_id == 4 :
    if eval_no == 1:
      #評価番号1
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_1 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_1 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 2:
      #評価番号2
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_2 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_2 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 3:
      #評価番号3
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_3 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_3 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 4:
      #評価番号4
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_4 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_4 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 5:
      #評価番号5
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_5 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_5 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 6:
      #評価番号6
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_6 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_6 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 7:
      #評価番号7
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_7 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_7 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 8:
      #評価番号8
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_8 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_8 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 9:
      #評価番号9
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_9 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_9 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 10:
      #評価番号10
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_10 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_10 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 11:
      #評価番号11
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_11 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_11 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return
    elif eval_no == 12:
      #評価番号12
      table.update_item(
        Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
        UpdateExpression='set CHG_GOAL_4_SELF_SCORE_12 = :chg_self, ' + 
                            'CHG_GOAL_4_FIRST_SCORE_12 = :chg_first, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':chg_self' : chg_self_val,
            ':chg_first' : chg_first_val,
            ':update_at' : update_at,
        }
      )
      return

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
  eval_status = evaluation_actemt_dto[0]['EVAL_STATUS']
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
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
                            'EVAL_STATUS = :eval_status, ' +
                            'UPDATED_AT = :update_at' ,
        ExpressionAttributeValues={
            ':self_1' : task_self_val_1,
            ':self_2' : task_self_val_2,
            ':self_3' : task_self_val_3,
            ':manage_1' : task_manage_val_1,
            ':manage_2' : task_manage_val_2,
            ':manage_3' : task_manage_val_3,
            ':eval_status' : eval_status,
            ':update_at' : update_at,
        }
      )
  
  return

#******************************************************************************
# * 関数名 | update_self_total_score(goal_id, user_id, emt_1_goal1_self_total・・・) 
# * 概要   | 評価情報の行動要素の自己評価合計更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、emt_1_goal1_self_total・・・：行動要素の自己評価合計
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報の自己評価合計を更新 
# ******************************************************************************
def update_self_total_score(goal_id, user_id, emt_1_goal1_self_total, \
                                              emt_1_goal2_self_total, \
                                              emt_2_goal1_self_total, \
                                              emt_2_goal2_self_total, \
                                              emt_3_goal1_self_total, \
                                              emt_3_goal2_self_total, \
                                              emt_4_goal1_self_total, \
                                              emt_4_goal2_self_total, \
                                              emt_5_goal1_self_total, \
                                              emt_5_goal2_self_total, \
                                              emt_6_goal1_self_total, \
                                              emt_6_goal2_self_total, \
                                              update_at) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL = :emt_1_goal1_total, ' + 
                        'ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL = :emt_1_goal2_total, ' +
                        'ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL = :emt_2_goal1_total, ' +
                        'ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL = :emt_2_goal2_total, ' +
                        'ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL = :emt_3_goal1_total, ' +
                        'ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL = :emt_3_goal2_total, ' +
                        'ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL = :emt_4_goal1_total, ' +
                        'ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL = :emt_4_goal2_total, ' +
                        'ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL = :emt_5_goal1_total, ' +
                        'ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL = :emt_5_goal2_total, ' +
                        'ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL = :emt_6_goal1_total, ' +
                        'ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL = :emt_6_goal2_total, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':emt_1_goal1_total' : emt_1_goal1_self_total,
        ':emt_1_goal2_total' : emt_1_goal2_self_total,
        ':emt_2_goal1_total' : emt_2_goal1_self_total,
        ':emt_2_goal2_total' : emt_2_goal2_self_total,
        ':emt_3_goal1_total' : emt_3_goal1_self_total,
        ':emt_3_goal2_total' : emt_3_goal2_self_total,
        ':emt_4_goal1_total' : emt_4_goal1_self_total,
        ':emt_4_goal2_total' : emt_4_goal2_self_total,
        ':emt_5_goal1_total' : emt_5_goal1_self_total,
        ':emt_5_goal2_total' : emt_5_goal2_self_total,
        ':emt_6_goal1_total' : emt_6_goal1_self_total,
        ':emt_6_goal2_total' : emt_6_goal2_self_total,
        ':update_at' : update_at,
    }
  )

#******************************************************************************
# * 関数名 | update_first_total_score(goal_id, user_id, emt_1_goal1_self_total・・・) 
# * 概要   | 評価情報の行動要素の一次評価合計更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、emt_1_goal1_first_total・・・：行動要素の自己評価合計
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報の一次評価合計を更新 
# ******************************************************************************
def update_first_total_score(goal_id, user_id, emt_1_goal1_first_total, \
                                              emt_1_goal2_first_total, \
                                              emt_2_goal1_first_total, \
                                              emt_2_goal2_first_total, \
                                              emt_3_goal1_first_total, \
                                              emt_3_goal2_first_total, \
                                              emt_4_goal1_first_total, \
                                              emt_4_goal2_first_total, \
                                              emt_5_goal1_first_total, \
                                              emt_5_goal2_first_total, \
                                              emt_6_goal1_first_total, \
                                              emt_6_goal2_first_total, \
                                              update_at) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL = :emt_1_goal1_total, ' + 
                        'ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL = :emt_1_goal2_total, ' +
                        'ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL = :emt_2_goal1_total, ' +
                        'ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL = :emt_2_goal2_total, ' +
                        'ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL = :emt_3_goal1_total, ' +
                        'ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL = :emt_3_goal2_total, ' +
                        'ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL = :emt_4_goal1_total, ' +
                        'ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL = :emt_4_goal2_total, ' +
                        'ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL = :emt_5_goal1_total, ' +
                        'ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL = :emt_5_goal2_total, ' +
                        'ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL = :emt_6_goal1_total, ' +
                        'ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL = :emt_6_goal2_total, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':emt_1_goal1_total' : emt_1_goal1_first_total,
        ':emt_1_goal2_total' : emt_1_goal2_first_total,
        ':emt_2_goal1_total' : emt_2_goal1_first_total,
        ':emt_2_goal2_total' : emt_2_goal2_first_total,
        ':emt_3_goal1_total' : emt_3_goal1_first_total,
        ':emt_3_goal2_total' : emt_3_goal2_first_total,
        ':emt_4_goal1_total' : emt_4_goal1_first_total,
        ':emt_4_goal2_total' : emt_4_goal2_first_total,
        ':emt_5_goal1_total' : emt_5_goal1_first_total,
        ':emt_5_goal2_total' : emt_5_goal2_first_total,
        ':emt_6_goal1_total' : emt_6_goal1_first_total,
        ':emt_6_goal2_total' : emt_6_goal2_first_total,
        ':update_at' : update_at,
    }
  )

#******************************************************************************
# * 関数名 | update_chg_self_total_score(goal_id, user_id, chg_1_self_total・・・) 
# * 概要   | 評価情報のチャレンジ目標の自己評価合計更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、chg_1_self_total・・・：チャレンジ目標の自己評価合計
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報のチャレンジ目標 自己評価合計を更新 
# ******************************************************************************
def update_chg_self_total_score(goal_id, user_id, chg_1_self_total, \
                                              chg_2_self_total, \
                                              chg_3_self_total, \
                                              chg_4_self_total, \
                                              update_at) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set CHG_GOAL_1_SELF_SCORE_TOTAL = :chg_goal1_total, ' + 
                        'CHG_GOAL_2_SELF_SCORE_TOTAL = :chg_goal2_total, ' +
                        'CHG_GOAL_3_SELF_SCORE_TOTAL = :chg_goal3_total, ' +
                        'CHG_GOAL_4_SELF_SCORE_TOTAL = :chg_goal4_total, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':chg_goal1_total' : chg_1_self_total,
        ':chg_goal2_total' : chg_2_self_total,
        ':chg_goal3_total' : chg_3_self_total,
        ':chg_goal4_total' : chg_4_self_total,
        ':update_at' : update_at,
    }
  )

#******************************************************************************
# * 関数名 | update_chg_first_total_score(goal_id, user_id, chg_1_first_total・・・) 
# * 概要   | 評価情報のチャレンジ目標の一次評価合計更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、chg_1_first_total・・・：チャレンジ目標の一次評価合計
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報のチャレンジ目標 一次評価合計を更新 
# ******************************************************************************
def update_chg_first_total_score(goal_id, user_id, chg_1_first_total, \
                                              chg_2_first_total, \
                                              chg_3_first_total, \
                                              chg_4_first_total, \
                                              update_at) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set CHG_GOAL_1_FIRST_SCORE_TOTAL = :chg_goal1_total, ' + 
                        'CHG_GOAL_2_FIRST_SCORE_TOTAL = :chg_goal2_total, ' +
                        'CHG_GOAL_3_FIRST_SCORE_TOTAL = :chg_goal3_total, ' +
                        'CHG_GOAL_4_FIRST_SCORE_TOTAL = :chg_goal4_total, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':chg_goal1_total' : chg_1_first_total,
        ':chg_goal2_total' : chg_2_first_total,
        ':chg_goal3_total' : chg_3_first_total,
        ':chg_goal4_total' : chg_4_first_total,
        ':update_at' : update_at,
    }
  )

#******************************************************************************
# * 関数名 | update_status_content(goal_id, user_id, evaluation_actemt_dto) 
# * 概要   | 評価情報の状態更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、evaluation_actemt_dto：状態評価情報
# * 戻り値 | なし
# * 詳細   | 自己/一次評価の状態を更新 
# ******************************************************************************
def update_status_content(goal_id, user_id, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set EVAL_STATUS = :eval_status, ' + 
                        'EVAL_NO_COMPLETE_SELF = :complete_self_no, ' +
                        'EVAL_NO_COMPLETE_FIRST = :complete_first_no, ' +
                        'GOAL_EDIT_FLG = :goal_edit_flg, ' +
                        'FIRST_USER_ID = :first_user_id, ' +
                        'FIRST_USER_NAME = :first_user_name, ' +
                        'SECOND_USER_ID = :second_user_id, ' +
                        'SECOND_USER_NAME = :second_user_name, ' +
                        'ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL = :emt1_goal1_self_total, ' +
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
                        'CHG_GOAL_1_SELF_SCORE_TOTAL = :chg_goal1_self_total, ' +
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
                        'LAST_INTERVIEW_DATE = :interview_date, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':eval_status' : evaluation_actemt_dto[0]['EVAL_STATUS'],
        ':complete_self_no' : evaluation_actemt_dto[0]['EVAL_NO_COMPLETE_SELF'],
        ':complete_first_no' : evaluation_actemt_dto[0]['EVAL_NO_COMPLETE_FIRST'],
        ':goal_edit_flg' : evaluation_actemt_dto[0]['GOAL_EDIT_FLG'],
        ':first_user_id' : evaluation_actemt_dto[0]['FIRST_USER_ID'],
        ':first_user_name' : evaluation_actemt_dto[0]['FIRST_USER_NAME'],
        ':second_user_id' : evaluation_actemt_dto[0]['SECOND_USER_ID'],
        ':second_user_name' : evaluation_actemt_dto[0]['SECOND_USER_NAME'],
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
        ':interview_date' : evaluation_actemt_dto[0]['LAST_INTERVIEW_DATE'],
        ':update_at' : evaluation_actemt_dto[0]['UPDATED_AT'],
    }
  )

#******************************************************************************
# * 関数名 | update_status_content_second(goal_id, user_id, evaluation_actemt_dto) 
# * 概要   | 評価情報の二次状態更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、evaluation_actemt_dto：状態評価情報
# * 戻り値 | なし
# * 詳細   | 二次評価の状態を更新 
# ******************************************************************************
def update_status_content_second(goal_id, user_id, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set EVAL_STATUS = :eval_status, ' + 
                        'LAST_INTERVIEW_DATE = :interview_date, ' +
                        'EVAL_COMMENT = :eval_comment, ' +
                        'HUMAN_POWER_SCORE = :human_score, ' +
                        'CHALLENGE_GOAL_SCORE = :challenge_score, ' +
                        'EVALUATION_SCORE = :eval_score, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':eval_status' : evaluation_actemt_dto[0]['EVAL_STATUS'],
        ':interview_date' : evaluation_actemt_dto[0]['LAST_INTERVIEW_DATE'],
        ':eval_comment' : evaluation_actemt_dto[0]['EVAL_COMMENT'],
        ':human_score' : str(evaluation_actemt_dto[0]['HUMAN_POWER_SCORE']),
        ':challenge_score' : str(evaluation_actemt_dto[0]['CHALLENGE_GOAL_SCORE']),
        ':eval_score' : str(evaluation_actemt_dto[0]['EVALUATION_SCORE']),
        ':update_at' : evaluation_actemt_dto[0]['UPDATED_AT'],
    }
  )

#******************************************************************************
# * 関数名 | update_sendback_content(goal_id, user_id, evaluation_actemt_dto) 
# * 概要   | 評価情報の差戻状態更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、evaluation_actemt_dto：状態評価情報
# * 戻り値 | なし
# * 詳細   | 自己/一次評価の差戻状態を更新 
# ******************************************************************************
def update_sendback_content(goal_id, user_id, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set EVAL_STATUS = :eval_status, ' + 
                        'EVAL_NO_COMPLETE_SELF = :complete_self_no, ' +
                        'EVAL_NO_COMPLETE_FIRST = :complete_first_no, ' +
                        'GOAL_EDIT_FLG = :goal_edit_flg, ' +
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':eval_status' : evaluation_actemt_dto[0]['EVAL_STATUS'],
        ':complete_self_no' : evaluation_actemt_dto[0]['EVAL_NO_COMPLETE_SELF'],
        ':complete_first_no' : evaluation_actemt_dto[0]['EVAL_NO_COMPLETE_FIRST'],
        ':goal_edit_flg' : evaluation_actemt_dto[0]['GOAL_EDIT_FLG'],
        ':update_at' : evaluation_actemt_dto[0]['UPDATED_AT'],
    }
  )

#******************************************************************************
# * 関数名 | update_fix_content(goal_id, user_id, evaluation_actemt_dto) 
# * 概要   | 評価情報の修正状態更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、evaluation_actemt_dto：状態評価情報
# * 戻り値 | なし
# * 詳細   | 二次評価の修正状態を更新 
# ******************************************************************************
def update_fix_content(goal_id, user_id, evaluation_actemt_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set EVAL_STATUS = :eval_status, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':eval_status' : evaluation_actemt_dto[0]['EVAL_STATUS'],
        ':update_at' : evaluation_actemt_dto[0]['UPDATED_AT'],
    }
  )

#******************************************************************************
# * 関数名 | update_evaluation_status(evaluation_total_dto) 
# * 概要   | 評価情報の状態更新
# * 引数   | evaluation_total_dto：総合目標
# * 戻り値 | なし
# * 詳細   | 目標ID、ユーザIDに一致する自己評価の総合目標を更新 
# ******************************************************************************
def update_evaluation_status(goal_id, user_id, eval_status, update_at) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set EVAL_STATUS = :eval_status, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':eval_status' : eval_status,
        ':update_at' : update_at,
    }
  )
  return
