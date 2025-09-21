import boto3
from boto3.dynamodb.conditions import Key, Attr

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME = 'Todo'

#******************************************************************************
# * 関数名 | get_todo_list(user_id) 
# * 概要   | ToDoリスト取得関数
# * 引数   | user_id：ユーザID
# * 戻り値 | ユーザIDに紐づくToDoリスト
# * 詳細   | ユーザIDに紐づくToDoリストを取得して返却 
# ******************************************************************************
def get_todo_list(user_id) :
  table = dynamo_resource.Table(TABLE_NAME)
  
  response = table.query(
    IndexName='TODO_USER_ID-index',
    KeyConditionExpression=Key("TODO_USER_ID").eq(user_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_todo(goal_id, user_id) 
# * 概要   | ToDo情報削除関数
# * 引数   | goal_id：目標ID、user_id：ユーザID、todo_eval_kbn：評価区分(SELF/FIRST/SECOND)
# * 戻り値 | なし
# * 詳細   | 主キーに一致するTODO情報を削除 
# ******************************************************************************
def delete_todo(goal_id, user_id, todo_eval_kbn) :
  table = dynamo_resource.Table(TABLE_NAME)
  todo_id = goal_id + user_id
  table.delete_item(
    Key={
      "TODO_ID": todo_id,
      "TODO_EVAL_KBN": todo_eval_kbn,
    },
  )
  
#******************************************************************************
# * 関数名 | delete_todo_primary(todo_id, todo_eval_kbn) 
# * 概要   | ToDo情報削除関数(主キー)
# * 引数   | todo_id：ToDoID、todo_eval_kbn：評価区分(SELF/FIRST/SECOND)
# * 戻り値 | なし
# * 詳細   | 主キーに一致するTODO情報を削除 
# ******************************************************************************
def delete_todo_primary(todo_id, todo_eval_kbn) :
  table = dynamo_resource.Table(TABLE_NAME)
  table.delete_item(
    Key={
      "TODO_ID": todo_id,
      "TODO_EVAL_KBN": todo_eval_kbn,
    },
  )

#******************************************************************************
# * 関数名 | entry_todo(todo_dto)
# * 概要   | ToDo情報登録関数
# * 引数   | todo_dto：ToDo情報
# * 戻り値 | なし
# * 詳細   | ToDo情報を登録 
# ******************************************************************************
def entry_todo(todo_dto) :
  item = {
    'TODO_ID': todo_dto[0]['TODO_ID'],
        'TODO_EVAL_KBN': todo_dto[0]['TODO_EVAL_KBN'],
        'TODO_USER_ID': todo_dto[0]['TODO_USER_ID'],
        'TODO_SEND_DATE': todo_dto[0]['TODO_SEND_DATE'],
        'TODO_REQUEST_COMMENT': todo_dto[0]['TODO_REQUEST_COMMENT'],
        'GOAL_ID': todo_dto[0]['GOAL_ID'],
        'USER_ID': todo_dto[0]['USER_ID'],
        'PERIOD_ID': todo_dto[0]['TODO_PERIOD_ID'],
        'EVAL_NO_COMPLETE': todo_dto[0]['TODO_EVAL_NO_COMPLETE'],
        'CREATED_AT': todo_dto[0]['CREATED_AT'],
        'UPDATED_AT': todo_dto[0]['UPDATED_AT']
  }
  table = dynamo_resource.Table(TABLE_NAME)
  table.put_item(Item=item)
  return