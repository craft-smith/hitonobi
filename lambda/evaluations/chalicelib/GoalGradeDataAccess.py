import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'GoalGrade'

#******************************************************************************
# * 関数名 | get_goal_grade(goal_id, grade_id) 
# * 概要   | 目標等級情報取得関数
# * 引数   | goal_id：目標ID、grade_id：等級ID
# * 戻り値 | 主キーに紐づく目標等級情報
# * 詳細   | 主キーに一致する目標等級情報を取得して返却 
# ******************************************************************************
def get_goal_grade(goal_id, grade_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    KeyConditionExpression=Key("GOAL_ID").eq(goal_id) & Key('GRADE_ID').eq(grade_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | get_goal_grade_period_index(period_id) 
# * 概要   | 目標等級情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく評価情報
# * 詳細   | PERIOD_ID-indexに一致する目標等級情報を取得して返却 
# ******************************************************************************
def get_goal_grade_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | entry_goal_grade(goal_id, goal_dto, grade_dto)
# * 概要   | 目標等級情報登録関数
# * 引数   | goal_dto: 目標情報、grade_dto：等級情報
# * 戻り値 | なし
# * 詳細   | 目標情報を登録 
# ******************************************************************************
def entry_goal_grade(goal_id, goal_dto, grade_dto) :
  #目標等級情報が存在しない場合、新規登録
  item = {
    'GOAL_ID': goal_id,
    'GRADE_ID': grade_dto['GRADE_ID'],
    'GRADE_NAME': grade_dto['GRADE_NAME'],
    
    'ORGANIZATION_KEY': goal_dto['ORGANIZATION_KEY'],
    'PERIOD_ID': goal_dto['PERIOD_ID'],
    'PERIOD_NAME': goal_dto['PERIOD_NAME'],
    'DEPARTMENT_KEY': goal_dto['DEPARTMENT_KEY'],
    'DEPARTMENT_NAME': goal_dto['DEPARTMENT_NAME'],
    'USER_RANK': grade_dto['USER_RANK'],
    'GOAL_STATUS': goal_dto['GOAL_STATUS'],
    
    'TOTAL_GOAL_TITLE_1': goal_dto['TOTAL_GOAL_TITLE_1'],
    'TOTAL_GOAL_TITLE_2': goal_dto['TOTAL_GOAL_TITLE_2'],
    'TOTAL_GOAL_TITLE_3': goal_dto['TOTAL_GOAL_TITLE_3'],
    'HUMAN_POWER_TITLE': goal_dto['HUMAN_POWER_TITLE'],
    'CHALLENGE_GOAL_TITLE': goal_dto['CHALLENGE_GOAL_TITLE'],
    'TOTAL_TARGET_TITLE': goal_dto['TOTAL_TARGET_TITLE'],
    'COMMENT_TITLE': goal_dto['COMMENT_TITLE'],
    'LAST_CONFIRM_TITLE': goal_dto['LAST_CONFIRM_TITLE'],
    
    'CHALLENGE_GOAL_GUIDE': goal_dto['CHALLENGE_GOAL_GUIDE'],
    'TASK_SELF_TITLE_1': goal_dto['TASK_SELF_TITLE_1'],
    'TASK_SELF_TITLE_2': goal_dto['TASK_SELF_TITLE_2'],
    'TASK_SELF_TITLE_3': goal_dto['TASK_SELF_TITLE_3'],
    'TASK_MANAGE_TITLE_1': goal_dto['TASK_MANAGE_TITLE_1'],
    'TASK_MANAGE_TITLE_2': goal_dto['TASK_MANAGE_TITLE_2'],
    'TASK_MANAGE_TITLE_3': goal_dto['TASK_MANAGE_TITLE_3'],
            
    'HUMAN_POWER_RATE': goal_dto['HUMAN_POWER_RATE'],
    'CHALLENGE_GOAL_RATE': goal_dto['CHALLENGE_GOAL_RATE'],
    
    'ACT_EMT_1_ID': goal_dto['ACT_EMT_1_ID'],
    'ACT_EMT_1_NAME': goal_dto['ACT_EMT_1_NAME'],
    'ACT_EMT_1_CONTENT1': goal_dto['ACT_EMT_1_CONTENT1'],
    'ACT_EMT_1_CONTENT2': goal_dto['ACT_EMT_1_CONTENT2'],
    'ACT_EMT_1_WEIGHT1': str(goal_dto['ACT_EMT_1_WEIGHT1']),
    'ACT_EMT_1_WEIGHT2': str(goal_dto['ACT_EMT_1_WEIGHT2']),
    
    'ACT_EMT_2_ID': goal_dto['ACT_EMT_2_ID'],
    'ACT_EMT_2_NAME': goal_dto['ACT_EMT_2_NAME'],
    'ACT_EMT_2_CONTENT1': goal_dto['ACT_EMT_2_CONTENT1'],
    'ACT_EMT_2_CONTENT2': goal_dto['ACT_EMT_2_CONTENT2'],
    'ACT_EMT_2_WEIGHT1': str(goal_dto['ACT_EMT_2_WEIGHT1']),
    'ACT_EMT_2_WEIGHT2': str(goal_dto['ACT_EMT_2_WEIGHT2']),
    
    'ACT_EMT_3_ID': goal_dto['ACT_EMT_3_ID'],
    'ACT_EMT_3_NAME': goal_dto['ACT_EMT_3_NAME'],
    'ACT_EMT_3_CONTENT1': goal_dto['ACT_EMT_3_CONTENT1'],
    'ACT_EMT_3_CONTENT2': goal_dto['ACT_EMT_3_CONTENT2'],
    'ACT_EMT_3_WEIGHT1': str(goal_dto['ACT_EMT_3_WEIGHT1']),
    'ACT_EMT_3_WEIGHT2': str(goal_dto['ACT_EMT_3_WEIGHT2']),
    
    'ACT_EMT_4_ID': goal_dto['ACT_EMT_4_ID'],
    'ACT_EMT_4_NAME': goal_dto['ACT_EMT_4_NAME'],
    'ACT_EMT_4_CONTENT1': goal_dto['ACT_EMT_4_CONTENT1'],
    'ACT_EMT_4_CONTENT2': goal_dto['ACT_EMT_4_CONTENT2'],
    'ACT_EMT_4_WEIGHT1': str(goal_dto['ACT_EMT_4_WEIGHT1']),
    'ACT_EMT_4_WEIGHT2': str(goal_dto['ACT_EMT_4_WEIGHT2']),
    
    'ACT_EMT_5_ID': goal_dto['ACT_EMT_5_ID'],
    'ACT_EMT_5_NAME': goal_dto['ACT_EMT_5_NAME'],
    'ACT_EMT_5_CONTENT1': goal_dto['ACT_EMT_5_CONTENT1'],
    'ACT_EMT_5_CONTENT2': goal_dto['ACT_EMT_5_CONTENT2'],
    'ACT_EMT_5_WEIGHT1': str(goal_dto['ACT_EMT_5_WEIGHT1']),
    'ACT_EMT_5_WEIGHT2': str(goal_dto['ACT_EMT_5_WEIGHT2']),
    
    'ACT_EMT_6_ID': goal_dto['ACT_EMT_6_ID'],
    'ACT_EMT_6_NAME': goal_dto['ACT_EMT_6_NAME'],
    'ACT_EMT_6_CONTENT1': goal_dto['ACT_EMT_6_CONTENT1'],
    'ACT_EMT_6_CONTENT2': goal_dto['ACT_EMT_6_CONTENT2'],
    'ACT_EMT_6_WEIGHT1': str(goal_dto['ACT_EMT_6_WEIGHT1']),
    'ACT_EMT_6_WEIGHT2': str(goal_dto['ACT_EMT_6_WEIGHT2']),
    
    'ACT_EMT_GOAL_VAL': str(goal_dto['ACT_EMT_GOAL_VAL']),
    
    'CHG_GOAL_1_CONTENT': goal_dto['CHG_GOAL_1_CONTENT'],
    'CHG_GOAL_1_GOAL_VAL': str(goal_dto['CHG_GOAL_1_GOAL_VAL']),
    'CHG_GOAL_1_WEIGHT': str(goal_dto['CHG_GOAL_1_WEIGHT']),
    'CHG_GOAL_2_CONTENT': goal_dto['CHG_GOAL_2_CONTENT'],
    'CHG_GOAL_2_GOAL_VAL': str(goal_dto['CHG_GOAL_2_GOAL_VAL']),
    'CHG_GOAL_2_WEIGHT': str(goal_dto['CHG_GOAL_2_WEIGHT']),
    'CHG_GOAL_3_CONTENT': goal_dto['CHG_GOAL_3_CONTENT'],
    'CHG_GOAL_3_GOAL_VAL': str(goal_dto['CHG_GOAL_3_GOAL_VAL']),
    'CHG_GOAL_3_WEIGHT': str(goal_dto['CHG_GOAL_3_WEIGHT']),
    'CHG_GOAL_4_CONTENT': goal_dto['CHG_GOAL_4_CONTENT'],
    'CHG_GOAL_4_GOAL_VAL': str(goal_dto['CHG_GOAL_4_GOAL_VAL']),
    'CHG_GOAL_4_WEIGHT': str(goal_dto['CHG_GOAL_4_WEIGHT']),
    
    'CREATED_AT': goal_dto['CREATED_AT'],
    'UPDATED_AT': goal_dto['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return

#******************************************************************************
# * 関数名 | update_goal_grade_action(goal_id, goal_action_dto) 
# * 概要   | 目標等級情報の行動要素更新関数
# * 引数   | goal_id：目標ID、grade_id：等級ID、goal_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報の行動要素を更新 
# ******************************************************************************
def update_goal_grade_action(goal_id, grade_id, goal_action_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'GRADE_ID': grade_id},
    UpdateExpression='set HUMAN_POWER_TITLE = :powerTitle, ' + 
                        'ACT_EMT_1_ID = :a1emtid, ' + 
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
        ':powerTitle' : goal_action_dto[0]['HUMAN_POWER_TITLE'],
        ':a1emtid' : goal_action_dto[0]['ACT_EMT_1_ID'],
        ':a1name' : goal_action_dto[0]['ACT_EMT_1_NAME'],
        ':a1content1' : goal_action_dto[0]['ACT_EMT_1_CONTENT1'],
        ':a1content2' : goal_action_dto[0]['ACT_EMT_1_CONTENT2'],
        ':a1weight1' : str(goal_action_dto[0]['ACT_EMT_1_WEIGHT1']),
        ':a1weight2' : str(goal_action_dto[0]['ACT_EMT_1_WEIGHT2']),
        ':a2emtid' : goal_action_dto[0]['ACT_EMT_2_ID'],
        ':a2name' : goal_action_dto[0]['ACT_EMT_2_NAME'],
        ':a2content1' : goal_action_dto[0]['ACT_EMT_2_CONTENT1'],
        ':a2content2' : goal_action_dto[0]['ACT_EMT_2_CONTENT2'],
        ':a2weight1' : str(goal_action_dto[0]['ACT_EMT_2_WEIGHT1']),
        ':a2weight2' : str(goal_action_dto[0]['ACT_EMT_2_WEIGHT2']),
        ':a3emtid' : goal_action_dto[0]['ACT_EMT_3_ID'],
        ':a3name' : goal_action_dto[0]['ACT_EMT_3_NAME'],
        ':a3content1' : goal_action_dto[0]['ACT_EMT_3_CONTENT1'],
        ':a3content2' : goal_action_dto[0]['ACT_EMT_3_CONTENT2'],
        ':a3weight1' : str(goal_action_dto[0]['ACT_EMT_3_WEIGHT1']),
        ':a3weight2' : str(goal_action_dto[0]['ACT_EMT_3_WEIGHT2']),
        ':a4emtid' : goal_action_dto[0]['ACT_EMT_4_ID'],
        ':a4name' : goal_action_dto[0]['ACT_EMT_4_NAME'],
        ':a4content1' : goal_action_dto[0]['ACT_EMT_4_CONTENT1'],
        ':a4content2' : goal_action_dto[0]['ACT_EMT_4_CONTENT2'],
        ':a4weight1' : str(goal_action_dto[0]['ACT_EMT_4_WEIGHT1']),
        ':a4weight2' : str(goal_action_dto[0]['ACT_EMT_4_WEIGHT2']),
        ':a5emtid' : goal_action_dto[0]['ACT_EMT_5_ID'],
        ':a5name' : goal_action_dto[0]['ACT_EMT_5_NAME'],
        ':a5content1' : goal_action_dto[0]['ACT_EMT_5_CONTENT1'],
        ':a5content2' : goal_action_dto[0]['ACT_EMT_5_CONTENT2'],
        ':a5weight1' : str(goal_action_dto[0]['ACT_EMT_5_WEIGHT1']),
        ':a5weight2' : str(goal_action_dto[0]['ACT_EMT_5_WEIGHT2']),
        ':a6emtid' : goal_action_dto[0]['ACT_EMT_6_ID'],
        ':a6name' : goal_action_dto[0]['ACT_EMT_6_NAME'],
        ':a6content1' : goal_action_dto[0]['ACT_EMT_6_CONTENT1'],
        ':a6content2' : goal_action_dto[0]['ACT_EMT_6_CONTENT2'],
        ':a6weight1' : str(goal_action_dto[0]['ACT_EMT_6_WEIGHT1']),
        ':a6weight2' : str(goal_action_dto[0]['ACT_EMT_6_WEIGHT2']),
        ':update_at' : goal_action_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_goal_allchallenge(goal_challenge_dto) 
# * 概要   | 目標等級情報のチャレンジ情報更新関数
# * 引数   | goal_id：目標ID、grade_id：等級ID、goal_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報のチャレンジ情報を更新 
# ******************************************************************************
def update_goal_grade_challenge(goal_id, grade_id, goal_challenge_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': goal_id, 'GRADE_ID': grade_id},
    UpdateExpression='set CHALLENGE_GOAL_TITLE = :chgGoalTitle, ' + 
                        'CHALLENGE_GOAL_GUIDE = :chgGoalGuide, ' +
                        'CHG_GOAL_1_CONTENT = :chg1content, ' +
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
        ':chgGoalTitle' : goal_challenge_dto[0]['CHALLENGE_GOAL_TITLE'],
        ':chgGoalGuide' : goal_challenge_dto[0]['CHALLENGE_GOAL_GUIDE'],
        ':chg1content' : goal_challenge_dto[0]['CHG_GOAL_1_CONTENT'],
        ':chg1goalval' : str(goal_challenge_dto[0]['CHG_GOAL_1_GOAL_VAL']),
        ':chg1weight' : str(goal_challenge_dto[0]['CHG_GOAL_1_WEIGHT']),
        ':chg2content' : goal_challenge_dto[0]['CHG_GOAL_2_CONTENT'],
        ':chg2goalval' : str(goal_challenge_dto[0]['CHG_GOAL_2_GOAL_VAL']),
        ':chg2weight' : str(goal_challenge_dto[0]['CHG_GOAL_2_WEIGHT']),
        ':chg3content' : goal_challenge_dto[0]['CHG_GOAL_3_CONTENT'],
        ':chg3goalval' : str(goal_challenge_dto[0]['CHG_GOAL_3_GOAL_VAL']),
        ':chg3weight' : str(goal_challenge_dto[0]['CHG_GOAL_3_WEIGHT']),
        ':chg4content' : goal_challenge_dto[0]['CHG_GOAL_4_CONTENT'],
        ':chg4goalval' : str(goal_challenge_dto[0]['CHG_GOAL_4_GOAL_VAL']),
        ':chg4weight' : str(goal_challenge_dto[0]['CHG_GOAL_4_WEIGHT']),
        ':update_at' : goal_challenge_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_goal_grade_allaction(evaluation_action_dto) 
# * 概要   | 目標等級情報の全ての行動要素更新関数
# * 引数   | evaluation_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報の全ての行動要素を更新 
# ******************************************************************************
def update_goal_grade_allaction(evaluation_action_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'GRADE_ID': evaluation_action_dto[0]['GRADE_ID']},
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
# * 関数名 | update_goal_grade_allaction(evaluation_action_dto) 
# * 概要   | 目標等級情報の全ての行動要素更新関数
# * 引数   | evaluation_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報の全ての行動要素を更新 
# ******************************************************************************
def update_goal_grade_allaction(evaluation_action_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_action_dto[0]['GOAL_ID'], 'GRADE_ID': evaluation_action_dto[0]['GRADE_ID']},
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
# * 関数名 | update_goal_grade_action_other(evaluation_other_dto) 
# * 概要   | 目標等級情報の行動内容その他情報更新関数
# * 引数   | evaluation_other_dto：行動内容その他情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報の行動内容その他情報を更新 
# ******************************************************************************
def update_goal_grade_action_other(evaluation_other_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_other_dto[0]['GOAL_ID'], 'GRADE_ID': evaluation_other_dto[0]['GRADE_ID']},
    UpdateExpression='set HUMAN_POWER_TITLE = :human_title, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':human_title' : evaluation_other_dto[0]['HUMAN_POWER_TITLE'],
        ':update_at' : evaluation_other_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_goal_grade_challenge_title(evaluation_other_dto) 
# * 概要   | 目標等級情報のチャレンジ目標設定タイトル更新関数
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報のチャレンジ目標設定タイトルを更新 
# ******************************************************************************
def update_goal_grade_challenge_title(evaluation_other_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_other_dto[0]['GOAL_ID'], 'GRADE_ID': evaluation_other_dto[0]['GRADE_ID']},
    UpdateExpression='set CHALLENGE_GOAL_TITLE = :goal_title, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':goal_title' : evaluation_other_dto[0]['CHALLENGE_GOAL_TITLE'],
        ':update_at' : evaluation_other_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_goal_grade_challenge_guide(evaluation_other_dto) 
# * 概要   | 評価情報のチャレンジ目標設定凡例更新関数
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報のチャレンジ目標設定凡例を更新 
# ******************************************************************************
def update_goal_grade_challenge_guide(evaluation_other_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_other_dto[0]['GOAL_ID'], 'GRADE_ID': evaluation_other_dto[0]['GRADE_ID']},
    UpdateExpression='set CHALLENGE_GOAL_GUIDE = :goal_guide, ' + 
                        'UPDATED_AT = :update_at' ,
    ExpressionAttributeValues={
        ':goal_guide' : evaluation_other_dto[0]['CHALLENGE_GOAL_GUIDE'],
        ':update_at' : evaluation_other_dto[0]['UPDATED_AT'],
    }
  )
  return

#******************************************************************************
# * 関数名 | update_goal_grade_allchallenge(evaluation_challenge_dto) 
# * 概要   | 評価情報の全てのチャレンジ情報更新関数
# * 引数   | evaluation_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報の全てのチャレンジ情報を更新 
# ******************************************************************************
def update_goal_grade_allchallenge(evaluation_challenge_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_challenge_dto[0]['GOAL_ID'], 'GRADE_ID': evaluation_challenge_dto[0]['GRADE_ID']},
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
# * 関数名 | update_goal_grade_allchallenge(evaluation_challenge_dto) 
# * 概要   | 目標等級情報の全てのチャレンジ情報更新関数
# * 引数   | evaluation_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報の全てのチャレンジ情報を更新 
# ******************************************************************************
def update_goal_grade_allchallenge(evaluation_challenge_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_challenge_dto[0]['GOAL_ID'], 'GRADE_ID': evaluation_challenge_dto[0]['GRADE_ID']},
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
# * 関数名 | update_goal_grade_total_goal(evaluation_total_dto) 
# * 概要   | 目標等級情報の総合目標、他情報更新関数
# * 引数   | evaluation_total_dto：総合目標、他
# * 戻り値 | なし
# * 詳細   | 目標ID、等級IDに一致する目標等級情報の総合目標、他情報を更新 
# ******************************************************************************
def update_goal_grade_total_goal(evaluation_total_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': evaluation_total_dto[0]['GOAL_ID'], 'GRADE_ID': evaluation_total_dto[0]['GRADE_ID']},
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
# * 関数名 | update_goal_grade_rate(eval_rate_dto) 
# * 概要   | 目標等級情報の比率更新関数
# * 引数   | eval_rate_dto：比率情報
# * 戻り値 | なし
# * 詳細   | 目標IDと等級IDに一致する目標等級情報の比率情報を更新 
# ******************************************************************************
def update_goal_grade_rate(eval_rate_dto) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  table.update_item(
    Key= {'GOAL_ID': eval_rate_dto[0]['GOAL_ID'], 'GRADE_ID': eval_rate_dto[0]['GRADE_ID']},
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