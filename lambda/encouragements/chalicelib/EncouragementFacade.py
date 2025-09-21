import hashlib
import urllib.parse
from chalicelib import EncouragementDataAccess
from chalicelib import NiceDataAccess
from chalicelib import UserDataAccess
from chalicelib import SessionDataAccess
from chalicelib import OrganizationDataAccess
from chalicelib import PositionDataAccess
from chalicelib import DepartmentDataAccess
from chalicelib import S3DataAccess
from chalicelib import UserGradeDataAccess
from chalicelib import GradeDataAccess
from chalicelib import CommonUtil
from datetime import datetime as dt



#******************************************************************************
# * 関数名 | get_onboarding_facade(session_id) 
# * 概要   | オンボーディング処理窓口
# * 引数   | session_id：セッションID
# * 戻り値 | 条件に一致したログインユーザの初回ログインフラグ及びユーザランク
# * 詳細   | セッションIDをもとに、ユーザの初回ログインフラグ及びユーザランクを取得して返却 
# ******************************************************************************
def get_onboarding_facade(session_id):
  #返却情報
  data = []

  #セッション情報からユーザID取得
  session_data = []
  session_data = SessionDataAccess.get_session_info(session_id)
  count_session = len(session_data)
  
  #ユーザ情報を取得
  if count_session > 0 :
    user_data = []
    user_data = UserDataAccess.get_user_partition_key(session_data[0]['USER_ID'])
    count_user = len(user_data)

    if count_user > 0 :
      ###### ユーザ情報を取得できた場合、オンボード情報を返却
      
      # オンボードフラグ
      onboard_flg = False;
      expiretion = user_data[0]['EXPIRATION'];
      if expiretion == CommonUtil.EXPIRATION_START_USE :
        # 使用状態が「0:使用開始」の場合、オンボードフラグをTrueに設定
        onboard_flg = True

      # ユーザランク
      user_rank_str = ''
      user_rank = user_data[0]['USER_RANK'];
      if user_rank == CommonUtil.USER_RANK_TOP :
        user_rank_str = CommonUtil.USER_RANK_TOP_STR
      elif user_rank == CommonUtil.USER_RANK_M :
        user_rank_str = CommonUtil.USER_RANK_M_STR
      elif user_rank == CommonUtil.USER_RANK_S :
        user_rank_str = CommonUtil.USER_RANK_S_STR
      elif user_rank == CommonUtil.USER_RANK_E :
        user_rank_str = CommonUtil.USER_RANK_E_STR
      elif user_rank == CommonUtil.USER_RANK_J :
        user_rank_str = CommonUtil.USER_RANK_J_STR
      else :
        user_rank_str = user_rank

      # 返却情報
      data = [{
        'ONBOARDING_FLAG': onboard_flg,
        'POSITION': user_rank_str    
      }]

  return data

#******************************************************************************
# * 関数名 | entry_onboarding_facade(session_id) 
# * 概要   | オンボーディング更新処理窓口
# * 引数   | session_id：セッションID
# * 戻り値 | 条件に一致したログインユーザの初回ログインフラグ及びユーザランク
# * 詳細   | セッションIDをもとに、ユーザの使用状態を「1:使用中」に更新し、
#            初回ログインフラグ及びユーザランクを返却 
# ******************************************************************************
def entry_onboarding_facade(session_id):
  #返却情報
  data = []

  #セッション情報からユーザID取得
  session_data = []
  session_data = SessionDataAccess.get_session_info(session_id)
  count_session = len(session_data)
  
  #ユーザ情報を取得
  if count_session > 0 :
    user_data = []
    user_data = UserDataAccess.get_user_partition_key(session_data[0]['USER_ID'])
    count_user = len(user_data)

    if count_user > 0 :
      ###### ユーザ情報を取得できた場合、使用状態を更新し、オンボード情報を返却
      # 使用状態更新
      UserDataAccess.edit_expiration(session_data[0]['USER_ID'], CommonUtil.EXPIRATION_IN_USE)
      
      # オンボードフラグ
      onboard_flg = False;

      # ユーザランク
      user_rank_str = ''
      user_rank = user_data[0]['USER_RANK'];
      if user_rank == CommonUtil.USER_RANK_M :
        user_rank_str = CommonUtil.USER_RANK_M_STR
      elif user_rank == CommonUtil.USER_RANK_S :
        user_rank_str = CommonUtil.USER_RANK_S_STR
      elif user_rank == CommonUtil.USER_RANK_E :
        user_rank_str = CommonUtil.USER_RANK_E_STR
      elif user_rank == CommonUtil.USER_RANK_J :
        user_rank_str = CommonUtil.USER_RANK_J_STR
      else :
        user_rank_str = user_rank

      # 返却情報
      data = [{
        'ONBOARDING_FLAG': onboard_flg,
        'POSITION': user_rank_str    
      }]

  return data

