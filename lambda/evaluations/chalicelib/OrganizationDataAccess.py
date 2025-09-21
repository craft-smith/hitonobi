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
# * 関数名 | edit_symbol(organization_dto) 
# * 概要   | 評価記号更新関数
# * 引数   | organization_dto：組織情報
# * 戻り値 | なし
# * 詳細   | 組織キーに一致する評価記号情報を更新 
# ******************************************************************************
def edit_symbol(organization_dto) :
  table = dynamo_resource.Table(TABLE_NAME)

  organization_key = organization_dto[0]['ORGANIZATION_KEY']
  
  symbolMark1 = organization_dto[0]['SYMBOL_MARK_1']
  symbolMark2 = organization_dto[0]['SYMBOL_MARK_2']
  symbolMark3 = organization_dto[0]['SYMBOL_MARK_3']
  symbolMark4 = organization_dto[0]['SYMBOL_MARK_4']
  symbolMark5 = organization_dto[0]['SYMBOL_MARK_5']
  
  symbolPoint1 = organization_dto[0]['SYMBOL_POINT_1']
  symbolPoint2 = organization_dto[0]['SYMBOL_POINT_2']
  symbolPoint3 = organization_dto[0]['SYMBOL_POINT_3']
  symbolPoint4 = organization_dto[0]['SYMBOL_POINT_4']
  symbolPoint5 = organization_dto[0]['SYMBOL_POINT_5']
  
  symbolExample1 = organization_dto[0]['SYMBOL_EXAMPLE_1']
  symbolExample2 = organization_dto[0]['SYMBOL_EXAMPLE_2']
  symbolExample3 = organization_dto[0]['SYMBOL_EXAMPLE_3']
  symbolExample4 = organization_dto[0]['SYMBOL_EXAMPLE_4']
  symbolExample5 = organization_dto[0]['SYMBOL_EXAMPLE_5']
  
  symbolExpiration1 = organization_dto[0]['SYMBOL_EXPIRATION_1']
  symbolExpiration2 = organization_dto[0]['SYMBOL_EXPIRATION_2']
  symbolExpiration3 = organization_dto[0]['SYMBOL_EXPIRATION_3']
  symbolExpiration4 = organization_dto[0]['SYMBOL_EXPIRATION_4']
  symbolExpiration5 = organization_dto[0]['SYMBOL_EXPIRATION_5']
  update_at = organization_dto[0]['UPDATED_AT']
  
  table.update_item(
    Key= {'ORGANIZATION_KEY': organization_key},
    UpdateExpression='set SYMBOL_MARK_1 = :mark1, ' + 
                        'SYMBOL_MARK_2 = :mark2, ' + 
                        'SYMBOL_MARK_3 = :mark3, ' + 
                        'SYMBOL_MARK_4 = :mark4, ' + 
                        'SYMBOL_MARK_5 = :mark5, ' + 
                        'SYMBOL_POINT_1 = :point1, ' + 
                        'SYMBOL_POINT_2 = :point2, ' + 
                        'SYMBOL_POINT_3 = :point3, ' + 
                        'SYMBOL_POINT_4 = :point4, ' + 
                        'SYMBOL_POINT_5 = :point5, ' + 
                        'SYMBOL_EXAMPLE_1 = :example1, ' + 
                        'SYMBOL_EXAMPLE_2 = :example2, ' + 
                        'SYMBOL_EXAMPLE_3 = :example3, ' + 
                        'SYMBOL_EXAMPLE_4 = :example4, ' + 
                        'SYMBOL_EXAMPLE_5 = :example5, ' + 
                        'SYMBOL_EXPIRATION_1 = :exp1, ' + 
                        'SYMBOL_EXPIRATION_2 = :exp2, ' + 
                        'SYMBOL_EXPIRATION_3 = :exp3, ' + 
                        'SYMBOL_EXPIRATION_4 = :exp4, ' + 
                        'SYMBOL_EXPIRATION_5 = :exp5, ' +            
                        'UPDATED_AT = :uat',
    ExpressionAttributeValues={
        ':mark1' : symbolMark1,
        ':mark2' : symbolMark2,
        ':mark3' : symbolMark3,
        ':mark4' : symbolMark4,
        ':mark5' : symbolMark5,     
        ':point1' : symbolPoint1,
        ':point2' : symbolPoint2,
        ':point3' : symbolPoint3,
        ':point4' : symbolPoint4,
        ':point5' : symbolPoint5,
        ':example1' : symbolExample1,
        ':example2' : symbolExample2,
        ':example3' : symbolExample3,
        ':example4' : symbolExample4,
        ':example5' : symbolExample5,
        ':exp1' : symbolExpiration1,
        ':exp2' : symbolExpiration2,
        ':exp3' : symbolExpiration3,
        ':exp4' : symbolExpiration4,
        ':exp5' : symbolExpiration5,
        ':uat' : update_at,
    }
  )
  response = table.query(
    KeyConditionExpression=Key('ORGANIZATION_KEY').eq(organization_key)
  )
  
  return response['Items']


