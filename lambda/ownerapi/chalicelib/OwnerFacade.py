import urllib.parse
import ast
import json
from chalicelib import OrganizationDataAccess
from chalicelib import UserDataAccess
from chalicelib import CommonUtil
from chalicelib import PositionDataAccess
from chalicelib import S3DataAccess
from chalicelib import Logger

#******************************************************************************
# * 関数名 | get_organizations_facade(search_key) 
# * 概要   | 組織情報取得処理窓口
# * 引数   | search_key：検索キー、delete_organization_key：削除した組織キー
# * 戻り値 | 組織情報
# * 詳細   | 検索キーをもとに、組織情報を取得して返却
# ******************************************************************************
def get_organizations_facade(search_key, delete_organization_key):
  data = []
  new_data = []

  #ユーザ情報取得
  data = OrganizationDataAccess.get_organizations()
  search_key_decode = urllib.parse.unquote(search_key)

  # 組織名の「昇順」でソート  
  data.sort(key=lambda x: x['ORGANIZATION_NAME'])

  #検索条件によるデータ抽出
  suffix = 0
  for row in data:
    if search_key != CommonUtil.EMPTY_STRING:
      if row["ORGANIZATION_NAME"].find(search_key_decode) != -1:
        new_data.append(row)
        suffix+=1
    else:
      if delete_organization_key != CommonUtil.EMPTY_STRING:
        if row["ORGANIZATION_KEY"] != delete_organization_key:
          new_data.append(row)
      else:
        new_data.append(row)
      suffix+=1

  return new_data

#******************************************************************************
# * 関数名 | get_organization_facade(organization_key) 
# * 概要   | 組織情報取得(主キー)処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織情報
# * 詳細   | 主キーをもとに、組織情報を取得して返却
# ******************************************************************************
def get_organization_facade(organization_key):
  #組織情報取得
  data = OrganizationDataAccess.get_primary_organization(organization_key)

  return data

#******************************************************************************
# * 関数名 | check_exists_organizekey_facade(organization_key)
# * 概要   | 組織情報存在チェック処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | True:存在しない、False:存在する 
# * 詳細   | 引数に設定された組織キーが既に存在するかチェックする 
# ******************************************************************************
def check_exists_organizekey_facade(organization_key):
  result = True
  data = []
  #組織情報取得
  data = OrganizationDataAccess.get_primary_organization(organization_key)
  for row in data:
    if row["ORGANIZATION_KEY"] == organization_key :
      result = False
      break
  
  return result

#******************************************************************************
# * 関数名 | get_bulkentry_organizations_facade() 
# * 概要   | 一括登録用組織情報取得処理窓口
# * 引数   | なし
# * 戻り値 | 一括登録用組織情報
# * 詳細   | SYSOP以外の情報が登録されていない組織情報を取得して返却
# ******************************************************************************
def get_bulkentry_organizations_facade():
  data = []
  new_data = []

  #組織情報取得
  data = OrganizationDataAccess.get_organizations()
  # 組織名の「昇順」でソート  
  data.sort(key=lambda x: x['ORGANIZATION_NAME'])

  has_user_data = False
  for row in data:
    #組織のメンバー情報取得
    user_data = []
    user_data = UserDataAccess.get_member(row["ORGANIZATION_KEY"])
    has_user_data = False
    #SYSOP以外のユーザーが登録されているか判定
    for user_row in user_data:
      if user_row["USER_RANK"] != CommonUtil.USER_RANK_SYSOP:
        has_user_data = True
        break
    #SYSOP以外の情報が登録されていない組織情報をセット   
    if has_user_data == False:
      new_data.append(row)  

  return new_data

#******************************************************************************
# * 関数名 | entry_organization_facade(organization_dto, user_dto)
# * 概要   | 組織情報登録窓口
# * 引数   | organization_dto：組織情報、user_dto：スタッフ情報
# * 戻り値 | なし
# * 詳細   | 組織情報を登録する制御 
# ******************************************************************************
def entry_organization_facade(organization_dto, user_dto):
  #組織情報削除
  OrganizationDataAccess.delete_organization(organization_dto[0]['ORGANIZATION_KEY'])
  #組織情報登録
  OrganizationDataAccess.entry_organization(organization_dto)
  
  #スタッフ情報削除
  UserDataAccess.delete_user(user_dto[0]['USER_ID'])
  #スタッフ情報登録
  UserDataAccess.entry_user(user_dto)
  
  return

