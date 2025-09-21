import hashlib
import urllib.parse
from decimal import Decimal
from chalicelib import OrganizationDataAccess
from chalicelib import GradeDataAccess
from chalicelib import ActionElementDataAccess
from chalicelib import UserGradeDataAccess
from chalicelib import UserDataAccess
from chalicelib import PeriodDataAccess
from chalicelib import GoalDataAccess
from chalicelib import EvaluationDataAccess
from chalicelib import TodoDataAccess
from chalicelib import DepartmentDataAccess
from chalicelib import PositionDataAccess
from chalicelib import GoalUserDataAccess
from chalicelib import GoalContentDataAccess
from chalicelib import GoalChallengeDataAccess
from chalicelib import GoalActionPointDataAccess
from chalicelib import GoalActionTotalDataAccess
from chalicelib import CommonUtil
from chalicelib import GoalGradeDataAccess
from chalicelib import RankSettingDataAccess
from chalicelib import Logger
import datetime
import time

#******************************************************************************
# * 関数名 | get_manage_grade_facade(organization_key) 
# * 概要   | 基本設定 等級情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく等級情報
# * 詳細   | 組織キーをもとに、等級情報を取得して返却
# ******************************************************************************
def get_manage_grade_facade(organization_key):
  data = []
  #等級情報取得
  data = GradeDataAccess.get_grade(organization_key)
  
  #表示順序を数値に変更
  for row in data:
    row["SHOW_ORDER"] = int(row["SHOW_ORDER"])
    
  # 等級名の「昇順」でソート
  data.sort(key=lambda x: x['GRADE_NAME'])
  
   # 表示順序の「昇順」でソート
  data.sort(key=lambda x: x['SHOW_ORDER'])
  
  return data

#******************************************************************************
# * 関数名 | entry_manage_grade_facade(grade_dto)
# * 概要   | 基本設定 等級情報登録窓口
# * 引数   | grade_dto：等級情報
# * 戻り値 | なし
# * 詳細   | 等級情報を登録する制御 
# ******************************************************************************
def entry_manage_grade_facade(grade_dto):
  #等級情報削除
  GradeDataAccess.delete_grade(grade_dto[0]['GRADE_ID'])
  #等級情報登録
  GradeDataAccess.entry_grade(grade_dto)
  
  return

#******************************************************************************
# * 関数名 | delete_manage_grade_facade(grade_id)
# * 概要   | 基本設定 等級情報削除窓口
# * 引数   | grade_id：等級ID
# * 戻り値 | なし
# * 詳細   | 等級情報を削除する制御 
# ******************************************************************************
def delete_manage_grade_facade(grade_id):
  #等級情報削除
  GradeDataAccess.delete_grade(grade_id)  

  return


#******************************************************************************
# * 関数名 | get_manages_symbol_facade(organization_key) 
# * 概要   | 基本設定 評価記号取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく組織情報
# * 詳細   | 組織キーをもとに、組織情報を取得して返却
# ******************************************************************************
def get_manages_symbol_facade(organization_key):
  data = []
  #組織情報取得
  data = OrganizationDataAccess.get_organization(organization_key)
  
  return data

#******************************************************************************
# * 関数名 | edit_manages_symbol_facade(organization_dto)
# * 概要   | 基本設定 評価記号更新窓口
# * 引数   | organization_dto：組織情報
# * 戻り値 | なし
# * 詳細   | 評価記号を更新する制御 
# ******************************************************************************
def edit_manages_symbol_facade(organization_dto):
  #評価記号更新
  OrganizationDataAccess.edit_symbol(organization_dto)
  
  return

#******************************************************************************
# * 関数名 | get_manage_action_facade(organization_key) 
# * 概要   | 基本設定 行動要素情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく行動要素情報
# * 詳細   | 組織キーをもとに、行動要素情報を取得して返却
# ******************************************************************************
def get_manage_action_facade(organization_key):
  data = []
  #行動要素情報取得
  data = ActionElementDataAccess.get_action_element(organization_key)
  
  #表示順序を数値に変更
  for row in data:
    row["SHOW_ORDER"] = int(row["SHOW_ORDER"])
    
  # 行動要素名の「昇順」でソート
  data.sort(key=lambda x: x['ACT_EMT_NAME'])
  
   # 表示順序の「昇順」でソート
  data.sort(key=lambda x: x['SHOW_ORDER'])
  
  return data

#******************************************************************************
# * 関数名 | entry_manage_action_facade(action_dto)
# * 概要   | 基本設定 行動要素情報登録窓口
# * 引数   | action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 行動要素情報を登録する制御 
# ******************************************************************************
def entry_manage_action_facade(action_dto):
  #行動要素情報削除
  ActionElementDataAccess.delete_action_element(action_dto[0]['ACT_EMT_ID'])
  #行動要素情報登録
  ActionElementDataAccess.entry_action_element(action_dto)
  
  return

#******************************************************************************
# * 関数名 | delete_manage_action_facade(act_emt_id)
# * 概要   | 基本設定 行動要素情報削除窓口
# * 引数   | act_emt_id：行動要素ID
# * 戻り値 | なし
# * 詳細   | 行動要素情報を削除する制御 
# ******************************************************************************
def delete_manage_action_facade(act_emt_id):
  #行動要素情報削除
  ActionElementDataAccess.delete_action_element(act_emt_id)  

  return

#******************************************************************************
# * 関数名 | get_manage_organization_usergrade_facade(organization_key, grade_id) 
# * 概要   | 基本設定 ユーザ等級情報取得処理窓口
# * 引数   | organization_key：組織キー、grade_id：等級ID
# * 戻り値 | 組織キーと等級IDに紐づくユーザ等級情報
# * 詳細   | 組織キーと等級IDをもとに、ユーザ等級情報を取得して返却
# ******************************************************************************
def get_manage_organization_usergrade_facade(organization_key, grade_id):
  data = []
  #ユーザ等級情報取得
  data = UserGradeDataAccess.get_user_grade_organization(organization_key, grade_id)
  
  return data

#******************************************************************************
# * 関数名 | get_manage_usergrade_facade(organization_key, user_id) 
# * 概要   | 基本設定 ユーザ等級情報取得処理窓口
# * 引数   | organization_key：組織キー、user_id：ユーザID
# * 戻り値 | 組織キーに紐づく行動要素情報
# * 詳細   | 組織キーをもとに、行動要素情報を取得して返却
# ******************************************************************************
def get_manage_usergrade_facade(organization_key, user_id):
  data = []
  grade_data = []
  user_grade_data = []
  user_data = []
  
  #ユーザ等級情報取得
  user_grade_data = UserGradeDataAccess.get_user_grade(user_id)
  
  #ユーザ情報取得
  user_data = UserDataAccess.get_user_partition_key(user_id)
  
  #等級着任日を数値に変更
  for row in user_grade_data:
    row["GRADE_JOIN_DATE"] = int(row["GRADE_JOIN_DATE"])
  
  #等級着任日の「昇順」でソート
  user_grade_data.sort(key=lambda x: x['GRADE_JOIN_DATE'])
  
  #等級情報取得
  grade_data = GradeDataAccess.get_grade(organization_key)
  
  #ユーザ等級情報整形
  for user_grade_row in user_grade_data:
    for grade_row in grade_data:
      if user_grade_row['GRADE_ID'] == grade_row['GRADE_ID']:
        data_next = {
          'USER_ID': user_grade_row['USER_ID'],
          'GRADE_ID': user_grade_row['GRADE_ID'],
          'ORGANIZATION_KEY': user_grade_row['ORGANIZATION_KEY'],
          'GRADE_JOIN_DATE': user_grade_row['GRADE_JOIN_DATE'],
          'GRADE_LEAVE_DATE': user_grade_row['GRADE_LEAVE_DATE'],
          'GRADE_VALID_FLG': user_grade_row['GRADE_VALID_FLG'],
          'CREATED_AT': user_grade_row['CREATED_AT'],
          'UPDATED_AT': user_grade_row['UPDATED_AT'],
          'GRADE_NAME': grade_row['GRADE_NAME'],
          'USER_RANK': grade_row['USER_RANK'],
          'USER_NAME': user_data[0]['USER_NAME']
        }
        data.append(data_next)
        break
  
  if len(data) == 0 :
    data = user_data
  
  return data

#******************************************************************************
# * 関数名 | get_manage_rank_facade(organization_key) 
# * 概要   | 基本設定 ランク設定情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づくランク設定情報
# * 詳細   | 組織キーをもとに、ランク設定情報を取得して返却
# ******************************************************************************
def get_manage_rank_facade(organization_key):
  data = []
  #行動要素情報取得
  data = RankSettingDataAccess.get_rank_setting(organization_key)

  #表示順序を数値に変更
  for row in data:
    row["SHOW_ORDER"] = int(row["SHOW_ORDER"])
    
  # ランク設定名の「昇順」でソート
  data.sort(key=lambda x: x['RANK_SETTING_NAME'])
  
   # 表示順序の「昇順」でソート
  data.sort(key=lambda x: x['SHOW_ORDER'])
  
  return data

#******************************************************************************
# * 関数名 | entry_manage_rank_facade(rank_dto)
# * 概要   | 基本設定 ランク設定情報登録窓口
# * 引数   | rank_dto：ランク設定情報
# * 戻り値 | なし
# * 詳細   | ランク設定情報を登録する制御 
# ******************************************************************************
def entry_manage_rank_facade(rank_dto):
  #ランク設定情報削除
  RankSettingDataAccess.delete_rank_setting(rank_dto[0]['RANK_SETTING_ID'])
  #ランク設定情報登録
  RankSettingDataAccess.entry_rank_setting(rank_dto)
  
  return

#******************************************************************************
# * 関数名 | delete_manage_rank_facade(rank_setting_id)
# * 概要   | 基本設定 ランク設定情報削除窓口
# * 引数   | rank_setting_id：ランク設定ID
# * 戻り値 | なし
# * 詳細   | ランク設定情報を削除する制御 
# ******************************************************************************
def delete_manage_rank_facade(rank_setting_id):
  #ランク設定情報削除
  RankSettingDataAccess.delete_rank_setting(rank_setting_id)  

  return