#******************************************************************************
# * 関数名 | get_session_facade(session_id) 
# * 概要   | セッション存在チェック処理窓口
# * 引数   | session_id：セッションID
# * 戻り値 | 条件に一致したセッション情報を返却
# * 詳細   | セッションIDをもとに、セッション情報を取得して返却 
# ******************************************************************************
def get_session_facade(session_id):
  #返却情報
  data = []

  #session_idをもとに、セッション情報を取得
  data = SessionDataAccess.get_session_info(session_id)

  return data

#******************************************************************************
# * 関数名 | login_auth_facade(user_id, password, organaization_key) 
# * 概要   | ログイン認証処理窓口
# * 引数   | login_id : ログインユーザID、password：ログインパスワード、organaization_key：組織キー
# * 戻り値 | ユーザ情報及びセッションID
# * 詳細   | ログイン情報をもとにユーザ情報を取得し、セッションIDを作成して返却 
# ******************************************************************************
def login_auth_facade(login_id, password, organaization_key):
  data = []
  count_user = 0
  count_organizaition = 0

  #ユーザ情報取得
  login_id_db = organaization_key + login_id
  users = UserDataAccess.get_user(login_id_db, password)
  count_user = len(users)
  
  #ユーザ等級情報取得
  has_user_grade = CommonUtil.VALID_FLAG_OFF
  if count_user > 0:
    user_grade = UserGradeDataAccess.get_user_grade(users[0]['USER_ID'])
    count_user_grade = len(user_grade)
    if count_user_grade > 0:
      #ユーザ等級情報あり
      has_user_grade = CommonUtil.VALID_FLAG_ON
      #等級着任日を数値に変更
      for row in user_grade:
        row["GRADE_JOIN_DATE"] = int(row["GRADE_JOIN_DATE"])
      #等級着任日の「降順」でソート
      user_grade.sort(key=lambda x: x['GRADE_JOIN_DATE'], reverse=True)
      
      #最新着任日の等級情報を取得
      grade_data = GradeDataAccess.get_grade_partition_key(user_grade[0]['GRADE_ID'])
      if len(grade_data) > 0:
        #最新着任日の等級情報を使用して、ユーザ情報のユーザランクを更新
        UserDataAccess.edit_user_rank(users[0]['USER_ID'], grade_data[0]['USER_RANK'])
        #最新のユーザ情報を取得
        users = UserDataAccess.get_user(login_id_db, password)
            
    
  #組織情報取得
  organaizations = OrganizationDataAccess.get_organization(organaization_key)
  count_organizaition = len(organaizations)

  if count_user > 0 and count_organizaition > 0:
    #ユーザ情報を取得できた場合、セッションID作成
    tdatetime = dt.now()
    datetime_str = tdatetime.strftime("%Y%m%d%H%M%S")
    dat = datetime_str + login_id_db + "craft-smith.com"
    session_id = hashlib.md5(dat.encode()).hexdigest()

    #セッション情報削除
    SessionDataAccess.delete_session(users[0]['USER_ID'])
    #セッション情報登録
    SessionDataAccess.create_session(session_id, users[0]['USER_ID'], password, organaization_key)
    
    data = [{
        'ORGANIZATION_NAME': organaizations[0]['ORGANIZATION_NAME'],
        'INITIAL_PASSWORD': organaizations[0]['INITIAL_PASSWORD'],
        'COMMENT_MIN_STRING': organaizations[0]['COMMENT_MIN_STRING'],
        'END_OPERATING_DATE': organaizations[0]['END_OPERATING_DATE'],
        'ORGANIZATION_EXPIRATION':organaizations[0]['EXPIRATION'],
        'USER_RANK_NAME_1':organaizations[0]['USER_RANK_NAME_1'],
        'USER_RANK_NAME_2':organaizations[0]['USER_RANK_NAME_2'],
        'USER_RANK_NAME_3':organaizations[0]['USER_RANK_NAME_3'],
        'USER_RANK_NAME_4':organaizations[0]['USER_RANK_NAME_4'],
        'USER_RANK_NAME_5':organaizations[0]['USER_RANK_NAME_5'],
        'USER_ID': users[0]['USER_ID'],
        'DEPARTMENT_KEY': users[0]['DEPARTMENT_KEY'],
        'DEPARTMENT_NAME': users[0]['DEPARTMENT_NAME'],
        'USER_NAME': users[0]['USER_NAME'],
        'USER_NAME_FURIGANA': users[0]['USER_NAME_FURIGANA'],
        'USER_RANK':users[0]['USER_RANK'],
        'POSITION_NAME':users[0]['POSITION_NAME'],
        'USER_AVATER':users[0]['USER_AVATER'],
        'START_WORKING_AT':users[0]['START_WORKING_AT'],
        'EXPIRATION':users[0]['EXPIRATION'],
        'HAS_USER_GRADE':has_user_grade,
        'SESSION_ID': session_id 
    }]

  return data