#******************************************************************************
# * 関数名 | check_exists_sysoplogininfo_facade(login_id)
# * 概要   | システムオペレーターのログインID存在チェック処理窓口
# * 引数   | login_id：ログインID
# * 戻り値 | True:存在しない、False:存在する 
# * 詳細   | 引数に設定されたシステムオペレーターのログインIDが既に存在するかチェックする 
# ******************************************************************************
def check_exists_sysoplogininfo_facade(login_id):
  result = True
  data = []
  #ユーザー情報取得
  data = UserDataAccess.get_member_loginid(login_id)
  for row in data:
    if row["LOGIN_ID"] == login_id :
      result = False
      break
  
  return result

#******************************************************************************
# * 関数名 | check_exists_ownerlogininfo_facade(login_id)
# * 概要   | システムオーナーのログインID存在チェック処理窓口
# * 引数   | login_id：ログインID
# * 戻り値 | True:存在しない、False:存在する 
# * 詳細   | 引数に設定されたシステムオーナーのログインIDが既に存在するかチェックする 
# ******************************************************************************
def check_exists_ownerlogininfo_facade(login_id):
  result = True
  data = []
  #ユーザー情報取得
  data = UserDataAccess.get_member_loginid(login_id)
  for row in data:
    if row["USER_RANK"] != CommonUtil.USER_RANK_OWNER :
      result = False
      break
  
  return result

#******************************************************************************
# * 関数名 | delete_organization_facade(organization_key)
# * 概要   | 組織情報削除窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | なし
# * 詳細   | 組織情報を削除する制御 
# ******************************************************************************
def delete_organization_facade(organization_key):
  #組織情報削除
  OrganizationDataAccess.delete_organization(organization_key)  
  
  data = UserDataAccess.get_member(organization_key)
  for row in data:
    #スタッフ情報削除
    UserDataAccess.delete_user(row["USER_ID"])
    #イメージ画像を削除 
    S3DataAccess.delete_thubnail(row["USER_ID"])
  
  #役職情報削除
  data = PositionDataAccess.get_position(organization_key)
  for row in data:
    PositionDataAccess.delete_position(row["POSITION_ID"])

  return

#******************************************************************************
# * 関数名 | get_sysop_facade(organization_key) 
# * 概要   | システムオペレーターユーザ情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | ユーザ情報情報
# * 詳細   | 組織キーをもとに、システムオペレータのユーザ情報を返却
# ******************************************************************************
def get_sysop_facade(organization_key):
  data = []
  new_data = []

  #ユーザ情報取得
  data = UserDataAccess.get_member(organization_key)

  #sysop以外のデータを削除
  for row in data:
    if row["USER_RANK"] == CommonUtil.USER_RANK_SYSOP :
      new_data.append(row)

  return new_data

#******************************************************************************
# * 関数名 | get_owner_facade(organization_key) 
# * 概要   | システムオーナーユーザ情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | ユーザ情報情報
# * 詳細   | 組織キーをもとに、システムオーナーのユーザ情報を返却
# ******************************************************************************
def get_owner_facade(organization_key):
  data = []
  new_data = []
  #ユーザ情報取得
  data = UserDataAccess.get_member(organization_key)

  #owner以外のデータを削除
  for row in data:
    if row["USER_RANK"] == CommonUtil.USER_RANK_OWNER :
      new_data.append(row)

  return new_data


#******************************************************************************
# * 関数名 | update_owner_facade(user_id, login_id, password) 
# * 概要   | システムオーナーユーザ情報取得処理窓口
# * 引数   | user_id：ユーザーID、login_id：ログインID、password: パスワード
# * 戻り値 | なし
# * 詳細   | ユーザIDをもとに、システムオペレータのユーザ情報を更新
# ******************************************************************************
def update_owner_facade(user_id, login_id, password):

  #ログイン情報更新
  UserDataAccess.login_info_change(user_id, login_id, password)
  
  return