#******************************************************************************
# * 関数名 | entry_manage_usergrade_facade(usergrade_dto)
# * 概要   | スタッフ管理 ユーザ等級情報登録窓口
# * 引数   | usergrade_dto：ユーザ等級情報
# * 戻り値 | なし
# * 詳細   | ユーザ等級情報を登録する制御 
# ******************************************************************************
def entry_manage_usergrade_facade(usergrade_dto):
  user_id = usergrade_dto[0]['USER_ID']
  grade_id = usergrade_dto[0]['GRADE_ID']
  organization_key = usergrade_dto[0]['ORGANIZATION_KEY']
  
  #更新日付の1日前を取得
  dt_now = datetime.datetime.now()
  dt_1day_ago = dt_now + datetime.timedelta(days=-1)
  edit_leave_day = str(dt_1day_ago.year) + str(dt_1day_ago.month).zfill(2) + str(dt_1day_ago.day).zfill(2)
  
  #更新前の等級情報を取得し、有効フラグを無効に更新
  user_grade_data = UserGradeDataAccess.get_user_grade(user_id)
  for user_grade_row in user_grade_data:
    if user_grade_row['GRADE_VALID_FLG'] == CommonUtil.VALID_FLG_ON and \
      user_grade_row['GRADE_LEAVE_DATE'] == CommonUtil.INIT_DATE_VAL:
      UserGradeDataAccess.edit_valid_data(user_id, user_grade_row['GRADE_ID'], CommonUtil.VALID_FLG_OFF, edit_leave_day)
  
  #ユーザ等級情報削除
  UserGradeDataAccess.delete_user_grade(user_id, grade_id)
  #ユーザ等級情報登録
  UserGradeDataAccess.entry_user_grade(usergrade_dto)
  
  #等級情報のユーザランク取得
  user_rank = ''
  grade_data = GradeDataAccess.get_grade_partition_key(grade_id)
  for grade_row in grade_data:
    user_rank = grade_row['USER_RANK']
    break
  
  #ユーザ情報のユーザランク更新
  UserDataAccess.edit_user_rank(user_id, user_rank)
  
  #年度情報取得
  period_data = PeriodDataAccess.get_period(organization_key)
  for period_row in period_data:
    #0:目標設定未確定(目標作成前)、1:目標作成、2:評価中の場合
    if period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_BEFORE_GOAL or \
        period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_MAKE_GOAL or \
        period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_EVAL_DURING:
          #目標ユーザー情報取得
          goal_user_data = GoalUserDataAccess.get_goal_user_period_userid_index(period_row['PERIOD_ID'], user_id) 
          if len(goal_user_data) > 0:
            #ユーザーデータ取得
            user_data = UserDataAccess.get_user_partition_key(user_id)
            if len(user_data) > 0:
              #目標ユーザー情報の部署キー、ユーザーランク、等級IDを更新
              GoalUserDataAccess.update_goal_user_info(goal_user_data[0]['GOAL_ID'], goal_user_data[0]['USER_ID'], \
                user_data[0]['DEPARTMENT_KEY'], user_data[0]['DEPARTMENT_NAME'], user_data[0]['USER_RANK'], grade_id)
              break
  return

#******************************************************************************
# * 関数名 | delete_manage_usergrade_facade(user_id, grade_id)
# * 概要   | スタッフ管理 ユーザ等級情報削除窓口
# * 引数   | user_id：ユーザID、grade_id：等級ID
# * 戻り値 | なし
# * 詳細   | ユーザ等級情報を削除する制御 
# ******************************************************************************
def delete_manage_usergrade_facade(user_id, grade_id):
  #ユーザ等級情報削除
  UserGradeDataAccess.delete_user_grade(user_id, grade_id)
  
  #削除後の等級情報を取得
  user_grade_data = UserGradeDataAccess.get_user_grade(user_id)
  #等級着任日の「降順」でソート
  user_grade_data.sort(key=lambda x: x['GRADE_JOIN_DATE'], reverse=True)
  
  #削除後の等級情報を取得し、最新データの有効フラグを有効に更新
  for user_grade_row in user_grade_data:
    if user_grade_row['GRADE_VALID_FLG'] == CommonUtil.VALID_FLG_OFF:
      UserGradeDataAccess.edit_valid_data(user_id, user_grade_row['GRADE_ID'], CommonUtil.VALID_FLG_ON, CommonUtil.INIT_DATE_VAL)
       #等級情報のユーザランク取得
      user_rank = ''
      grade_data = GradeDataAccess.get_grade_partition_key(user_grade_row['GRADE_ID'])
      for grade_row in grade_data:
        user_rank = grade_row['USER_RANK']
        break
      #ユーザ情報のユーザランク更新
      UserDataAccess.edit_user_rank(user_id, user_rank)
      
      #年度情報取得
      period_data = PeriodDataAccess.get_period(user_grade_row['ORGANIZATION_KEY'])
      for period_row in period_data:
        #0:目標設定未確定(目標作成前)、1:目標作成、2:評価中の場合
        if period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_BEFORE_GOAL or \
           period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_MAKE_GOAL or \
           period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_EVAL_DURING:
             #目標ユーザー情報取得
             goal_user_data = GoalUserDataAccess.get_goal_user_period_userid_index(period_row['PERIOD_ID'], user_id) 
             if len(goal_user_data) > 0:
               #ユーザーデータ取得
               user_data = UserDataAccess.get_user_partition_key(user_id)
               if len(user_data) > 0:
                 #目標ユーザー情報の部署キー、ユーザーランク、等級IDを更新
                 GoalUserDataAccess.update_goal_user_info(goal_user_data[0]['GOAL_ID'], goal_user_data[0]['USER_ID'], \
                   user_data[0]['DEPARTMENT_KEY'], user_data[0]['DEPARTMENT_NAME'], user_data[0]['USER_RANK'], user_grade_row['GRADE_ID'])
                 break
      break
  
  return

#******************************************************************************
# * 関数名 | get_manage_period_facade(organization_key) 
# * 概要   | 年度設定 年度情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく年度情報
# * 詳細   | 組織キーをもとに、年度情報を取得して返却
# ******************************************************************************
def get_manage_period_facade(organization_key):
  data = []
  #年度情報取得
  data = PeriodDataAccess.get_period(organization_key)
  # 開始日の「降順」でソート
  data.sort(key=lambda x: x['PERIOD_START_DATE'], reverse=True)

  return data

#******************************************************************************
# * 関数名 | get_manage_period_final_facade(organization_key) 
# * 概要   | 年度設定 年度情報(完了)取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく年度情報
# * 詳細   | 組織キーをもとに、評価完了となった年度情報を取得して返却
# ******************************************************************************
def get_manage_period_final_facade(organization_key):
  data = []
  new_data = []
  #年度情報取得
  data = PeriodDataAccess.get_period(organization_key)
  for row in data:
    if row["PERIOD_STATUS"] == CommonUtil.PERIOD_STATUS_EVAL_COMPLETE:
      new_data.append(row)
      
  # 開始日の「降順」でソート
  new_data.sort(key=lambda x: x['PERIOD_START_DATE'], reverse=True)

  return new_data

#******************************************************************************
# * 関数名 | get_manage_period_primary_facade(period_id) 
# * 概要   | 年度設定 主キーによる年度情報取得処理窓口
# * 引数   | period_id：年度ID
# * 戻り値 | 年度IDに紐づく年度情報
# * 詳細   | 年度IDをもとに、年度情報を取得して返却
# ******************************************************************************
def get_manage_period_primary_facade(period_id):
  data = []
  #年度情報取得
  data = PeriodDataAccess.get_period_primary(period_id)
  
  return data

#******************************************************************************
# * 関数名 | get_manage_period_evaluation_facade(period_id) 
# * 概要   | 年度設定 年度インデックスによる評価情報取得処理窓口
# * 引数   | period_id：年度ID
# * 戻り値 | 年度IDに紐づく評価情報
# * 詳細   | 年度IDをもとに、評価情報を取得して返却
# ******************************************************************************
def get_manage_period_evaluation_facade(period_id):
  data = []
  #評価情報取得
  data = GoalUserDataAccess.get_goal_user_period_index(period_id)
  
  return data

#******************************************************************************
# * 関数名 | entry_manage_period_facade(period_dto)
# * 概要   | 年度設定 年度情報登録窓口
# * 引数   | period_dto：年度情報
# * 戻り値 | なし
# * 詳細   | 年度情報を登録する制御 
# ******************************************************************************
def entry_manage_period_facade(period_dto):
  #年度情報登録
  PeriodDataAccess.entry_period(period_dto)
  
  return

#******************************************************************************
# * 関数名 | end_period_facade(period_id, period_status)
# * 概要   | 年度設定 年度状態更新窓口
# * 引数   | period_id：年度ID、period_status：状態
# * 戻り値 | なし
# * 詳細   | 年度状態を更新する制御 
# ******************************************************************************
def end_period_facade(period_id, period_status, update_at):
  #年度状態更新
  PeriodDataAccess.update_period_status(period_id, period_status, update_at)
  
  return

#******************************************************************************
# * 関数名 | end_period_facade(period_id, period_status)
# * 概要   | 年度設定 年度状態更新窓口
# * 引数   | period_id：年度ID、period_status：状態
# * 戻り値 | なし
# * 詳細   | 年度状態を更新する制御 
# ******************************************************************************
def sendback_period_facade(period_id, period_status, update_at):
  #年度状態更新
  PeriodDataAccess.update_period_status(period_id, period_status, update_at)
  
  return

#******************************************************************************
# * 関数名 | delete_manage_period_facade(user_id, grade_id)
# * 概要   | 年度設定 年度情報削除窓口
# * 引数   | period_id：年度ID、period_status：状態
# * 戻り値 | なし
# * 詳細   | 年度情報を削除する制御 
# ******************************************************************************
def delete_manage_period_facade(period_id, period_status):
  if period_status != CommonUtil.PERIOD_STATUS_EVAL_DURING:
    #年度情報削除
    PeriodDataAccess.delete_period(period_id)

  return