#******************************************************************************
# * 関数名 | get_myself_comments_facade(user_id, send_time_from, send_time_to, search_kind) 
# * 概要   | ログインユーザのプラスの氣取得処理窓口
# * 引数   | user_id：ユーザID、send_time_from：日時From、send_time_to：日時To
# * 戻り値 | 条件に一致したログインユーザのプラスの氣
# * 詳細   | ログイン情報をもとにプラスの氣情報を取得して返却 
# ******************************************************************************
def get_myself_comments_facade(user_id, send_time_from, send_time_to, search_kind):
  data = []
  new_data = []

  #プラスの氣情報取得
  data = EncouragementDataAccess.get_myself_comments(user_id, send_time_from, send_time_to)
  # プラスの氣送信時刻の「降順」でソート  
  data.sort(key=lambda x: x['SEND_TIME'], reverse=True)
  
  # 検索条件によるデータ抽出(MAX2000件)
  suffix = 0
  for row in data:
    if suffix < CommonUtil.PURASUNOKI_MAX_NUM:
      if search_kind == CommonUtil.PURASUNOKI_SEARCH_RECV :
        #受信一覧処理
         if row["TO_USER_ID"] == user_id :
            new_data.append(row)
            suffix+=1
      elif search_kind == CommonUtil.PURASUNOKI_SEARCH_SEND :
        #送信一覧処理(返信フラグがOFF)
        if row["REPLY_FLG"] == CommonUtil.REPLY_FLG_OFF:
          if row["SEND_USER_ID"] == user_id :
            new_data.append(row)
            suffix+=1
      else:
        # 返信一覧(返信フラグがON)
        if row["REPLY_FLG"] == CommonUtil.REPLY_FLG_ON:
          if row["SEND_USER_ID"] == user_id :
              new_data.append(row)
              suffix+=1
    else:
      break
  
  # プラスの氣送信時刻の「昇順」でソート
  # new_data.sort(key=lambda x: x['SEND_TIME'])

  return new_data

#******************************************************************************
# * 関数名 | get_comments_facade(organization_key, send_time_from, send_time_to) 
# * 概要   | ログインユーザが所属する組織のプラスの氣取得処理窓口
# * 引数   | organization_key：組織キー、send_time_from：日時From、send_time_to：日時To
# * 戻り値 | 条件に一致したログインユーザが所属する組織のプラスの氣
# * 詳細   | 組織キーをもとにプラスの氣情報を取得して返却 
# ******************************************************************************
def get_comments_facade(organization_key, send_time_from, send_time_to, search_kind, search_key):
  data = []
  new_data = []
  #プラスの氣情報取得
  data = EncouragementDataAccess.get_comments(organization_key, send_time_from, send_time_to)
  search_key_decode = urllib.parse.unquote(search_key)

  # プラスの氣送信時刻の「降順」でソート  
  data.sort(key=lambda x: x['SEND_TIME'], reverse=True)

  # 検索条件によるデータ抽出(MAX200件)
  suffix = 0
  for row in data:
    if suffix < CommonUtil.PURASUNOKI_MYSELF_MAX_NUM:
      reply_flg = False
      if "REPLY_FLG" in row:
        if row["REPLY_FLG"] == CommonUtil.REPLY_FLG_ON:
          reply_flg = True
      
      if not reply_flg:
        # 送受信一覧
        if search_key != CommonUtil.EMPTY_STRING:
          if search_kind == CommonUtil.PURASUNOKI_SEARCH_RECV :
            if row["TO_USER_NAME"].find(search_key_decode) != -1:
              new_data.append(row)
              suffix+=1
          elif search_kind == CommonUtil.PURASUNOKI_SEARCH_SEND :
            if row["SEND_USER_NAME"].find(search_key_decode) != -1:
              new_data.append(row)
              suffix+=1
          else :
            if row["TO_USER_NAME"].find(search_key_decode) != -1:
              new_data.append(row)
              suffix+=1
            elif row["SEND_USER_NAME"].find(search_key_decode) != -1:
              new_data.append(row)
              suffix+=1
        else:
          new_data.append(row)
          suffix+=1
      else:
        # 返信一覧
        if search_kind == CommonUtil.PURASUNOKI_SEARCH_REPLY:
          if search_key != CommonUtil.EMPTY_STRING:
            if row["SEND_USER_NAME"].find(search_key_decode) != -1:
              new_data.append(row)
              suffix+=1
          else:
            new_data.append(row)
            suffix+=1
    else:
      break
  
  # プラスの氣送信時刻の「昇順」でソート
  # new_data.sort(key=lambda x: x['SEND_TIME'])

  return new_data

