import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'GoalUser'

#******************************************************************************
# * 関数名 | get_goal_user(goal_id, user_id) 
# * 概要   | 目標ユーザー情報取得関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーに一致する評価情報を取得して返却 
# ******************************************************************************
def get_goal_user(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('USER_ID').eq(user_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_goal_user_period_index(period_id) 
# * 概要   | 目標ユーザー情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する目標ユーザー情報を取得して返却 
# ******************************************************************************
def get_goal_user_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_goal_user_organization_index(organization_key, eval_status) 
# * 概要   | 目標ユーザー情報取得関数
# * 引数   | organization_key：組織キー、eval_status：状態
# * 戻り値 | ORGANIZATION_KEY-EVAL_STATUS-indexに紐づく評価情報
# * 詳細   | ORGANIZATION_KEY-EVAL_STATUS-indexに一致する目標ユーザー情報を取得して返却 
# ******************************************************************************
def get_goal_user_organization_status_index(organization_key, eval_status) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='ORGANIZATION_KEY-EVAL_STATUS-index',
    KeyConditionExpression=Key("ORGANIZATION_KEY").eq(organization_key) & Key('EVAL_STATUS').eq(eval_status),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_goal_user_period_userid_index(period_id, user_id) 
# * 概要   | 目標ユーザー情報取得関数
# * 引数   | period_id：年度ID, user_id：ユーザーID
# * 戻り値 | PERIOD_ID-USER_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-USER_ID-indexに一致する目標ユーザー情報を取得して返却 
# ******************************************************************************
def get_goal_user_period_userid_index(period_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='PERIOD_ID-USER_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id) & Key("USER_ID").eq(user_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_goal_user(goal_id, user_id) 
# * 概要   | 目標ユーザー情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 主キーに一致する目標ユーザー情報を削除 
# ******************************************************************************
def delete_goal_user(goal_id, user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "GOAL_ID": goal_id,
      "USER_ID": user_id
    },
  )

#******************************************************************************
# * 関数名 | update_evaluation_rate(eval_rate_dto) 
# * 概要   | 目標ユーザー情報の比率更新関数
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
# * 関数名 | update_eval_status(goal_id, user_id, eval_status, update_at) 
# * 概要   | 目標ユーザー情報の比率更新関数
# * 引数   | goal_id：目標ID、user_id：ユーザーID、eval_status：状態
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報の状態を更新 
# ******************************************************************************
def update_eval_status(goal_id, user_id, eval_status, update_at) :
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
        ':interview_date' : evaluation_actemt_dto[0]['LAST_INTERVIEW_DATE'],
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
# * 関数名 | update_goal_user_info(goal_id, user_id, department_key, department_name, user_rank, grade_id) 
# * 概要   | 目標ユーザー情報のユーザー情報更新関数
# * 引数   | department_key：部署キー、department_name：部署名、user_rank：ユーザーランク、grade_id：等級ID
# * 戻り値 | なし
# * 詳細   | 目標IDとユーザIDに一致する評価情報のユーザー情報を更新 
# ******************************************************************************
def update_goal_user_info(goal_id, user_id, department_key, department_name, user_rank, grade_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'USER_ID': user_id},
    UpdateExpression='set DEPARTMENT_KEY = :department_key, ' + 
                        'DEPARTMENT_NAME = :department_name, ' + 
                        'USER_RANK = :user_rank, ' + 
                        'GRADE_ID = :grade_id' ,
    ExpressionAttributeValues={
        ':department_key' : str(department_key),
        ':department_name' : str(department_name),
        ':user_rank' : str(user_rank),
        ':grade_id' : str(grade_id),
    }
  )
  return