#******************************************************************************
# * 関数名 | entry_manage_goal_facade(goal_entry_dto, isEdit)
# * 概要   | 年度設定 目標情報登録窓口
# * 引数   | goal_entry_dto：目標情報、isEdit：編集(True)、参照(False)
# * 戻り値 | なし
# * 詳細   | 目標情報を登録する制御 
# ******************************************************************************
def entry_manage_goal_facade(goal_entry_dto, isEdit):
  
  #目標情報取得
  data = GoalDataAccess.get_goal_primary(goal_entry_dto[0]['GOAL_ID'])
  count_goal = len(data)
  
  #編集モードの場合のみ、以下の処理を実行
  if isEdit == True:
    if count_goal == 0 :
      #目標情報が存在しない場合、新規登録
      GoalDataAccess.entry_goal(goal_entry_dto[0]['GOAL_ID'], goal_entry_dto)
    
    #目標情報再取得
    data = GoalDataAccess.get_goal_primary(goal_entry_dto[0]['GOAL_ID'])
    
    data_period = PeriodDataAccess.get_period_primary(goal_entry_dto[0]['PERIOD_ID'])
    if data_period[0]['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_BEFORE_GOAL:
      # 目標設定未確定(目標作成前)の場合、年度状態更新
      PeriodDataAccess.update_period_status(goal_entry_dto[0]['PERIOD_ID'], CommonUtil.PERIOD_STATUS_MAKE_GOAL, goal_entry_dto[0]['UPDATED_AT'])
  
  return data

#******************************************************************************
# * 関数名 | get_manage_goal_primary_facade(goal_id) 
# * 概要   | 年度項目設定 主キーによる目標情報取得処理窓口
# * 引数   | goal_id：目標ID
# * 戻り値 | 目標IDに紐づく目標情報
# * 詳細   | 目標IDをもとに、目標情報を取得して返却
# ******************************************************************************
def get_manage_goal_primary_facade(goal_id):
  data = []
  #目標情報取得
  data = GoalDataAccess.get_goal_primary(goal_id)
  
  return data

#******************************************************************************
# * 関数名 | update_goal_action_facade(group_id, goal_action_dto)
# * 概要   | 年度項目設定 目標情報の行動要素更新窓口
# * 引数   | group_id：行動要素番号、goal_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標情報の行動要素を更新する制御 
# ******************************************************************************
def update_goal_action_facade(goal_action_dto):
  
  #目標情報の行動要素更新
  GoalDataAccess.update_goal_allaction(goal_action_dto[0]['GOAL_ID'], goal_action_dto)

  return

#******************************************************************************
# * 関数名 | get_manages_organization_facade(organization_key) 
# * 概要   | 基本設定 組織情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく組織情報
# * 詳細   | 組織キーをもとに、組織情報を取得して返却
# ******************************************************************************
def get_manages_organization_facade(organization_key):
  data = []
  #組織情報取得
  data = OrganizationDataAccess.get_organization(organization_key)
  
  return data

#******************************************************************************
# * 関数名 | update_goal_allaction_facade(group_id, goal_action_dto)
# * 概要   | 年度項目設定 目標情報の行動要素更新窓口
# * 引数   | group_id：行動要素番号、goal_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標情報の全ての行動要素を更新する制御 
# ******************************************************************************
def update_goal_allaction_facade(goal_action_dto):
  
  #目標情報の行動要素更新
  GoalDataAccess.update_goal_allaction(goal_action_dto[0]['GOAL_ID'], goal_action_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_rate_facade(goal_rate_dto)
# * 概要   | 年度項目設定 目標情報の比率更新窓口
# * 引数   | goal_rate_dto：比率情報
# * 戻り値 | 目標情報
# * 詳細   | 目標情報の比率を更新する制御 
# ******************************************************************************
def update_goal_rate_facade(goal_rate_dto):
  
  #目標情報の行動要素更新
  GoalDataAccess.update_goal_rate(goal_rate_dto)
  #目標情報再取得
  data = GoalDataAccess.get_goal_primary(goal_rate_dto[0]['GOAL_ID'])

  return data

#******************************************************************************
# * 関数名 | update_evaluation_rate_facade(goal_rate_dto)
# * 概要   | スタッフ評価項目設定 評価情報の比率更新窓口
# * 引数   | goal_rate_dto：比率情報
# * 戻り値 | 目標情報
# * 詳細   | 目標情報の比率を更新する制御 
# ******************************************************************************
def update_evaluation_rate_facade(eval_rate_dto):
  
  #評価情報の行動要素更新
  GoalUserDataAccess.update_evaluation_rate(eval_rate_dto)
  #評価情報再取得
  data = CommonUtil.get_evaluation(eval_rate_dto[0]['GOAL_ID'], eval_rate_dto[0]['USER_ID'])

  return data

#******************************************************************************
# * 関数名 | copy_goal_action_facade(goal_copy_dto)
# * 概要   | 年度項目設定 目標情報の行動内容コピー窓口
# * 引数   | goal_copy_dto：コピーする行動内容
# * 戻り値 | なし
# * 詳細   | 目標情報の行動内容をコピーする制御 
# ******************************************************************************
def copy_goal_action_facade(goal_copy_dto):
  
  has_user_rank_M = False
  has_user_rank_S = False
  has_user_rank_J = False
  has_user_rank_E = False
  period_id = goal_copy_dto[0]['PERIOD_ID']
  department_key = goal_copy_dto[0]['DEPARTMENT_KEY']
  copy_original_rank = goal_copy_dto[0]['USER_RANK']
  entry_goal_id = ''
  
  user_data = UserDataAccess.get_user_department_index(goal_copy_dto[0]['DEPARTMENT_KEY'])
  for user_row in user_data:
    if user_row["USER_RANK"] == CommonUtil.USER_RANK_M:
      has_user_rank_M = True
    elif user_row["USER_RANK"] == CommonUtil.USER_RANK_S:
      has_user_rank_S = True
    elif user_row["USER_RANK"] == CommonUtil.USER_RANK_J:
      has_user_rank_J = True
    elif user_row["USER_RANK"] == CommonUtil.USER_RANK_E:
      has_user_rank_E = True
  
  #コピー処理(Mランク)
  if copy_original_rank != CommonUtil.USER_RANK_M and has_user_rank_M == True:
    #目標ID作成
    entry_goal_id = period_id + department_key + CommonUtil.USER_RANK_M
    goal_data_M = GoalDataAccess.get_goal_primary(entry_goal_id)
    if len(goal_data_M) == 0:
      #新規登録
      goal_copy_dto[0]['USER_RANK'] = CommonUtil.USER_RANK_M
      GoalDataAccess.entry_goal(entry_goal_id, goal_copy_dto)
    else:
      #更新
      if goal_data_M[0]['ACT_EMT_1_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
        goal_data_M[0]['ACT_EMT_2_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
          goal_data_M[0]['ACT_EMT_3_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_data_M[0]['ACT_EMT_4_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
              goal_data_M[0]['ACT_EMT_5_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
                goal_data_M[0]['ACT_EMT_6_ID'] == CommonUtil.GOAL_EMPTY_STRING :
        GoalDataAccess.update_goal_allaction(entry_goal_id, goal_copy_dto)    
    
  #コピー処理(Sランク)
  if copy_original_rank != CommonUtil.USER_RANK_S and has_user_rank_S == True:
    #目標ID作成
    entry_goal_id = period_id + department_key + CommonUtil.USER_RANK_S
    goal_data_S = GoalDataAccess.get_goal_primary(entry_goal_id)
    if len(goal_data_S) == 0:
      #新規登録
      goal_copy_dto[0]['USER_RANK'] = CommonUtil.USER_RANK_S
      GoalDataAccess.entry_goal(entry_goal_id, goal_copy_dto)
    else:
      #更新
      if goal_data_S[0]['ACT_EMT_1_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
        goal_data_S[0]['ACT_EMT_2_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
          goal_data_S[0]['ACT_EMT_3_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_data_S[0]['ACT_EMT_4_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
              goal_data_S[0]['ACT_EMT_5_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
                goal_data_S[0]['ACT_EMT_6_ID'] == CommonUtil.GOAL_EMPTY_STRING :
        GoalDataAccess.update_goal_allaction(entry_goal_id, goal_copy_dto)
    
  #コピー処理(Jランク)
  if copy_original_rank != CommonUtil.USER_RANK_J and has_user_rank_J == True:
    #目標ID作成
    entry_goal_id = period_id + department_key + CommonUtil.USER_RANK_J
    goal_data_J = GoalDataAccess.get_goal_primary(entry_goal_id)
    if len(goal_data_J) == 0:
      #新規登録
      goal_copy_dto[0]['USER_RANK'] = CommonUtil.USER_RANK_J
      GoalDataAccess.entry_goal(entry_goal_id, goal_copy_dto)
    else:
      #更新
      if goal_data_J[0]['ACT_EMT_1_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
        goal_data_J[0]['ACT_EMT_2_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
          goal_data_J[0]['ACT_EMT_3_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_data_J[0]['ACT_EMT_4_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
              goal_data_J[0]['ACT_EMT_5_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
                goal_data_J[0]['ACT_EMT_6_ID'] == CommonUtil.GOAL_EMPTY_STRING :
        GoalDataAccess.update_goal_allaction(entry_goal_id, goal_copy_dto)

  #コピー処理(Eランク)
  if copy_original_rank != CommonUtil.USER_RANK_E and has_user_rank_E == True:
    #目標ID作成
    entry_goal_id = period_id + department_key + CommonUtil.USER_RANK_E
    goal_data_E = GoalDataAccess.get_goal_primary(entry_goal_id)
    if len(goal_data_E) == 0:
      #新規登録
      goal_copy_dto[0]['USER_RANK'] = CommonUtil.USER_RANK_E
      GoalDataAccess.entry_goal(entry_goal_id, goal_copy_dto)
    else:
      #更新
      if goal_data_E[0]['ACT_EMT_1_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
        goal_data_E[0]['ACT_EMT_2_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
          goal_data_E[0]['ACT_EMT_3_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_data_E[0]['ACT_EMT_4_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
              goal_data_E[0]['ACT_EMT_5_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
                goal_data_E[0]['ACT_EMT_6_ID'] == CommonUtil.GOAL_EMPTY_STRING :
        GoalDataAccess.update_goal_allaction(entry_goal_id, goal_copy_dto)
          
  return

#******************************************************************************
# * 関数名 | copy_goal_grade_action_facade(goal_id, goal_copy_dto)
# * 概要   | 年度項目設定 目標等級情報の行動内容コピー窓口
# * 引数   | goal_id：目標ID、 goal_copy_dto：コピーする行動内容
# * 戻り値 | なし
# * 詳細   | 目標等級情報の行動内容をコピーする制御 
# ******************************************************************************
def copy_goal_grade_action_facade(goal_id, user_rank, goal_copy_dto):
  #組織キーをもとに等級情報を取得
  grade_data = GradeDataAccess.get_grade(goal_copy_dto[0]['ORGANIZATION_KEY'])
  for grade_row in grade_data:
    if user_rank == grade_row['USER_RANK']:
      #目標等級情報取得
      goal_grade_data = GoalGradeDataAccess.get_goal_grade(goal_id, grade_row['GRADE_ID'])
      if len(goal_grade_data) == 0:
        #目標等級データ登録
        GoalGradeDataAccess.entry_goal_grade(goal_id, goal_copy_dto[0], grade_row)
      else:
        if goal_grade_data[0]['ACT_EMT_1_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_grade_data[0]['ACT_EMT_2_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
              goal_grade_data[0]['ACT_EMT_3_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
                goal_grade_data[0]['ACT_EMT_4_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
                  goal_grade_data[0]['ACT_EMT_5_ID'] == CommonUtil.GOAL_EMPTY_STRING and \
                    goal_grade_data[0]['ACT_EMT_6_ID'] == CommonUtil.GOAL_EMPTY_STRING :
            #目標等級データ更新(行動目標)
            GoalGradeDataAccess.update_goal_grade_action(goal_id, grade_row['GRADE_ID'], goal_copy_dto)
  return

#******************************************************************************
# * 関数名 | copy_goal_grade_challenge_facade(goal_id, goal_copy_dto)
# * 概要   | 年度項目設定 目標等級情報の行動内容コピー窓口
# * 引数   | goal_id：目標ID、 goal_copy_dto：コピーする行動内容
# * 戻り値 | なし
# * 詳細   | 目標等級情報の行動内容をコピーする制御 
# ******************************************************************************
def copy_goal_grade_challenge_facade(goal_id, user_rank, goal_copy_dto):
  #組織キーをもとに等級情報を取得
  grade_data = GradeDataAccess.get_grade(goal_copy_dto[0]['ORGANIZATION_KEY'])
  for grade_row in grade_data:
    if user_rank == grade_row['USER_RANK']:
      #目標等級情報取得
      goal_grade_data = GoalGradeDataAccess.get_goal_grade(goal_id, grade_row['GRADE_ID'])
      if len(goal_grade_data) == 0:
        #目標等級データ登録
        GoalGradeDataAccess.entry_goal_grade(goal_id, goal_copy_dto[0], grade_row)
      else:
        if goal_grade_data[0]['CHG_GOAL_1_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_grade_data[0]['CHG_GOAL_2_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
              goal_grade_data[0]['CHG_GOAL_3_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
                goal_grade_data[0]['CHG_GOAL_4_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING :
            #目標等級データ更新(チャレンジ目標)
            GoalGradeDataAccess.update_goal_grade_challenge(goal_id, grade_row['GRADE_ID'], goal_copy_dto)
  return

#******************************************************************************
# * 関数名 | update_goal_action_other_facade(goal_other_dto)
# * 概要   | 年度項目設定 行動内容のその他情報の更新窓口
# * 引数   | goal_other_dto：行動内容その他情報
# * 戻り値 | なし
# * 詳細   | 目標情報の行動内容その他情報を更新する制御 
# ******************************************************************************
def update_goal_action_other_facade(goal_other_dto):
  
  #目標情報の行動内容その他情報更新
  GoalDataAccess.update_goal_action_other(goal_other_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_challenge_facade(group_id, goal_challenge_dto)
# * 概要   | 年度項目設定 目標情報のチャレンジ情報更新窓口
# * 引数   | goal_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 目標情報のチャレンジ情報を更新する制御 
# ******************************************************************************
def update_goal_challenge_facade(goal_challenge_dto):
  
  #目標情報のチャレンジ情報更新
  GoalDataAccess.update_goal_allchallenge(goal_challenge_dto[0]['GOAL_ID'], goal_challenge_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_allchallenge_facade(goal_challenge_dto)
# * 概要   | 年度項目設定 目標情報のチャレンジ情報更新窓口
# * 引数   | goal_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 目標情報の全てのチャレンジ情報を更新する制御 
# ******************************************************************************
def update_goal_allchallenge_facade(goal_challenge_dto):
  
  #目標情報のチャレンジ情報更新
  GoalDataAccess.update_goal_allchallenge(goal_challenge_dto[0]['GOAL_ID'], goal_challenge_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_challenge_other_facade(goal_other_dto)
# * 概要   | 年度項目設定 チャレンジ目標設定のその他情報の更新窓口
# * 引数   | goal_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標情報のチャレンジ目標設定その他情報を更新する制御 
# ******************************************************************************
def update_goal_challenge_other_facade(goal_other_dto):
  
  #目標情報のチャレンジ目標設定その他情報更新
  GoalDataAccess.update_goal_challenge_other(goal_other_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_challenge_title_facade(goal_other_dto)
# * 概要   | 年度項目設定 チャレンジ目標設定のタイトルの更新窓口
# * 引数   | goal_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標情報のチャレンジ目標設定タイトル情報を更新する制御 
# ******************************************************************************
def update_goal_challenge_title_facade(goal_other_dto):
  
  #目標情報のチャレンジ目標設定タイトル更新
  GoalDataAccess.update_goal_challenge_title(goal_other_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_challenge_guide_facade(goal_other_dto)
# * 概要   | 年度項目設定 チャレンジ目標設定の凡例の更新窓口
# * 引数   | goal_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標情報のチャレンジ目標設定凡例情報を更新する制御 
# ******************************************************************************
def update_goal_challenge_guide_facade(goal_other_dto):
  
  #目標情報のチャレンジ目標設定凡例更新
  GoalDataAccess.update_goal_challenge_guide(goal_other_dto)

  return

#******************************************************************************
# * 関数名 | copy_goal_challenge_facade(goal_copy_dto)
# * 概要   | 年度項目設定 目標情報のチャレンジ目標コピー窓口
# * 引数   | goal_copy_dto：コピーするチャレンジ目標
# * 戻り値 | なし
# * 詳細   | 目標情報のチャレンジ目標をコピーする制御 
# ******************************************************************************
def copy_goal_challenge_facade(goal_copy_dto):
  
  has_user_rank_M = False
  has_user_rank_S = False
  has_user_rank_J = False
  has_user_rank_E = False
  period_id = goal_copy_dto[0]['PERIOD_ID']
  department_key = goal_copy_dto[0]['DEPARTMENT_KEY']
  copy_original_rank = goal_copy_dto[0]['USER_RANK']
  entry_goal_id = ''
  
  user_data = UserDataAccess.get_user_department_index(goal_copy_dto[0]['DEPARTMENT_KEY'])
  for user_row in user_data:
    if user_row["USER_RANK"] == CommonUtil.USER_RANK_M:
      has_user_rank_M = True
    elif user_row["USER_RANK"] == CommonUtil.USER_RANK_S:
      has_user_rank_S = True
    elif user_row["USER_RANK"] == CommonUtil.USER_RANK_J:
      has_user_rank_J = True
    elif user_row["USER_RANK"] == CommonUtil.USER_RANK_E:
      has_user_rank_E = True
  
  #コピー処理(Mランク)
  if copy_original_rank != CommonUtil.USER_RANK_M and has_user_rank_M == True:
    #目標ID作成
    entry_goal_id = period_id + department_key + CommonUtil.USER_RANK_M
    goal_data_M = GoalDataAccess.get_goal_primary(entry_goal_id)
    if len(goal_data_M) == 0:
      #新規登録
      goal_copy_dto[0]['USER_RANK'] = CommonUtil.USER_RANK_M
      GoalDataAccess.entry_goal(entry_goal_id, goal_copy_dto)
    else:
      #更新
      if goal_data_M[0]['CHG_GOAL_1_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
        goal_data_M[0]['CHG_GOAL_2_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
          goal_data_M[0]['CHG_GOAL_3_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_data_M[0]['CHG_GOAL_4_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING :
        GoalDataAccess.update_goal_allchallenge(entry_goal_id, goal_copy_dto)
  
  #コピー処理(Sランク)
  if copy_original_rank != CommonUtil.USER_RANK_S and has_user_rank_S == True:
    #目標ID作成
    entry_goal_id = period_id + department_key + CommonUtil.USER_RANK_S
    goal_data_S = GoalDataAccess.get_goal_primary(entry_goal_id)
    if len(goal_data_S) == 0:
      #新規登録
      goal_copy_dto[0]['USER_RANK'] = CommonUtil.USER_RANK_S
      GoalDataAccess.entry_goal(entry_goal_id, goal_copy_dto)
    else:
      #更新
      if goal_data_S[0]['CHG_GOAL_1_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
        goal_data_S[0]['CHG_GOAL_2_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
          goal_data_S[0]['CHG_GOAL_3_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_data_S[0]['CHG_GOAL_4_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING :
        GoalDataAccess.update_goal_allchallenge(entry_goal_id, goal_copy_dto)
  
  #コピー処理(Jランク)
  if copy_original_rank != CommonUtil.USER_RANK_J and has_user_rank_J == True:
    #目標ID作成
    entry_goal_id = period_id + department_key + CommonUtil.USER_RANK_J
    goal_data_J = GoalDataAccess.get_goal_primary(entry_goal_id)
    if len(goal_data_J) == 0:
      #新規登録
      goal_copy_dto[0]['USER_RANK'] = CommonUtil.USER_RANK_J
      GoalDataAccess.entry_goal(entry_goal_id, goal_copy_dto)
    else:
      #更新
      if goal_data_J[0]['CHG_GOAL_1_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
        goal_data_J[0]['CHG_GOAL_2_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
          goal_data_J[0]['CHG_GOAL_3_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_data_J[0]['CHG_GOAL_4_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING :
        GoalDataAccess.update_goal_allchallenge(entry_goal_id, goal_copy_dto)
  
  #コピー処理(Eランク)
  if copy_original_rank != CommonUtil.USER_RANK_E and has_user_rank_E == True:
    #目標ID作成
    entry_goal_id = period_id + department_key + CommonUtil.USER_RANK_E
    goal_data_E = GoalDataAccess.get_goal_primary(entry_goal_id)
    if len(goal_data_E) == 0:
      #新規登録
      goal_copy_dto[0]['USER_RANK'] = CommonUtil.USER_RANK_E
      GoalDataAccess.entry_goal(entry_goal_id, goal_copy_dto)
    else:
      #更新
      if goal_data_E[0]['CHG_GOAL_1_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
        goal_data_E[0]['CHG_GOAL_2_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
          goal_data_E[0]['CHG_GOAL_3_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING and \
            goal_data_E[0]['CHG_GOAL_4_CONTENT'] == CommonUtil.GOAL_EMPTY_STRING :
        GoalDataAccess.update_goal_allchallenge(entry_goal_id, goal_copy_dto)
        
  return

#******************************************************************************
# * 関数名 | update_goal_total_goal_facade(goal_total_dto)
# * 概要   | 年度項目設定 総合目標、他情報の更新窓口
# * 引数   | goal_total_dto：総合目標、他
# * 戻り値 | なし
# * 詳細   | 目標情報の総合目標及び課題タイトルを更新する制御 
# ******************************************************************************
def update_goal_total_goal_facade(goal_total_dto):
  
  #目標情報の総合目標、他情報更新
  GoalDataAccess.update_goal_total_goal(goal_total_dto)

  return

#******************************************************************************
# * 関数名 | delete_evaluation_facade(goal_id)
# * 概要   | 年度項目設定 評価情報の削除窓口
# * 引数   | goal_id：目標ID
# * 戻り値 | なし
# * 詳細   | 目標IDに一致する評価情報を削除する制御 
# ******************************************************************************
def delete_evaluation_facade(goal_id):
  #評価情報の削除
  EvaluationDataAccess.delete_evaluation(goal_id)
  return

#******************************************************************************
# * 関数名 | get_manage_evaluations_facade(periodId, departmentKey, userRank, userName) 
# * 概要   | スタッフ評価設定 検索条件による評価情報取得処理窓口
# * 引数   | periodId：年度ID、departmentKey：部署キー、userRank：ユーザランク、userName：ユーザ氏名、login_user_rank: ログインユーザランク
# * 戻り値 | 検索条件に紐づく評価情報
# * 詳細   | 検索条件をもとに、評価情報を取得して返却
# ******************************************************************************
def get_manage_evaluations_facade(period_id, department_key, user_rank, user_name, login_user_rank):
  data = []
  search_data = []
  new_data = []
  user_name_decode = urllib.parse.unquote(user_name)
  
  #評価情報取得
  data = GoalUserDataAccess.get_goal_user_period_index(period_id)
  for row in data:
    if login_user_rank == CommonUtil.USER_RANK_TOP:
      #ログインユーザがTOPの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_M:
      #ログインユーザがMの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_S:
      #ログインユーザがSの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_J:
      #ログインユーザがJの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        search_data.append(row)
  
  for row in search_data:
    if department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #検索条件全てセット
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #優先順位とユーザ名 
      if row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #部署名とユーザ名
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名と優先順位
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名
      if row["DEPARTMENT_KEY"].find(department_key) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #優先順位
      if row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #ユーザ名
      if row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    else:
      new_data.append(row)
  
  # ユーザ名ふりがなの「昇順」でソート  
  new_data.sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return new_data

#******************************************************************************
# * 関数名 | delete_manage_evaluation_facade(goal_id, user_id)
# * 概要   | スタッフ評価設定 評価情報削除窓口
# * 引数   | goal_id：目標ID、user_id：ユーザID、period_id：年度ID
# * 戻り値 | なし
# * 詳細   | 評価情報を削除する制御 
# ******************************************************************************
def delete_manage_evaluation_facade(goal_id, user_id, period_id, update_at):
  #評価情報削除
  GoalUserDataAccess.delete_goal_user(goal_id, user_id)
  GoalContentDataAccess.delete_goal_content(goal_id, user_id)
  GoalChallengeDataAccess.delete_goal_challenge(goal_id, user_id)
  GoalActionPointDataAccess.delete_goal_actionpoint(goal_id, user_id)
  GoalActionTotalDataAccess.delete_goal_actiontotal(goal_id, user_id)
  
  #TODO情報削除
  TodoDataAccess.delete_todo(goal_id, user_id, CommonUtil.TODO_EVAL_KBN_SELF)
  TodoDataAccess.delete_todo(goal_id, user_id, CommonUtil.TODO_EVAL_KBN_FIRST)
  TodoDataAccess.delete_todo(goal_id, user_id, CommonUtil.TODO_EVAL_KBN_SECOND)
  
  #年度情報更新(評価情報が0件の場合、年度の状態を[1:目標作成]に更新)
  data = GoalUserDataAccess.get_goal_user(goal_id, user_id)
  if len(data) == 0 :
    PeriodDataAccess.update_period_status(period_id, CommonUtil.PERIOD_STATUS_MAKE_GOAL, update_at)
  
  
#******************************************************************************
# * 関数名 | get_manage_evaluation_facade(goal_id, user_id) 
# * 概要   | スタッフ評価項目設定 主キーによる評価情報取得処理窓口
# * 引数   | goal_id：目標ID、user_id：ユーザID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーをもとに、評価情報を取得して返却
# ******************************************************************************
def get_manage_evaluation_facade(goal_id, user_id):
  #評価情報取得
  data = CommonUtil.get_evaluation(goal_id, user_id)
  return data

#******************************************************************************
# * 関数名 | update_evaluation_action_facade(group_id, evaluation_action_dto)
# * 概要   | スタッフ評価項目設定 評価情報の行動要素更新窓口
# * 引数   | evaluation_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 評価情報の行動要素を更新する制御 
# ******************************************************************************
def update_evaluation_action_facade(evaluation_action_dto):
  
  #評価情報の行動要素更新
  GoalUserDataAccess.update_evaluation_allaction(evaluation_action_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_allaction_facade(evaluation_action_dto)
# * 概要   | スタッフ評価項目設定 目標情報の行動要素更新窓口
# * 引数   | goal_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標情報の全ての行動要素を更新する制御 
# ******************************************************************************
def update_evaluation_allaction_facade(goal_action_dto):
  
  #評価情報の行動要素更新
  GoalUserDataAccess.update_evaluation_allaction(goal_action_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_action_other_facade(evaluation_other_dto)
# * 概要   | 年度項目設定 行動内容のその他情報の更新窓口
# * 引数   | evaluation_other_dto：行動内容その他情報
# * 戻り値 | なし
# * 詳細   | 評価情報の行動内容その他情報を更新する制御 
# ******************************************************************************
def update_evaluation_action_other_facade(evaluation_other_dto):
  
  #評価情報の行動内容その他情報更新
  GoalUserDataAccess.update_evaluation_action_other(evaluation_other_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_challenge_facade(group_id, evaluation_challenge_dto)
# * 概要   | スタッフ評価項目設定 評価情報のチャレンジ情報更新窓口
# * 引数   | evaluation_action_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 評価情報のチャレンジ情報を更新する制御 
# ******************************************************************************
def update_evaluation_challenge_facade(evaluation_challenge_dto):
  
  #評価情報のチャレンジ情報更新
  GoalUserDataAccess.update_evaluation_allchallenge(evaluation_challenge_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_challenge_other_facade(evaluation_other_dto)
# * 概要   | スタッフ評価項目設定 チャレンジ目標設定のその他情報の更新窓口
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 評価情報のチャレンジ目標設定その他情報を更新する制御 
# ******************************************************************************
def update_evaluation_challenge_other_facade(evaluation_other_dto):
  
  #評価情報のチャレンジ目標設定その他情報更新
  EvaluationDataAccess.update_evaluation_challenge_other(evaluation_other_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_challenge_title_facade(evaluation_other_dto)
# * 概要   | スタッフ評価項目設定 チャレンジ目標設定のタイトルの更新窓口
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 評価情報のチャレンジ目標設定タイトルを更新する制御 
# ******************************************************************************
def update_evaluation_challenge_title_facade(evaluation_other_dto):
  
  #評価情報のチャレンジ目標設定タイトル更新
  GoalUserDataAccess.update_evaluation_challenge_title(evaluation_other_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_challenge_guide_facade(evaluation_other_dto)
# * 概要   | スタッフ評価項目設定 チャレンジ目標設定の凡例の更新窓口
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 評価情報のチャレンジ目標設定凡例を更新する制御 
# ******************************************************************************
def update_evaluation_challenge_guide_facade(evaluation_other_dto):
  
  #評価情報のチャレンジ目標設定凡例更新
  GoalUserDataAccess.update_evaluation_challenge_guide(evaluation_other_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_allchallenge_facade(goal_challenge_dto)
# * 概要   | スタッフ評価項目設定 評価情報のチャレンジ情報更新窓口
# * 引数   | evaluation_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 評価情報の全てのチャレンジ情報を更新する制御 
# ******************************************************************************
def update_evaluation_allchallenge_facade(evaluation_challenge_dto):
  
  #評価情報のチャレンジ情報更新
  GoalUserDataAccess.update_evaluation_allchallenge(evaluation_challenge_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_total_goal_facade(evaluation_total_dto)
# * 概要   | スタッフ評価項目設定 総合目標、他情報の更新窓口
# * 引数   | evaluation_total_dto：総合目標、他
# * 戻り値 | なし
# * 詳細   | 評価情報の総合目標及び課題タイトルを更新する制御 
# ******************************************************************************
def update_evaluation_total_goal_facade(evaluation_total_dto):
  
  #評価情報の総合目標、他情報更新
  GoalUserDataAccess.update_evaluation_total_goal(evaluation_total_dto)

  return

#******************************************************************************
# * 関数名 | get_self_evaluation_facade(period_id, goal_id, user_id) 
# * 概要   | 自己評価 検索条件による評価情報取得処理窓口
# * 引数   | goal_id：目標ID、user_id：ユーザID
# * 戻り値 | 検索条件に紐づく評価情報
# * 詳細   | 検索条件をもとに、評価情報を取得して返却
# ******************************************************************************
def get_self_evaluation_facade(period_id, goal_id, user_id):
  period_data = []
  goal_data = []
  data = []
  
  #年度情報取得
  period_data = PeriodDataAccess.get_period_primary(period_id)
  #評価情報取得
  goal_data = GoalUserDataAccess.get_goal_user_period_index(period_id)
  
  for goal_row in goal_data:
    if goal_row['USER_ID'] == user_id:
      data = [{
        'PERIOD_NAME': period_data[0]['PERIOD_NAME'],
        'PERIOD_START_DATE': period_data[0]['PERIOD_START_DATE'],
        'PERIOD_END_DATE': period_data[0]['PERIOD_END_DATE'],
        
        'GOAL_ID': goal_row['GOAL_ID'],
        'USER_ID': goal_row['USER_ID'],
        'EVAL_STATUS': goal_row['EVAL_STATUS'],
        'EVAL_NO_COMPLETE_SELF': goal_row['EVAL_NO_COMPLETE_SELF'],
        'EVAL_NUM': goal_row['EVAL_NUM']
      }]
      break
  
  return data

#******************************************************************************
# * 関数名 | get_first_evaluation_facade(period_id, department_key, user_rank, user_name, login_user_rank) 
# * 概要   | 一次評価 検索条件による評価情報取得処理窓口
# * 引数   | periodId：年度ID、departmentKey：部署キー、userRank：ユーザランク、userName：ユーザ氏名、login_user_rank: ログインユーザランク
# * 戻り値 | 検索条件に紐づく評価情報
# * 詳細   | 検索条件をもとに、評価情報を取得して返却
# ******************************************************************************
def get_first_evaluation_facade(period_id, department_key, user_rank, user_name, login_user_rank):
  period_data = []
  goal_data = []
  search_data = []
  new_data = []
  user_name_decode = urllib.parse.unquote(user_name)
  
  #年度情報取得
  period_data = PeriodDataAccess.get_period_primary(period_id)
  if len(period_data) == 0:
    #年度情報が存在しない場合は処理終了
    return new_data
  
  #評価情報取得
  goal_data = GoalUserDataAccess.get_goal_user_period_index(period_id)
  for row in goal_data:
    #評価状態が「評価前」「二次評価待ち」「二次評価中」「完了」以外を取得
    if row["EVAL_STATUS"] != CommonUtil.EVAL_STATUS_BEFORE and row["EVAL_STATUS"] != CommonUtil.EVAL_STATUS_SECOND_WAIT and row["EVAL_STATUS"] != CommonUtil.EVAL_STATUS_SECOND_DURING and row["EVAL_STATUS"] != CommonUtil.EVAL_STATUS_COMPLETE :
      if login_user_rank == CommonUtil.USER_RANK_TOP:
        #ログインユーザがTOPの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_M:
        #ログインユーザがMの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_S:
        #ログインユーザがSの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_J:
        #ログインユーザがJの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
          search_data.append(row)
  
  for row in search_data:
    if department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #検索条件全てセット
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #優先順位とユーザ名 
      if row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #部署名とユーザ名
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名と優先順位
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名
      if row["DEPARTMENT_KEY"].find(department_key) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #優先順位
      if row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #ユーザ名
      if row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    else:
      new_data.append(row)
  
  #ユーザ名ふりがなの「昇順」でソート  
  new_data.sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return new_data

#******************************************************************************
# * 関数名 | get_second_evaluation_facade(period_id, department_key, user_rank, user_name, login_user_rank) 
# * 概要   | 二次評価 検索条件による評価情報取得処理窓口
# * 引数   | periodId：年度ID、departmentKey：部署キー、userRank：ユーザランク、userName：ユーザ氏名、login_user_rank: ログインユーザランク
# * 戻り値 | 検索条件に紐づく評価情報
# * 詳細   | 検索条件をもとに、評価情報を取得して返却
# ******************************************************************************
def get_second_evaluation_facade(period_id, department_key, user_rank, user_name, login_user_rank):
  period_data = []
  goal_data = []
  search_data = []
  new_data = []
  user_name_decode = urllib.parse.unquote(user_name)
  
  #年度情報取得
  period_data = PeriodDataAccess.get_period_primary(period_id)
  if len(period_data) == 0:
    #年度情報が存在しない場合は処理終了
    return new_data
  
  #評価情報取得
  goal_data = GoalUserDataAccess.get_goal_user_period_index(period_id)
  for row in goal_data:
    #評価状態が「評価前」「自己評価待ち」「自己評価中」以外を取得
    if row["EVAL_STATUS"] != CommonUtil.EVAL_STATUS_BEFORE and row["EVAL_STATUS"] != CommonUtil.EVAL_STATUS_SELF_WAIT and row["EVAL_STATUS"] != CommonUtil.EVAL_STATUS_SELF_DURING :
      if login_user_rank == CommonUtil.USER_RANK_TOP:
        #ログインユーザがTOPの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_M:
        #ログインユーザがMの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_S:
        #ログインユーザがSの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_J:
        #ログインユーザがJの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
          search_data.append(row)
  
  for row in search_data:
    if department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #検索条件全てセット
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #優先順位とユーザ名 
      if row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #部署名とユーザ名
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名と優先順位
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名
      if row["DEPARTMENT_KEY"].find(department_key) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #優先順位
      if row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #ユーザ名
      if row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    else:
      new_data.append(row)
  
  #ユーザ名ふりがなの「昇順」でソート  
  new_data.sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return new_data

#******************************************************************************
# * 関数名 | update_self_evaluation_totalgoal_facade(evaluation_total_dto)
# * 概要   | 自己評価項目設定 総合目標の更新窓口
# * 引数   | evaluation_total_dto：総合目標
# * 戻り値 | なし
# * 詳細   | 評価情報の総合目標を更新する制御 
# ******************************************************************************
def update_self_evaluation_totalgoal_facade(evaluation_total_dto):
  
  #評価情報存在チェック
  data = GoalContentDataAccess.get_goal_content(evaluation_total_dto[0]['GOAL_ID'], evaluation_total_dto[0]['USER_ID'])
  if len(data) > 0:
    #評価情報の総合目標、他情報更新
    GoalContentDataAccess.update_self_evaluation_totalgoal(evaluation_total_dto)
    GoalUserDataAccess.update_eval_status(evaluation_total_dto[0]['GOAL_ID'], evaluation_total_dto[0]['USER_ID'], evaluation_total_dto[0]['EVAL_STATUS'], evaluation_total_dto[0]['UPDATED_AT'])

  return data

#******************************************************************************
# * 関数名 | update_evaluation_actemt_self_facade(eval_no, evaluation_action_dto)
# * 概要   | 自己評価項目設定 行動要素の自己評価更新窓口
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：行動要素評価情報
# * 戻り値 | なし
# * 詳細   | 行動要素の評価を更新する制御 
# ******************************************************************************
def update_evaluation_actemt_self_facade(eval_no, evaluation_actemt_dto):
  
  #評価情報存在チェック
  data = GoalActionPointDataAccess.get_goal_actionpoint(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'])
  if len(data) == 0:
    #0件の場合は処理終了
    return data
  
  #評価情報の行動要素の評価更新
  GoalActionPointDataAccess.update_actemt_score_self(eval_no, evaluation_actemt_dto)
  GoalUserDataAccess.update_eval_status(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'], evaluation_actemt_dto[0]['EVAL_STATUS'], evaluation_actemt_dto[0]['UPDATED_AT'])
  
  return data

#******************************************************************************
# * 関数名 | update_evaluation_actemt_first_facade(eval_no, evaluation_action_dto)
# * 概要   | 一次評価項目設定 行動要素の一次評価更新窓口
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：行動要素評価情報
# * 戻り値 | なし
# * 詳細   | 行動要素の評価を更新する制御 
# ******************************************************************************
def update_evaluation_actemt_first_facade(eval_no, evaluation_actemt_dto):
  
  #評価情報存在チェック
  data = GoalActionPointDataAccess.get_goal_actionpoint(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'])
  if len(data) == 0:
    #0件の場合は処理終了
    return data
  
  #評価情報の行動要素の評価更新
  GoalActionPointDataAccess.update_actemt_score_first(eval_no, evaluation_actemt_dto)
  GoalUserDataAccess.update_eval_status(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'], evaluation_actemt_dto[0]['EVAL_STATUS'], evaluation_actemt_dto[0]['UPDATED_AT'])
  
  return data

#******************************************************************************
# * 関数名 | update_evalstatus_facade(goal_id, user_id, eval_status, eval_status)
# * 概要   | 自己/一次評価項目設定 行動要素の自己/一次評価更新窓口
# * 引数   | goal_id：目標ID、user_id：ユーザーID、eval_status：状態
# * 戻り値 | なし
# * 詳細   | 行動要素の評価を更新する制御 
# ******************************************************************************
def update_evalstatus_facade(goal_id, user_id, eval_status, update_at):
  
  #評価情報の状態更新
  GoalUserDataAccess.update_eval_status(goal_id, user_id, eval_status, update_at)
  return

#******************************************************************************
# * 関数名 | update_evaluation_actemt_second_facade(group_id, evaluation_action_dto)
# * 概要   | 二次次評価項目設定 行動要素の二次評価更新窓口
# * 引数   | group_id：行動要素番号、evaluation_actemt_dto：行動要素評価情報
# * 戻り値 | なし
# * 詳細   | 行動要素の評価を更新する制御 
# ******************************************************************************
def update_evaluation_actemt_second_facade(group_id, evaluation_actemt_dto):
  
  #評価情報存在チェック
  data = GoalUserDataAccess.get_goal_user(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'])
  if len(data) == 0:
    #0件の場合は処理終了
    return data
  
  #評価情報の行動要素の評価更新
  GoalActionTotalDataAccess.update_actemt_second_score(group_id, evaluation_actemt_dto)
  #評価情報の状態更新
  GoalUserDataAccess.update_eval_status(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'], evaluation_actemt_dto[0]['EVAL_STATUS'], evaluation_actemt_dto[0]['UPDATED_AT'])
  
  return data

#******************************************************************************
# * 関数名 | update_evaluation_chggoal_self_facade(eval_no, evaluation_action_dto)
# * 概要   | 自己評価項目設定 チャレンジ目標の自己評価更新窓口
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：チャレンジ目標評価情報
# * 戻り値 | なし
# * 詳細   | チャレンジ目標の評価を更新する制御 
# ******************************************************************************
def update_evaluation_chggoal_self_facade(eval_no, evaluation_actemt_dto):
  
  #評価情報存在チェック
  data = GoalChallengeDataAccess.get_goal_challenge(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'])
  if len(data) == 0:
    #0件の場合は処理終了
    return data
  
  #評価情報のチャレンジ目標の評価更新
  GoalChallengeDataAccess.update_chggoal_score_self(eval_no, evaluation_actemt_dto)
  GoalUserDataAccess.update_eval_status(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'], evaluation_actemt_dto[0]['EVAL_STATUS'], evaluation_actemt_dto[0]['UPDATED_AT'])
  return data

#******************************************************************************
# * 関数名 | update_evaluation_chggoal_first_facade(eval_no, evaluation_action_dto)
# * 概要   | 一次評価項目設定 チャレンジ目標の一次評価更新窓口
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：チャレンジ目標評価情報
# * 戻り値 | なし
# * 詳細   | チャレンジ目標の評価を更新する制御 
# ******************************************************************************
def update_evaluation_chggoal_first_facade(eval_no, evaluation_actemt_dto):
  
  #評価情報存在チェック
  data = GoalChallengeDataAccess.get_goal_challenge(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'])
  if len(data) == 0:
    #0件の場合は処理終了
    return data
  
  #評価情報のチャレンジ目標の評価更新
  GoalChallengeDataAccess.update_chggoal_score_first(eval_no, evaluation_actemt_dto)
  GoalUserDataAccess.update_eval_status(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'], evaluation_actemt_dto[0]['EVAL_STATUS'], evaluation_actemt_dto[0]['UPDATED_AT'])
  return data

#******************************************************************************
# * 関数名 | update_evaluation_chggoal_second_facade(group_id, evaluation_action_dto)
# * 概要   | 二次評価項目設定 チャレンジ目標の二次評価更新窓口
# * 引数   | group_id：グループ番号、evaluation_actemt_dto：チャレンジ目標評価情報
# * 戻り値 | なし
# * 詳細   | チャレンジ目標の二次評価を更新する制御 
# ******************************************************************************
def update_evaluation_chggoal_second_facade(group_id, evaluation_actemt_dto):
  
  #評価情報存在チェック
  data = GoalUserDataAccess.get_goal_user(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'])
  if len(data) == 0:
    #0件の場合は処理終了
    return data
  
  #評価情報のチャレンジ目標の評価更新
  GoalChallengeDataAccess.update_chggoal_second_score(group_id, evaluation_actemt_dto)

  return data

#******************************************************************************
# * 関数名 | update_evaluation_taskcontent_facade(eval_no, evaluation_action_dto)
# * 概要   | 自己/一次評価項目設定 課題内容の自己/一次評価更新窓口
# * 引数   | eval_no：評価番号、evaluation_actemt_dto：課題内容評価情報
# * 戻り値 | なし
# * 詳細   | 課題内容を更新する制御 
# ******************************************************************************
def update_evaluation_taskcontent_facade(eval_no, evaluation_actemt_dto):
  
  #評価情報存在チェック
  data = GoalContentDataAccess.get_goal_content(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'])
  if len(data) > 0:
    #評価情報の課題内容更新
    GoalContentDataAccess.update_task_content(eval_no, evaluation_actemt_dto)
    GoalUserDataAccess.update_eval_status(evaluation_actemt_dto[0]['GOAL_ID'], evaluation_actemt_dto[0]['USER_ID'], evaluation_actemt_dto[0]['EVAL_STATUS'], evaluation_actemt_dto[0]['UPDATED_AT'])
    
  return data

#******************************************************************************
# * 関数名 | get_evaluation_confirm_members_facade(organization_key, department_key, user_rank, user_name, login_user_rank, first_last_edit)
# * 概要   | 自己/一次評価項目設定 評価者検索窓口
# * 引数   | organization_key：組織キー、department_key：部署キー、user_rank：ユーザランクキー、user_name：氏名、login_user_rank: ログインユーザランク, first_last_edit：一次評価最終月(有効(1)/無効(0))
# * 戻り値 | 検索条件に紐づく評価者ユーザ情報
# * 詳細   | 検索条件に紐づく評価者ユーザ情報を取得して返却 
# ******************************************************************************
def get_evaluation_confirm_members_facade(organization_key, department_key, user_rank, user_name, login_user_rank, first_last_edit):
  data = []
  search_data = []
  new_data = []
  user_name_decode = urllib.parse.unquote(user_name)
  
  #ユーザ情報取得
  data = UserDataAccess.get_member(organization_key)
    
  #ユーザランクによる調整
  if first_last_edit == CommonUtil.VALID_FLG_ON :
    #一次評価が最終月の場合（二次評価依頼）
    for row in data:
      if login_user_rank == CommonUtil.USER_RANK_TOP:
        #ログインユーザがTOPの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_M:
        #ログインユーザがMの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_S:
        #ログインユーザがSの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_J:
        #ログインユーザがJの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_E:
        #ログインユーザがEの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1:
          search_data.append(row)
  else :
    #一次評価が最終月でない場合
    for row in data:
      if login_user_rank == CommonUtil.USER_RANK_TOP:
        #ログインユーザがTOPの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_M:
        #ログインユーザがMの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_S:
        #ログインユーザがSの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_J:
        #ログインユーザがJの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
              row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1:
          search_data.append(row)
      elif login_user_rank == CommonUtil.USER_RANK_E:
        #ログインユーザがEの場合
        if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
            row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
              row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
                row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1:
          search_data.append(row)
  
  for row in search_data:
    if department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #検索条件全てセット
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #優先順位とユーザ名 
      if row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #部署名とユーザ名
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名と優先順位
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名
      if row["DEPARTMENT_KEY"].find(department_key) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #優先順位
      if row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #ユーザ名
      if row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    else:
      new_data.append(row)

  # ユーザ名ふりがなの「昇順」でソート  
  new_data.sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return new_data

#******************************************************************************
# * 関数名 | get_evaluation_confirm_members_init_facade(organization_key, first_user_id, login_user_rank)
# * 概要   | 自己/一次評価項目設定 評価者検索窓口
# * 引数   | organization_key：組織キー、first_user_id：一次評価者ユーザID、login_user_rank: ログインユーザランク
# * 戻り値 | 検索条件に紐づく評価者ユーザ情報
# * 詳細   | 検索条件に紐づく評価者ユーザ情報を取得して返却 
# ******************************************************************************
def get_evaluation_confirm_members_init_facade(organization_key, first_user_id, login_user_rank):
  data = []
  search_data = []
  new_data = []
  
  #ユーザ情報取得
  data = UserDataAccess.get_member(organization_key)
    
  #ユーザランクによる調整
  for row in data:
    if login_user_rank == CommonUtil.USER_RANK_TOP:
      #ログインユーザがTOPの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_M:
      #ログインユーザがMの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_S:
      #ログインユーザがSの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_J:
      #ログインユーザがJの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_E:
      #ログインユーザがEの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_TOP) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1:
        search_data.append(row)
  
  for row in search_data:
    if row["USER_ID"] == first_user_id:
        new_data.append(row)
        break
  
  return new_data

#******************************************************************************
# * 関数名 | update_evaluation_confirm_facade(evaluation_action_dto)
# * 概要   | 自己/一次評価項目設定 確定更新窓口
# * 引数   | evaluation_actemt_dto：課題内容評価情報
# * 戻り値 | なし
# * 詳細   | 確定処理を更新する制御 
# ******************************************************************************
def update_evaluation_confirm_facade(evaluation_actemt_dto):
   
   #評価情報の課題内容更新
  GoalUserDataAccess.update_status_content(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                        evaluation_actemt_dto)
  GoalActionTotalDataAccess.update_total_score(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                        evaluation_actemt_dto)
  GoalChallengeDataAccess.update_total_score(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                        evaluation_actemt_dto)
  
  #ToDo情報の削除
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SELF)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_FIRST)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SECOND)
  #ToDo情報の登録
  TodoDataAccess.entry_todo(evaluation_actemt_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_confirm_second_facade(evaluation_action_dto)
# * 概要   | 二次評価項目設定 確定更新窓口
# * 引数   | evaluation_actemt_dto：課題内容評価情報
# * 戻り値 | なし
# * 詳細   | 確定処理を更新する制御 
# ******************************************************************************
def update_evaluation_confirm_second_facade(evaluation_actemt_dto):
   
   #評価情報の課題内容更新
  GoalUserDataAccess.update_status_content_second(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                        evaluation_actemt_dto)
  
  #ToDo情報の削除
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SELF)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_FIRST)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SECOND)
  return

#******************************************************************************
# * 関数名 | update_evaluation_second_facade(evaluation_action_dto)
# * 概要   | 自己/一次評価項目設定 差戻更新窓口
# * 引数   | evaluation_actemt_dto：課題内容評価情報
# * 戻り値 | なし
# * 詳細   | 差戻処理を更新する制御 
# ******************************************************************************
def update_evaluation_sendback_facade(evaluation_actemt_dto):
   
   #評価情報の差戻更新
  GoalUserDataAccess.update_sendback_content(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                        evaluation_actemt_dto)
  
  #ToDo情報の削除
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SELF)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_FIRST)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SECOND)
  #ToDo情報の登録
  TodoDataAccess.entry_todo(evaluation_actemt_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_sendback_second_facade(evaluation_action_dto)
# * 概要   | 二次評価項目設定 差戻更新窓口
# * 引数   | evaluation_actemt_dto：課題内容評価情報
# * 戻り値 | なし
# * 詳細   | 差戻処理を更新する制御 
# ******************************************************************************
def update_evaluation_sendback_second_facade(evaluation_actemt_dto):
   
   #評価情報の差戻更新
  GoalUserDataAccess.update_sendback_content(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                        evaluation_actemt_dto)
  
  #ToDo情報の削除
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SELF)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_FIRST)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SECOND)
  #ToDo情報の登録
  TodoDataAccess.entry_todo(evaluation_actemt_dto)

  return

#******************************************************************************
# * 関数名 | update_evaluation_fix_second_facade(evaluation_action_dto)
# * 概要   | 二次評価項目設定 修正更新窓口
# * 引数   | evaluation_actemt_dto：課題内容評価情報
# * 戻り値 | なし
# * 詳細   | 修正処理を更新する制御 
# ******************************************************************************
def update_evaluation_fix_second_facade(evaluation_actemt_dto):
   
   #評価情報の修正更新
  EvaluationDataAccess.update_fix_content(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                        evaluation_actemt_dto)
  
  #ToDo情報の削除
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SELF)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_FIRST)
  TodoDataAccess.delete_todo(evaluation_actemt_dto[0]['GOAL_ID'], \
                                        evaluation_actemt_dto[0]['USER_ID'], \
                                          CommonUtil.TODO_EVAL_KBN_SECOND)
  #ToDo情報の登録
  TodoDataAccess.entry_todo(evaluation_actemt_dto)

  return

#******************************************************************************
# * 関数名 | get_situation_evaluation_facade(period_id, department_key, eval_status, user_name) 
# * 概要   | 評価状況 検索条件による評価情報取得処理窓口
# * 引数   | period_id：年度ID、department_key：部署キー、eval_status：評価状況、user_name：ユーザ氏名
# * 戻り値 | 検索条件に紐づく評価情報
# * 詳細   | 検索条件をもとに、評価情報を取得して返却
# ******************************************************************************
def get_situation_evaluation_facade(period_id, department_key, eval_status, user_name):
  period_data = []
  goal_data = []
  new_data = []
  user_name_decode = urllib.parse.unquote(user_name)
  
  #年度情報取得
  period_data = PeriodDataAccess.get_period_primary(period_id)
  if len(period_data) == 0:
    #年度情報が存在しない場合は処理終了
    return new_data
  
  #評価情報取得
  goal_data = GoalUserDataAccess.get_goal_user_period_index(period_id)

  for row in goal_data:
    if department_key != CommonUtil.EMPTY_STRING and eval_status != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #検索条件全てセット
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["EVAL_STATUS"].find(eval_status) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and eval_status != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #評価状況とユーザ名 
      if row["EVAL_STATUS"].find(eval_status) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and eval_status == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #部署名とユーザ名
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and eval_status != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名と評価状況
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["EVAL_STATUS"].find(eval_status) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and eval_status == CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名
      if row["DEPARTMENT_KEY"].find(department_key) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and eval_status != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #優先順位
      if row["EVAL_STATUS"].find(eval_status) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and eval_status == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #ユーザ名
      if row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    else:
      new_data.append(row)
  
  #ユーザ名ふりがなの「昇順」でソート  
  new_data.sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return new_data

#******************************************************************************
# * 関数名 | get_todo_list_facade(user_id)
# * 概要   | ToDoリスト検索窓口
# * 引数   | user_id: ログインユーザID
# * 戻り値 | ログインユーザIDに紐づくToDoリスト
# * 詳細   | ログインユーザIDに紐づくToDoリストを取得して返却 
# ******************************************************************************
def get_todo_list_facade(user_id):
  #ToDoリスト取得
  data = TodoDataAccess.get_todo_list(user_id)
  
  #更新日時の「昇順」でソート  
  data.sort(key=lambda x: x['UPDATED_AT'])
  
  return data

#******************************************************************************
# * 関数名 | delete_todo_facade(todo_id, todo_eval_kbn)
# * 概要   | ToDo情報削除窓口
# * 引数   | todo_id：ToDoID、todo_eval_kbn：評価区分
# * 戻り値 | なし
# * 詳細   | ToDo情報を削除する制御 
# ******************************************************************************
def delete_todo_facade(todo_id, todo_eval_kbn):
  #ToDo情報削除
  TodoDataAccess.delete_todo_primary(todo_id, todo_eval_kbn)
  return

#******************************************************************************
# * 関数名 | update_login_user_facade(user_id)
# * 概要   | ログインユーザ更新窓口
# * 引数   | user_id：ユーザID
# * 戻り値 | なし
# * 詳細   | ログインユーザ情報を更新する制御 
# ******************************************************************************
def update_login_user_facade(user_id, update_at):
  #ユーザ情報取得
  user_data = UserDataAccess.get_user_partition_key(user_id)
  #部署情報取得
  department_data = DepartmentDataAccess.get_department_primary(user_data[0]['DEPARTMENT_KEY'])
  #役職情報取得
  position_data = PositionDataAccess.get_position_primary(user_data[0]['POSITION_ID'])
  
  if len(department_data) > 0 and len(position_data) > 0: 
    if user_data[0]['DEPARTMENT_NAME'] != department_data[0]['DEPARTMENT_NAME'] or user_data[0]['POSITION_NAME'] != position_data[0]['POSITION_NAME'] :
      #ユーザ情報更新
      UserDataAccess.update_user_belongs(user_id, department_data[0]['DEPARTMENT_NAME'], position_data[0]['POSITION_NAME'], update_at)
    
  return

#******************************************************************************
# * 関数名 | get_sumlist_detail_facade(period_id, login_user_rank) 
# * 概要   | 自己評価 検索条件による評価情報取得処理窓口
# * 引数   | period_id：年度ID、login_user_rank：ログイン者のユーザランク
# * 戻り値 | 検索条件に紐づく評価情報
# * 詳細   | 検索条件をもとに、評価情報を取得して返却
# ******************************************************************************
def get_sumlist_detail_facade(period_id, login_user_rank):
  search_data = []
  toral_data = []
  
  #評価情報取得
  search_data = GoalUserDataAccess.get_goal_user_period_index(period_id)
  for row in search_data:
    if login_user_rank == CommonUtil.USER_RANK_TOP:
      #ログインユーザがTOPの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        toral_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_M:
      #ログインユーザがMの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        toral_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_S:
      #ログインユーザがSの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        toral_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_J:
      #ログインユーザがJの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        toral_data.append(row)
  
  #ユーザ名ふりがなの「昇順」でソート  
  toral_data.sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return toral_data

#******************************************************************************
# * 関数名 | get_sum_person_facade(organization_key, department_key, user_rank, user_name, login_user_rank) 
# * 概要   | 集計表示一覧（個人別）検索処理窓口
# * 引数   | organization_key：組織キー、department_key：部署キー、user_rank：優先順位、user_name：ユーザ氏名、login_user_rank：ログイン者のユーザランク
# * 戻り値 | 検索条件に紐づく集計表示一覧（個人別）
# * 詳細   | 検索条件をもとに、集計表示一覧（個人別）を取得して返却
# ******************************************************************************
def get_sum_person_facade(organization_key, department_key, user_rank, user_name, login_user_rank):
  goal_data = []
  search_data = []
  new_data = []
  user_name_decode = urllib.parse.unquote(user_name)
  
  #評価情報取得（評価状態が完了のデータを取得）
  search_data = GoalUserDataAccess.get_goal_user_organization_status_index(organization_key, CommonUtil.EVAL_STATUS_COMPLETE)
  
  #ログインユーザーによるデータ絞り込み
  for row in search_data:
    if login_user_rank == CommonUtil.USER_RANK_TOP:
      #ログインユーザがTOPの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        goal_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_M:
      #ログインユーザがMの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        goal_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_S:
      #ログインユーザがSの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        goal_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_J:
      #ログインユーザがJの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        goal_data.append(row)
  
  for row in goal_data:
    if department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #検索条件全てセット
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #評価状況とユーザ名 
      if row["USER_RANK"].find(user_rank) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #部署名とユーザ名
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名と評価状況
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #部署名
      if row["DEPARTMENT_KEY"].find(department_key) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING and user_name == CommonUtil.EMPTY_STRING:
      #優先順位
      if row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING and user_name != CommonUtil.EMPTY_STRING:
      #ユーザ名
      if row["USER_NAME"].find(user_name_decode) != -1:
        new_data.append(row)
    else:
      new_data.append(row)
  
  # 開始日の「降順」でソート
  new_data.sort(key=lambda x: x['PERIOD_START_DATE'], reverse=True)
  #ユーザ名ふりがなの「昇順」でソート  
  new_data.sort(key=lambda x: x['USER_NAME_FURIGANA'])
  
  return new_data


#******************************************************************************
# * 関数名 | get_usergrade_valid_facade(organization_key) 
# * 概要   | 有効なユーザー等級データ取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 検索条件に紐づくユーザー等級情報
# * 詳細   | 検索条件をもとに、有効なユーザー等級情報を取得して返却
# ******************************************************************************
def get_usergrade_valid_facade(organization_key):
  user_grade_valid_data = []
  user_grade_data = []
  user_data = []
  #組織キーをもとに、有効なユーザー等級データを取得
  user_grade_data = UserGradeDataAccess.get_user_grade_organization_key(organization_key)
  #組織キーをもとに、ユーザーデータを取得
  user_data = UserDataAccess.get_member(organization_key)
  
  for user_grade_row in user_grade_data:
    department_key = ''
    position_id = ''
    #ユーザーデータからユーザIDに一致するデータ行を取得
    for user_row in user_data:
      if user_grade_row['USER_ID'] == user_row['USER_ID'] : 
        department_key = user_row['DEPARTMENT_KEY']
        position_id = user_row['POSITION_ID']
        break
        
    #ユーザー等級データを追加
    user_grade_valid_row = {
      'USER_ID' : user_grade_row['USER_ID'],
      'GRADE_ID' : user_grade_row['GRADE_ID'],
      'GRADE_JOIN_DATE' : user_grade_row['GRADE_JOIN_DATE'],
      'GRADE_LEAVE_DATE' : user_grade_row['GRADE_LEAVE_DATE'],
      'DEPARTMENT_KEY' : department_key,
      'POSITION_ID' : position_id
    }
    user_grade_valid_data.append(user_grade_valid_row)
    
  return user_grade_valid_data

#******************************************************************************
# * 関数名 | output_salary_facade(organization_key, period_end_date, calc_period_end_date)
# * 概要   | 昇格・昇給機能 出力窓口
# * 引数   | organization_key：組織キー、period_end_date：年度終了日、 use_period_end_date：集計に使用する終了日
# * 戻り値 | 昇格・昇給データ
# * 詳細   | 引数に設定された年度から最大4期分のデータをさかのぼって目標ユーザー取得して返却 
#          | なお、第3引数の終了日は、集計に使用する年度データ.終了日の2年前の日付を設定
#          | ※例：第2引数の年度終了日が[20250331]の場合、[20230331]が設定される
# ******************************************************************************
def output_salary_facade(organization_key, period_end_date, calc_period_end_date):
  nend_all_data = []
  nend_calc_data = []
  salary_data = []
  
  #組織キーをもとに、年度データを取得
  nend_all_data = PeriodDataAccess.get_period(organization_key)
  
  #最大4期分の年度データを設定
  for nend_row in nend_all_data:
    if int(calc_period_end_date) < int(nend_row["PERIOD_END_DATE"]) <= int(period_end_date) :
      nend_calc_data.append(nend_row)
  
  #最大4期分の目標ユーザーデータを取得
  for nend_calc_row in nend_calc_data:
    #目標ユーザー取得
    goal_user_temp_data = GoalUserDataAccess.get_goal_user_period_index(nend_calc_row["PERIOD_ID"])
    salary_data.append(goal_user_temp_data)
    
  return salary_data

#******************************************************************************
# * 関数名 | get_manage_grade_evaluations_facade(period_id, department_key, user_rank, user_name, login_user_rank) 
# * 概要   | 等級評価設定 検索条件による目標等級情報取得処理窓口
# * 引数   | periodId：年度ID、departmentKey：部署キー、userRank：ユーザランク、login_user_rank: ログインユーザランク
# * 戻り値 | 検索条件に紐づく目標等級情報
# * 詳細   | 検索条件をもとに、目標等級情報を取得して返却
# ******************************************************************************
def get_manage_grade_evaluations_facade(period_id, department_key, user_rank, login_user_rank):
  data = []
  search_data = []
  new_data = []
  
  #評価情報取得
  data = GoalGradeDataAccess.get_goal_grade_period_index(period_id)
  for row in data:
    if login_user_rank == CommonUtil.USER_RANK_TOP:
      #ログインユーザがTOPの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_M) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_M:
      #ログインユーザがMの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_S) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_S:
      #ログインユーザがSの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_J) != -1 or \
          row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        search_data.append(row)
    elif login_user_rank == CommonUtil.USER_RANK_J:
      #ログインユーザがJの場合
      if row["USER_RANK"].find(CommonUtil.USER_RANK_E) != -1:
        search_data.append(row)
  
  for row in search_data:
    if department_key != CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING:
      #検索条件全てセット
      if row["DEPARTMENT_KEY"].find(department_key) != -1 and row["USER_RANK"].find(user_rank) != -1 :
        new_data.append(row)
    elif department_key != CommonUtil.EMPTY_STRING and user_rank == CommonUtil.EMPTY_STRING:
      #部署名
      if row["DEPARTMENT_KEY"].find(department_key) != -1:
        new_data.append(row)
    elif department_key == CommonUtil.EMPTY_STRING and user_rank != CommonUtil.EMPTY_STRING:
      #優先順位
      if row["USER_RANK"].find(user_rank) != -1:
        new_data.append(row)
    else:
      new_data.append(row)
  
  # 等級名の「昇順」でソート  
  new_data.sort(key=lambda x: x['GRADE_NAME'])
  
  return new_data

#******************************************************************************
# * 関数名 | get_manage_goal_grade_facade(goal_id, grade_id) 
# * 概要   | 等級評価項目設定 主キーによる目標等級情報取得処理窓口
# * 引数   | goal_id：目標ID、grade_id：等級ID
# * 戻り値 | 主キーに紐づく目標等級情報
# * 詳細   | 主キーをもとに、目標等級情報を取得して返却
# ******************************************************************************
def get_manage_goal_grade_facade(goal_id, grade_id):
  #目標等級情報取得
  data = GoalGradeDataAccess.get_goal_grade(goal_id, grade_id)
  return data

#******************************************************************************
# * 関数名 | update_goal_grade_allaction_facade(evaluation_action_dto)
# * 概要   | 等級評価項目設定 目標等級情報の行動要素更新窓口
# * 引数   | goal_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標等級情報の全ての行動要素を更新する制御 
# ******************************************************************************
def update_goal_grade_allaction_facade(goal_action_dto):
  
  #目標等級情報の行動要素更新
  GoalGradeDataAccess.update_goal_grade_allaction(goal_action_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_grade_action_facade(group_id, evaluation_action_dto)
# * 概要   | 等級評価項目設定 目標等級情報の行動要素更新窓口
# * 引数   | evaluation_action_dto：行動要素情報
# * 戻り値 | なし
# * 詳細   | 目標等級情報の行動要素を更新する制御 
# ******************************************************************************
def update_goal_grade_action_facade(evaluation_action_dto):
  
  #目標等級情報の行動要素更新
  GoalGradeDataAccess.update_goal_grade_allaction(evaluation_action_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_grade_action_other_facade(evaluation_other_dto)
# * 概要   | 等級目標項目設定 行動内容のその他情報の更新窓口
# * 引数   | evaluation_other_dto：行動内容その他情報
# * 戻り値 | なし
# * 詳細   | 目標等級情報の行動内容その他情報を更新する制御 
# ******************************************************************************
def update_goal_grade_action_other_facade(evaluation_other_dto):
  
  #評価情報の行動内容その他情報更新
  GoalGradeDataAccess.update_goal_grade_action_other(evaluation_other_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_grade_challenge_title_facade(evaluation_other_dto)
# * 概要   | 等級評価項目設定 チャレンジ目標設定のタイトルの更新窓口
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 目標等級情報のチャレンジ目標設定タイトルを更新する制御 
# ******************************************************************************
def update_goal_grade_challenge_title_facade(evaluation_other_dto):
  
  #目標等級情報のチャレンジ目標設定タイトル更新
  GoalGradeDataAccess.update_goal_grade_challenge_title(evaluation_other_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_grade_challenge_guide_facade(evaluation_other_dto)
# * 概要   | 等級評価項目設定 チャレンジ目標設定の凡例の更新窓口
# * 引数   | evaluation_other_dto：チャレンジ目標設定その他情報
# * 戻り値 | なし
# * 詳細   | 評価情報のチャレンジ目標設定凡例を更新する制御 
# ******************************************************************************
def update_goal_grade_challenge_guide_facade(evaluation_other_dto):
  
  #目標等級情報のチャレンジ目標設定凡例更新
  GoalGradeDataAccess.update_goal_grade_challenge_guide(evaluation_other_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_grade_challenge_facade(group_id, evaluation_challenge_dto)
# * 概要   | 等級評価項目設定 目標等級情報のチャレンジ情報更新窓口
# * 引数   | evaluation_action_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 目標等級情報のチャレンジ情報を更新する制御 
# ******************************************************************************
def update_goal_grade_challenge_facade(evaluation_challenge_dto):
  
  #目標等級情報のチャレンジ情報更新
  GoalGradeDataAccess.update_goal_grade_allchallenge(evaluation_challenge_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_grade_allchallenge_facade(goal_challenge_dto)
# * 概要   | 等級評価項目設定 目標等級情報のチャレンジ情報更新窓口
# * 引数   | evaluation_challenge_dto：チャレンジ情報
# * 戻り値 | なし
# * 詳細   | 評価情報の全てのチャレンジ情報を更新する制御 
# ******************************************************************************
def update_goal_grade_allchallenge_facade(evaluation_challenge_dto):
  
  #目標等級情報のチャレンジ情報更新
  GoalGradeDataAccess.update_goal_grade_allchallenge(evaluation_challenge_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_grade_total_goal_facade(evaluation_total_dto)
# * 概要   | 等級評価項目設定 総合目標、他情報の更新窓口
# * 引数   | evaluation_total_dto：総合目標、他
# * 戻り値 | なし
# * 詳細   | 目標等級情報の総合目標及び課題タイトルを更新する制御 
# ******************************************************************************
def update_goal_grade_total_goal_facade(evaluation_total_dto):
  
  #目標等級情報の総合目標、他情報更新
  GoalGradeDataAccess.update_goal_grade_total_goal(evaluation_total_dto)

  return

#******************************************************************************
# * 関数名 | update_goal_grade_rate_facade(goal_rate_dto)
# * 概要   | 等級評価項目設定 目標等級情報の比率更新窓口
# * 引数   | goal_rate_dto：比率情報
# * 戻り値 | 目標等級情報
# * 詳細   | 目標等級情報の比率を更新する制御 
# ******************************************************************************
def update_goal_grade_rate_facade(eval_rate_dto):
  
  #評価情報の行動要素更新
  GoalGradeDataAccess.update_goal_grade_rate(eval_rate_dto)
  #目標等級情報再取得
  data = GoalGradeDataAccess.get_goal_grade(eval_rate_dto[0]['GOAL_ID'], eval_rate_dto[0]['GRADE_ID'])

  return data

#******************************************************************************
# * 関数名 | update_manage_goaluser_facade(organaization_key, user_id)
# * 概要   | スタッフ管理 目標ユーザー情報更新窓口
# * 引数   | organization_key：組織キー、user_id：ユーザーID
# * 戻り値 | なし
# * 詳細   | 目標ユーザー情報を更新する制御 
# ******************************************************************************
def update_manage_goaluser_facade(organization_key, user_id):
  #年度情報取得
  period_data = PeriodDataAccess.get_period(organization_key)
  for period_row in period_data:
    #0:目標設定未確定(目標作成前)、1:目標作成、2:評価中の場合
    if period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_BEFORE_GOAL or \
        period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_MAKE_GOAL or \
        period_row['PERIOD_STATUS'] == CommonUtil.PERIOD_STATUS_EVAL_DURING:
          #目標ユーザー情報取得
          goal_user_data = GoalUserDataAccess.get_goal_user_period_userid_index(period_row['PERIOD_ID'], user_id) 
          if len(goal_user_data) > 0:
            #ユーザーデータ取得
            user_data = UserDataAccess.get_user_partition_key(user_id)
            if len(user_data) > 0:
              #目標ユーザー情報の部署キー、ユーザーランク、等級IDを更新
              GoalUserDataAccess.update_goal_user_info(goal_user_data[0]['GOAL_ID'], goal_user_data[0]['USER_ID'], \
                user_data[0]['DEPARTMENT_KEY'], user_data[0]['DEPARTMENT_NAME'], user_data[0]['USER_RANK'], goal_user_data[0]['GRADE_ID'])
              break
  
  return

#******************************************************************************
# * 関数名 | get_login_user_facade(user_id) 
# * 概要   | 管理 ログインユーザー情報取得処理窓口
# * 引数   | user_id：ユーザーID
# * 戻り値 | ログインユーザーIDに紐づくユーザー情報
# * 詳細   | ログインユーザーIDをもとに、ユーザー情報を取得して返却
# ******************************************************************************
def get_login_user_facade(user_id):
  data = []
  #ユーザー情報取得
  data = UserDataAccess.get_user_partition_key(user_id)  
  return data

#******************************************************************************
# * 関数名 | get_organization_user_facade(organization_key) 
# * 概要   | 管理 組織キーに紐づくユーザー情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づくユーザー情報
# * 詳細   | 組織キーをもとに、ユーザー情報を取得して返却
# ******************************************************************************
def get_organization_user_facade(organization_key):
  data = []
  #ユーザー情報取得
  data = UserDataAccess.get_member(organization_key)  
  return data