#******************************************************************************
# * 関数名 | entry_send_comment_facade(encouragements_dto)
# * 概要   | プラスの氣送信処理窓口
# * 引数   | encouragements_dto：プラスの氣送信情報
# * 戻り値 | なし
# * 詳細   | プラスの氣送信情報を登録する制御 
# ******************************************************************************
def entry_send_comment_facade(encouragements_dto):
  #プラスの氣情報登録
  EncouragementDataAccess.entry_send_comment(encouragements_dto)
  
  return

#******************************************************************************
# * 関数名 | delete_send_comment_facade(send_key)
# * 概要   | プラスの氣削除処理窓口
# * 引数   | send_key：送信キー
# * 戻り値 | なし
# * 詳細   | プラスの氣送信情報を削除する制御 
# ******************************************************************************
def delete_send_comment_facade(send_key):
  #プラスの氣情報登録
  EncouragementDataAccess.delete_send_comment(send_key)
  
  return

#******************************************************************************
# * 関数名 | get_recieve_ranking_facade(organization_key, send_time_from, send_time_to) 
# * 概要   | ログインユーザが所属する組織のプラスの氣受信ランキングを取得
# * 引数   | organization_key：組織キー、send_time_from：日時From、send_time_to：日時To
# * 戻り値 | 条件に一致したログインユーザが所属する組織のプラスの氣受信トップランキング
# * 詳細   | 組織キーをもとにプラスの氣受信ランキング情報を取得して返却 
# ******************************************************************************
def get_recieve_ranking_facade(organization_key, send_time_from, send_time_to):
  data = []
  sort_data = []
  rank_data = []
  # プラスの氣情報取得
  data = EncouragementDataAccess.get_comments(organization_key, send_time_from, send_time_to)
  # プラスの氣送信時刻の「降順」でソート  
  data.sort(key=lambda x: x['SEND_TIME'], reverse=True)
 
  for row in data:
    if row["REPLY_FLG"] == CommonUtil.REPLY_FLG_OFF:
      if row["TO_USER_NAME"] :
        if len(sort_data) == 0 :
          sort_data_first = {
            'USER_ID': row['TO_USER_ID'],
            'USER_AVATER': CommonUtil.S3_END_POINT + CommonUtil.AVATER_DIRECTORY + row['TO_USER_AVATER'],
            'USER_NAME': row['TO_USER_NAME'],
            'USER_NAME_FURIGANA': row['TO_USER_NAME_FURIGANA'],
            'USER_POSITION': row['TO_USER_POSITION'],
            'RECEIVE_COUNT': 1,
            'RECEIVE_RANKING': 0
          }
          sort_data.append(sort_data_first)
        else :
          exists_rank_num = 0
          exists_flg = False
          sort_cnt = 0
          for sort_row in sort_data:
            if row['TO_USER_ID'] == sort_row['USER_ID'] :
              exists_rank_num = sort_cnt
              exists_flg = True
              break
            else :
              sort_cnt += 1
          
          if exists_flg == False :
            sort_data_next = {
              'USER_ID': row['TO_USER_ID'],
              'USER_AVATER': CommonUtil.S3_END_POINT + CommonUtil.AVATER_DIRECTORY + row['TO_USER_AVATER'],
              'USER_NAME': row['TO_USER_NAME'],
              'USER_NAME_FURIGANA': row['TO_USER_NAME_FURIGANA'],
              'USER_POSITION': row['TO_USER_POSITION'],
              'RECEIVE_COUNT': 1,
              'RECEIVE_RANKING': 0
            }
            sort_data.append(sort_data_next)
          else :
            recv_cnt_int = sort_data[exists_rank_num]['RECEIVE_COUNT'] + 1
            sort_data[exists_rank_num]['RECEIVE_COUNT'] = recv_cnt_int
  
  if len(sort_data) > 0:
    # フリガナのソート(昇順)
    sort_data.sort(key=lambda x: x['USER_NAME_FURIGANA'], reverse=False)

    # 順位のソート（降順）
    sort_data.sort(key=lambda x: x['RECEIVE_COUNT'], reverse=True)

    # 順位
    rank_num = 1
    sort_data[0]['RECEIVE_RANKING'] = 1
    rank_data.append(sort_data[0])
    for i in range(1, len(sort_data)):
      if sort_data[i]['RECEIVE_COUNT'] != sort_data[i - 1]['RECEIVE_COUNT'] :
          rank_num = rank_num + 1
      
      sort_data[i]['RECEIVE_RANKING'] = rank_num
      rank_data.append(sort_data[i])
  
  return rank_data