#******************************************************************************
# * 関数名 | blukentry_position_facade(position_json)
# * 概要   | 役職情報一括登録窓口
# * 引数   | organization_key : 組織キー、position_json : 役職情報連想配列
# * 戻り値 | なし
# * 詳細   | 役職情報を一括登録する制御 
# ******************************************************************************
def blukentry_position_facade(organization_key, position_json):
  data = OrganizationDataAccess.get_primary_organization(organization_key)
  expiration = 0
  for row in data:
    if row["ORGANIZATION_KEY"] == organization_key :
      expiration = row["EXPIRATION"]
      break
   
  jsonData = json.loads(position_json)

  for jsonRow in jsonData:
    position_dto = [{
      'POSITION_ID': jsonRow['POSITION_ID'],
      'ORGANIZATION_KEY': jsonRow['ORGANIZATION_KEY'],
      'POSITION_NAME': jsonRow['POSITION_NAME'],
      'POSITION_NAME_FURIGANA': jsonRow['POSITION_NAME_FURIGANA'],
      'EXPIRATION': expiration,
      'SHOW_ORDER': jsonRow['SHOW_ORDER'],
      'CREATED_AT': jsonRow['CREATED_AT'],
      'UPDATED_AT': jsonRow['UPDATED_AT']
    }]

    #役職情報削除
    PositionDataAccess.delete_position(position_dto[0]['POSITION_ID'])
    #役職情報登録
    PositionDataAccess.entry_position(position_dto)
    
  return

#******************************************************************************
# * 関数名 | blukentry_user_facade(organization_key, user_json)
# * 概要   | ユーザ情報一括登録窓口
# * 引数   | organization_key : 組織キー、user_json : ユーザ情報連想配列
# * 戻り値 | なし
# * 詳細   | ユーザ情報を一括登録する制御 
# ******************************************************************************
def blukentry_user_facade(organization_key, user_json):
  data = OrganizationDataAccess.get_primary_organization(organization_key)
  initial_password = ''
  for row in data:
    if row["ORGANIZATION_KEY"] == organization_key :
      initial_password = row["INITIAL_PASSWORD"]
      break
  
  jsonData = json.loads(user_json)

  for jsonRow in jsonData:
    user_dto = [{
        'USER_ID': jsonRow['USER_ID'],
        'LOGIN_ID': jsonRow['LOGIN_ID'],
        'PASSWORD': initial_password,
        'ORGANIZATION_KEY': jsonRow['ORGANIZATION_KEY'],
        'DEPARTMENT_KEY': jsonRow['DEPARTMENT_KEY'],
        'DEPARTMENT_NAME': jsonRow['DEPARTMENT_NAME'],
        'USER_FAMILY_NAME': jsonRow['USER_FAMILY_NAME'],
        'USER_FAMILY_NAME_FURIGANA': jsonRow['USER_FAMILY_NAME_FURIGANA'],
        'USER_FIRST_NAME': jsonRow['USER_FIRST_NAME'],
        'USER_FIRST_NAME_FURIGANA': jsonRow['USER_FIRST_NAME_FURIGANA'],
        'USER_NAME': jsonRow['USER_NAME'],
        'USER_NAME_FURIGANA': jsonRow['USER_NAME_FURIGANA'],
        'USER_RANK': jsonRow['USER_RANK'],
        'POSITION_ID': jsonRow['POSITION_ID'],
        'POSITION_NAME': jsonRow['POSITION_NAME'],
        'SHOW_TITLE': jsonRow['SHOW_TITLE'],
        'USER_AVATER': jsonRow['USER_AVATER'],
        'START_WORKING_AT': jsonRow['START_WORKING_AT'],
        'END_WORKING_AT': jsonRow['END_WORKING_AT'],
        'EXPIRATION': jsonRow['EXPIRATION'],
        'CREATED_AT': jsonRow['CREATED_AT'],
        'UPDATED_AT': jsonRow['UPDATED_AT'],
        'USER_AVATER_IMAGE': jsonRow['USER_AVATER_IMAGE']
    }]

    #スタッフ情報削除
    UserDataAccess.delete_user(user_dto[0]['USER_ID'])
    #スタッフ情報登録
    UserDataAccess.entry_user(user_dto)
    #NO_IMAGE画像を登録
    S3DataAccess.copy_noimage_thubnail(user_dto[0]['USER_ID'])
    
  return