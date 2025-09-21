import boto3
import datetime
from boto3.dynamodb.conditions import Key, Attr
from datetime import datetime
from dateutil.relativedelta import relativedelta 

dynamo_resource = boto3.resource('dynamodb')
TABLE_NAME_TODO = 'Todo'

def error(lambdaName, errorMsg):
  loggingDateStr=(datetime.now()).strftime('%Y/%m/%d %H:%M:%S')
  print(loggingDateStr + " " + lambdaName + " [error] " + errorMsg)
  return

#******************************************************************************
# * 関数名 | bulk-delete-todo
# * 概要   | Todo情報一括削除
# * 引数   | 年度ID
# * 戻り値 | なし
# * 詳細   | 引数の値をもとに、Todoテーブルのデータを一括削除
# ******************************************************************************
def lambda_handler(event, context):
  try:    
    period_id = event['PERIOD_ID']

    #年度をキーとして、ToDo情報を取得
    todo_data = get_todo_period_index(period_id)
    for todo_row in todo_data:
      if todo_row['PERIOD_ID'] == period_id :
        #該当のTODOを削除
        delete_todo(todo_row['TODO_ID'], todo_row['TODO_EVAL_KBN'])
        
  except Exception as e:
    error("bulk-delete-todo", "e.args:" + str(e.args) + " e.with_traceback:" + str(e.with_traceback))
  
  return

#******************************************************************************
# * 関数名 | get_todo_period_index(period_id) 
# * 概要   | 目標情報取得関数
# * 引数   | period_id：年度ID
# * 戻り値 | PERIOD_ID-indexに紐づく、ToDo情報
# * 詳細   | PERIOD_ID-indexに一致するToDo情報を取得して返却 
# ******************************************************************************
def get_todo_period_index(period_id) :
  table = dynamo_resource.Table(TABLE_NAME_TODO)
  
  response = table.query(
    IndexName='PERIOD_ID-index',
    KeyConditionExpression=Key("PERIOD_ID").eq(period_id),
    ScanIndexForward = True
  )
  
  return response['Items']

#******************************************************************************
# * 関数名 | delete_todo(todo_id, todo_eval_kbn) 
# * 概要   | ToDo情報削除関数
# * 引数   | todo_id：TodoID、todo_eval_kbn：評価区分
# * 戻り値 | なし
# * 詳細   | 主キーに一致するTODO情報を削除 
# ******************************************************************************
def delete_todo(todo_id, todo_eval_kbn) :
  table = dynamo_resource.Table(TABLE_NAME_TODO)
  table.delete_item(
    Key={
      "TODO_ID": todo_id,
      "TODO_EVAL_KBN": todo_eval_kbn,
    },
  )