#******************************************************************************
# * 関数名 | get_send_ranking_facade(organization_key, send_time_from, send_time_to) 
# * 概要   | ログインユーザが所属する組織のプラスの氣送信ランキングを取得
# * 引数   | organization_key：組織キー、send_time_from：日時From、send_time_to：日時To
# * 戻り値 | 条件に一致したログインユーザが所属する組織のプラスの氣送信トップランキング
# * 詳細   | 組織キーをもとにプラスの氣送信ランキング情報を取得して返却 
# ******************************************************************************
def get_send_ranking_facade(organization_key, send_time_from, send_time_to):
  data = []
  sort_data = []
  rank_data = []
  #プラスの氣情報取得
  data = EncouragementDataAccess.get_comments(organization_key, send_time_from, send_time_to)

  # プラスの氣送信時刻の「降順」でソート  
  data.sort(key=lambda x: x['SEND_TIME'], reverse=True)

  for row in data:
    if row["REPLY_FLG"] == CommonUtil.REPLY_FLG_OFF:
      if row["SEND_USER_NAME"] :
        if len(sort_data) == 0 :
          sort_data_first = {
            'USER_ID': row['SEND_USER_ID'],
            'USER_AVATER': CommonUtil.S3_END_POINT + CommonUtil.AVATER_DIRECTORY + row['SEND_USER_AVATER'],
            'USER_NAME': row['SEND_USER_NAME'],
            'USER_NAME_FURIGANA': row['SEND_USER_NAME_FURIGANA'],
            'USER_POSITION': row['SEND_USER_POSITION'],
            'SEND_COUNT': 1,
            'SEND_RANKING': 0
          }
          sort_data.append(sort_data_first)
        else :
          exists_rank_num = 0
          exists_flg = False
          sort_cnt = 0
          for sort_row in sort_data:
            if row['SEND_USER_ID'] == sort_row['USER_ID'] :
              exists_rank_num = sort_cnt
              exists_flg = True
              break
            else :
              sort_cnt += 1
          
          if exists_flg == False :
            sort_data_next = {
              'USER_ID': row['SEND_USER_ID'],
              'USER_AVATER': CommonUtil.S3_END_POINT + CommonUtil.AVATER_DIRECTORY + row['SEND_USER_AVATER'],
              'USER_NAME': row['SEND_USER_NAME'],
              'USER_NAME_FURIGANA': row['SEND_USER_NAME_FURIGANA'],
              'USER_POSITION': row['SEND_USER_POSITION'],
              'SEND_COUNT': 1,
              'SEND_RANKING': 0 
            }
            sort_data.append(sort_data_next)
          else :
            #send_cnt_str = sort_data[exists_rank_num]['SEND_COUNT']
            send_cnt_int = sort_data[exists_rank_num]['SEND_COUNT'] + 1
            sort_data[exists_rank_num]['SEND_COUNT'] = send_cnt_int
  if len(sort_data) > 0:
    # フリガナのソート(昇順)
    sort_data.sort(key=lambda x: x['USER_NAME_FURIGANA'], reverse=False)

    # 順位のソート（降順）
    sort_data.sort(key=lambda x: x['SEND_COUNT'], reverse=True)

    # 順位
    rank_num = 1
    sort_data[0]['SEND_RANKING'] = 1
    rank_data.append(sort_data[0])
    for i in range(1, len(sort_data)):
      if sort_data[i]['SEND_COUNT'] != sort_data[i - 1]['SEND_COUNT'] :
          rank_num = rank_num + 1
      
      sort_data[i]['SEND_RANKING'] = rank_num
      rank_data.append(sort_data[i])
  
  return rank_data

#******************************************************************************
# * 関数名 | get_comment_search_num_facade(organization_key, send_time_from, send_time_to) 
# * 概要   | ログインユーザが所属する組織のプラスの氣の検索件数を取得
# * 引数   | organization_key：組織キー、send_time_from：日時From、send_time_to：日時To
# * 戻り値 | 条件に一致したログインユーザが所属する組織のプラスの氣検索件数
# * 詳細   | 組織キーをもとにプラスの氣検索件数を取得して返却 
# ******************************************************************************
def get_comment_search_num_facade(organization_key, send_time_from, send_time_to):
  data = []
  search_num_array = []
  # プラスの氣情報取得
  data = EncouragementDataAccess.get_comments(organization_key, send_time_from, send_time_to)
  search_num_array = {'SEARCH_NUM': len(data) }
  
  return search_num_array

#******************************************************************************
# * 関数名 | entry_send_nice_facade(nice_dto)
# * 概要   | いいね送信処理窓口
# * 引数   | nice_dto：いいね送信情報
# * 戻り値 | 送信キーに紐づくプラスの氣情報＋いいね情報
# * 詳細   | いいね送信情報を登録する制御 
# ******************************************************************************
def entry_send_nice_facade(nice_dto):
  #返却情報
  data = []
  
  #いいね情報登録
  NiceDataAccess.entry_send_nice(nice_dto)

  #送信キーに紐づくいいね情報取得
  nice_data = []
  nice_data = NiceDataAccess.get_primary_nice(nice_dto[0]['SEND_KEY'])
  count_nice = len(nice_data)

  #送信キーに紐づくプラスの氣情報取得
  data_encourgement = []
  data_encourgement = EncouragementDataAccess.edit_comment_nice_count(nice_dto[0]['SEND_KEY'], count_nice) 
  count_encourgement = len(data_encourgement)

  if count_nice > 0 and count_encourgement > 0:
    #プラスの氣情報を取得できた場合、返却情報作成
    data = [{
        'SEND_KEY': data_encourgement[0]['SEND_KEY'],
        'SEND_TIME': data_encourgement[0]['SEND_TIME'],
        'ORGANIZATION_KEY': data_encourgement[0]['ORGANIZATION_KEY'],
        'SEND_USER_ID': data_encourgement[0]['SEND_USER_ID'],
        'SEND_USER_NAME': data_encourgement[0]['SEND_USER_NAME'],
        'SEND_USER_NAME_FURIGANA': data_encourgement[0]['SEND_USER_NAME_FURIGANA'],
        'SEND_USER_POSITION': data_encourgement[0]['SEND_USER_POSITION'],
        'SEND_USER_AVATER': data_encourgement[0]['SEND_USER_AVATER'],
        'SEND_START_WORKING_AT': data_encourgement[0]['SEND_START_WORKING_AT'],
        'TO_USER_ID': data_encourgement[0]['TO_USER_ID'],
        'TO_USER_NAME': data_encourgement[0]['TO_USER_NAME'],
        'TO_USER_NAME_FURIGANA': data_encourgement[0]['TO_USER_NAME_FURIGANA'],
        'TO_USER_POSITION': data_encourgement[0]['TO_USER_POSITION'],
        'TO_USER_AVATER': data_encourgement[0]['TO_USER_AVATER'],
        'TO_START_WORKING_AT': data_encourgement[0]['TO_START_WORKING_AT'],
        'SEND_COMMENT': data_encourgement[0]['SEND_COMMENT'],
        'NICE_COUNT': count_nice,
        'SHOW_TITLE': data_encourgement[0]['SHOW_TITLE'],
        'SHOW_SUBTITLE': data_encourgement[0]['SHOW_SUBTITLE'],
        'SHOW_SEND_TIME': data_encourgement[0]['SHOW_SEND_TIME'],
        'NICE_LIST': nice_data     
    }]

  return data

#******************************************************************************
# * 関数名 | password_change_facade(user_id, password)
# * 概要   | パスワード変更窓口
# * 引数   | user_id：ユーザID、password: パスワード
# * 戻り値 | なし
# * 詳細   | パスワードを変更する制御 
# ******************************************************************************
def password_change_facade(user_id, password):
  #パスワード更新
  UserDataAccess.password_change(user_id, password)
  
  return

#******************************************************************************
# * 関数名 | get_nice_facade(send_key) 
# * 概要   | プラスの氣送信キーに紐づくいいね取得処理窓口
# * 引数   | send_key：送信キー
# * 戻り値 | 条件に一致したいいね情報
# * 詳細   | プラスの氣送信キーをもとにいいね情報を取得して返却 
# ******************************************************************************
def get_nice_facade(send_key):
  data = []
  #いいね情報取得
  data = NiceDataAccess.get_primary_nice(send_key)
  
  return data

#******************************************************************************
# * 関数名 | entry_thubnail_facade(avater_name, avater_image)
# * 概要   | ユーザのサムネイル登録処理窓口
# * 引数   | avater_name：サムネイルファイル名、avater_image：サムネイルイメージ(Base64文字列)
# * 戻り値 | なし
# * 詳細   | ユーザのサムネイルをS3に登録する制御
# ******************************************************************************
def entry_thubnail_facade(avater_name, avater_image):

  #サムネイル登録処理
  S3DataAccess.entry_thubnail(avater_name, avater_image)
  
  return

#******************************************************************************
# * 関数名 | get_members_facade(user_id, organization_key) 
# * 概要   | プラスの氣送信メンバー取得処理窓口
# * 引数   | user_id：ユーザID、organization_key：組織キー
# * 戻り値 | 組織キーに紐づくプラスの氣送信メンバー（ログインユーザを除く）
# * 詳細   | 組織キーをもとに、プラスの氣を送信するメンバーを取得して返却
# ******************************************************************************
def get_members_facade(user_id, organization_key):
  data = []
  #プラスの氣送信メンバー情報取得
  data = UserDataAccess.get_member(organization_key)

  #sysopのデータを削除
  suffix = 0
  for row in data:
    if row["USER_RANK"] == CommonUtil.USER_RANK_SYSOP :
      data.pop(suffix)
    suffix+=1
  
  #ownerのデータを削除
  suffix = 0
  for row in data:
    if row["USER_RANK"] == CommonUtil.USER_RANK_OWNER :
      data.pop(suffix)
    suffix+=1

  #ログインユーザのデータを削除
  suffix = 0
  for row in data:
    if row["USER_ID"] == user_id :
      data.pop(suffix)
    suffix+=1
  
  return data

#******************************************************************************
# * 関数名 | get_manage_members_facade(user_id, organization_key) 
# * 概要   | 管理 スタッフ情報取得処理窓口
# * 引数   | user_id：ユーザID、organization_key：組織キー、userNameSearch：氏名検索キー、departmentSearch：部署検索キー
# * 戻り値 | 組織キーに紐づくユーザ情報
# * 詳細   | 組織キーをもとに、ユーザ情報を取得して返却
# ******************************************************************************
def get_manage_members_facade(user_id, organization_key, userNameSearch, departmentSearch):
  data = []
  new_data = []

  #ユーザ情報取得
  data = UserDataAccess.get_member(organization_key)
  search_key_decode = urllib.parse.unquote(userNameSearch)

  #ownerユーザのデータを削除
  suffix = 0
  for row in data:
    if row["USER_RANK"] == CommonUtil.USER_RANK_OWNER :
      data.pop(suffix)
    suffix+=1

  #sysopユーザのデータを削除
  suffix = 0
  for row in data:
    if row["USER_RANK"] == CommonUtil.USER_RANK_SYSOP :
      data.pop(suffix)
    suffix+=1
  
  # ユーザ名ふりがなの「昇順」でソート  
  data.sort(key=lambda x: x['USER_NAME_FURIGANA'])

  #検索条件によるデータ抽出
  suffix = 0
  for row in data:
    if userNameSearch != CommonUtil.EMPTY_STRING and departmentSearch != CommonUtil.EMPTY_STRING:
      if row["USER_NAME"].find(search_key_decode) != -1 and row["DEPARTMENT_KEY"].find(departmentSearch) != -1:
        new_data.append(row)
        suffix+=1
    elif userNameSearch != CommonUtil.EMPTY_STRING and departmentSearch == CommonUtil.EMPTY_STRING:
      if row["USER_NAME"].find(search_key_decode) != -1:
        new_data.append(row)
        suffix+=1
    elif userNameSearch == CommonUtil.EMPTY_STRING and departmentSearch != CommonUtil.EMPTY_STRING:
      if row["DEPARTMENT_KEY"].find(departmentSearch) != -1:
        new_data.append(row)
        suffix+=1
    else:
      new_data.append(row)
      suffix+=1

  return new_data

#******************************************************************************
# * 関数名 | check_manage_member_facade(user_dto)
# * 概要   | 管理 スタッフ情報登録窓口
# * 引数   | user_dto：スタッフ情報
# * 戻り値 | なし
# * 詳細   | スタッフ情報を登録する制御 
# ******************************************************************************
def check_manage_member_facade(login_id, organization_key):
  result = True
  data = []
  #スタッフ情報取得
  data = UserDataAccess.get_member(organization_key)
  for row in data:
    if row["LOGIN_ID"] == login_id :
      result = False
      break
  
  return result

#******************************************************************************
# * 関数名 | entry_manage_member_facade(user_dto)
# * 概要   | 管理 スタッフ情報登録窓口
# * 引数   | user_dto：スタッフ情報
# * 戻り値 | なし
# * 詳細   | スタッフ情報を登録する制御 
# ******************************************************************************
def entry_manage_member_facade(user_dto):
  #スタッフ情報削除
  UserDataAccess.delete_user(user_dto[0]['USER_ID'])
  #スタッフ情報登録
  UserDataAccess.entry_user(user_dto)

  #スタッフイメージ登録
  avater_name = user_dto[0]['USER_ID']
  avater_image = user_dto[0]['USER_AVATER_IMAGE']
  if avater_image != "USE_IMAGE":
    if not avater_image:
      #イメージ情報がない場合、NO_IMAGE画像を登録
      S3DataAccess.copy_noimage_thubnail(avater_name)
    else:
      #イメージ画像を登録 
      S3DataAccess.entry_thubnail(avater_name, avater_image)
  
  return

#******************************************************************************
# * 関数名 | delete_manage_member_facade(user_id)
# * 概要   | 管理 スタッフ情報削除窓口
# * 引数   | user_id：ユーザID
# * 戻り値 | なし
# * 詳細   | スタッフ情報を削除する制御 
# ******************************************************************************
def delete_manage_member_facade(user_id):
  #スタッフ情報削除
  UserDataAccess.delete_user(user_id)  
  #イメージ画像を削除 
  S3DataAccess.delete_thubnail(user_id)

  return

#******************************************************************************
# * 関数名 | get_manage_organization_facade(organization_key) 
# * 概要   | 管理 組織情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく組織情報
# * 詳細   | 組織キーをもとに、組織情報を取得して返却
# ******************************************************************************
def get_manage_organization_facade(organization_key):
  data = []
  #組織情報取得
  data = OrganizationDataAccess.get_organization(organization_key)
  
  return data

#******************************************************************************
# * 関数名 | edit_manage_organization_facade(organization_dto)
# * 概要   | 管理 組織情報更新窓口
# * 引数   | organization_dto：組織情報
# * 戻り値 | なし
# * 詳細   | 組織名を更新する制御 
# ******************************************************************************
def edit_manage_organization_facade(organization_dto):
  #組織情報更新
  OrganizationDataAccess.edit_organization(organization_dto)
  
  return

#******************************************************************************
# * 関数名 | get_manage_department_facade(organization_key) 
# * 概要   | 管理 部署情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく部署情報
# * 詳細   | 組織キーをもとに、部署情報を取得して返却
# ******************************************************************************
def get_manage_department_facade(organization_key):
  data = []
  #部署情報取得
  data = DepartmentDataAccess.get_department(organization_key)

  #表示順序を数値に変更
  for row in data:
    row["SHOW_ORDER"] = int(row["SHOW_ORDER"])
    
  # 部署名フリガナの「昇順」でソート
  data.sort(key=lambda x: x['DEPARTMENT_NAME_FURIGANA'])

  # 表示順序の「昇順」でソート
  data.sort(key=lambda x: x['SHOW_ORDER'])
  
  return data

#******************************************************************************
# * 関数名 | get_manage_department_primary_facade(department_key) 
# * 概要   | 管理 部署情報取得処理窓口
# * 引数   | department_key：部署キー
# * 戻り値 | 部署キーに紐づく部署情報
# * 詳細   | 部署キーをもとに、部署情報を取得して返却
# ******************************************************************************
def get_manage_department_primary_facade(department_key):
  #部署情報取得
  data = DepartmentDataAccess.get_department_partition_key(department_key)
  
  return data

#******************************************************************************
# * 関数名 | entry_manage_position_facade(position_dto)
# * 概要   | 管理 役職情報登録窓口
# * 引数   | department_dto：部署情報
# * 戻り値 | なし
# * 詳細   | 部署情報を登録する制御 
# ******************************************************************************
def entry_manage_department_facade(department_dto):
  #部署情報削除
  DepartmentDataAccess.delete_department(department_dto[0]['DEPARTMENT_KEY'])
  #部署情報登録
  DepartmentDataAccess.entry_department(department_dto)
  
  return

#******************************************************************************
# * 関数名 | delete_manage_department_facade(department_key)
# * 概要   | 管理 部署情報削除窓口
# * 引数   | department_key：部署キー
# * 戻り値 | なし
# * 詳細   | 部署情報を削除する制御 
# ******************************************************************************
def delete_manage_department_facade(department_key):
  #部署情報削除
  DepartmentDataAccess.delete_department(department_key)  

  return

#******************************************************************************
# * 関数名 | get_manage_position_facade(organization_key) 
# * 概要   | 管理 役職情報取得処理窓口
# * 引数   | organization_key：組織キー
# * 戻り値 | 組織キーに紐づく役職情報
# * 詳細   | 組織キーをもとに、役職情報を取得して返却
# ******************************************************************************
def get_manage_position_facade(organization_key):
  data = []
  #役職情報取得
  data = PositionDataAccess.get_position(organization_key)

  #表示順序を数値に変更
  for row in data:
    row["SHOW_ORDER"] = int(row["SHOW_ORDER"])
    
  # 役職名フリガナの「昇順」でソート
  data.sort(key=lambda x: x['POSITION_NAME_FURIGANA'])

  # 表示順序の「昇順」でソート
  data.sort(key=lambda x: x['SHOW_ORDER'])
  
  return data

#******************************************************************************
# * 関数名 | entry_manage_position_facade(position_dto)
# * 概要   | 管理 役職情報登録窓口
# * 引数   | position_dto：役職情報
# * 戻り値 | なし
# * 詳細   | 役職情報を登録する制御 
# ******************************************************************************
def entry_manage_position_facade(position_dto):
  #役職情報削除
  PositionDataAccess.delete_position(position_dto[0]['POSITION_ID'])
  #役職情報登録
  PositionDataAccess.entry_position(position_dto)
  
  return

#******************************************************************************
# * 関数名 | delete_manage_position_facade(position_id)
# * 概要   | 管理 役職情報削除窓口
# * 引数   | position_id：役職ID
# * 戻り値 | なし
# * 詳細   | 役職情報を削除する制御 
# ******************************************************************************
def delete_manage_position_facade(position_id):
  #スタッフ情報削除
  PositionDataAccess.delete_position(position_id)  

  return