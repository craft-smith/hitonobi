from chalicelib import SessionDataAccess
from chalicelib import GoalUserDataAccess
from chalicelib import GoalContentDataAccess
from chalicelib import GoalChallengeDataAccess
from chalicelib import GoalActionPointDataAccess
from chalicelib import GoalActionTotalDataAccess
from chalicelib import Logger
import datetime
import math

VALID_FLG_ON = '1'
VALID_FLG_OFF = '0'
INIT_DATE_VAL = '99999999'
SCORE_INIT_STR_VAL = '-999999'
ENTRY_EMPTY_STRING = ' '
EMPTY_STRING = 'EMPTY'
GOAL_EMPTY_STRING = '入力なし'

#年度データ作成状態(目標作成前)
PERIOD_STATUS_BEFORE_GOAL = '0'
#年度データ作成状態(目標作成)
PERIOD_STATUS_MAKE_GOAL = '1'
#年度データ作成状態(評価中)
PERIOD_STATUS_EVAL_DURING = '2'
#年度データ作成状態(評価確定)
PERIOD_STATUS_EVAL_COMPLETE = '3'

#目標データ作成状態(実行中)
GORL_DATA_MAKING = '1'
#目標データ作成状態(実行停止)
GORL_DATA_STOP = '9'

#評価状態(評価前)
EVAL_STATUS_BEFORE = '0'
#評価状態(自己評価待ち)
EVAL_STATUS_SELF_WAIT = '1'
#評価状態(自己評価中)
EVAL_STATUS_SELF_DURING = '2'
#評価状態(一次評価待ち)
EVAL_STATUS_FIRST_WAIT = '3'
#評価状態(一次評価中)
EVAL_STATUS_FIRST_DURING = '4'
#評価状態(二次評価待ち)
EVAL_STATUS_SECOND_WAIT = '5'
#評価状態(二次評価中)
EVAL_STATUS_SECOND_DURING = '6'
#評価状態(完了)
EVAL_STATUS_COMPLETE = '7'

#評価データ一括登録関数名
LAMBDA_FUNC_BULK_EMTRY_EVALUATION = "bulk-entry-evaluation",

#要素1
ELEMNT1 = 1,
#要素2
ELEMNT2 = 2,
#要素3
ELEMNT3 = 3,
#要素4
ELEMNT4 = 4,
#要素5
ELEMNT5 = 5,
#要素6
ELEMNT6 = 6,

#ユーザランク
USER_RANK_OWNER = 'owner'
USER_RANK_TOP = 'TOP'
USER_RANK_M = 'M'
USER_RANK_S = 'S'
USER_RANK_J = 'J'
USER_RANK_E = 'E'
USER_RANK_SYSOP = 'sysop'

#ToDo評価区分
TODO_EVAL_KBN_SELF = 'SELF'
TODO_EVAL_KBN_FIRST = 'FIRST'
TODO_EVAL_KBN_SECOND = 'SECOND'


'''******************************************************************************
 * 関数名 | check_session_id(user_id, session_id) 
 * 概要   | セッションIDチェック関数
 * 引数   | user_id : ログインユーザID、session_id：セッションID
 * 戻り値 | true：正常なセッションID、false：異常なセッションID
 * 詳細   | ユーザIDに紐づくセッションセッションIDを比較し、一致しない場合は異常(false)を返却 
 ******************************************************************************'''
def check_session_id(user_id, session_id):
  ret = False
  count = 0

  #セッション情報取得
  session = SessionDataAccess.get_session(user_id)
  count = len(session)

  if count > 0:
    #セッション情報を取得できた場合、セッションIDを比較
    if session_id == session[0]['SESSION_ID']:
      ret = True
    
  return ret

#******************************************************************************
# * 関数名 | get_evaluation_data(goal_id, user_id) 
# * 概要   | 主キーによる評価情報を取得して返却
# * 引数   | goal_id：目標ID、user_id：ユーザID
# * 戻り値 | 主キーに紐づく評価情報
# * 詳細   | 主キーをもとに、評価情報を取得して返却
# ******************************************************************************
def get_evaluation(goal_id, user_id):
  #評価情報取得
  goal_user_data = GoalUserDataAccess.get_goal_user(goal_id, user_id)
  goal_content_data = GoalContentDataAccess.get_goal_content(goal_id, user_id)
  goal_challenge_data = GoalChallengeDataAccess.get_goal_challenge(goal_id, user_id)
  goal_actionpoint_data = GoalActionPointDataAccess.get_goal_actionpoint(goal_id, user_id)
  goal_actiontotal_data = GoalActionTotalDataAccess.get_goal_actiontotal(goal_id, user_id)
  
  update_date = goal_user_data[0]['UPDATED_AT']
  goal_user_update_date = int(goal_user_data[0]['UPDATED_AT'])
  goal_content_update_date = int(goal_content_data[0]['UPDATED_AT'])
  goal_challenge_update_date = int(goal_challenge_data[0]['UPDATED_AT'])
  goal_actionpoint_update_date = int(goal_actionpoint_data[0]['UPDATED_AT'])
  goal_actiontotal_update_date = int(goal_actiontotal_data[0]['UPDATED_AT'])
  
  if goal_user_update_date < goal_content_update_date :
    update_date = goal_content_data[0]['UPDATED_AT']
  if goal_content_update_date < goal_challenge_update_date :
    update_date = goal_challenge_data[0]['UPDATED_AT']
  if goal_challenge_update_date < goal_actionpoint_update_date :
    update_date = goal_actionpoint_data[0]['UPDATED_AT']
  if goal_actionpoint_update_date < goal_actiontotal_update_date :
    update_date = goal_actiontotal_data[0]['UPDATED_AT']
  
  #評価情報作成
  eval_data =[{
    'GOAL_ID' : goal_id,
    'USER_ID' : user_id,
    'ORGANIZATION_KEY' : goal_user_data[0]['ORGANIZATION_KEY'],
    'PERIOD_ID' : goal_user_data[0]['PERIOD_ID'],
    'PERIOD_NAME' : goal_user_data[0]['PERIOD_NAME'],
    'PERIOD_START_DATE' : goal_user_data[0]['PERIOD_START_DATE'],
    'PERIOD_END_DATE' : goal_user_data[0]['PERIOD_END_DATE'],
    'GOAL_INTERVAL' : goal_user_data[0]['GOAL_INTERVAL'],
    'DEPARTMENT_KEY' : goal_user_data[0]['DEPARTMENT_KEY'],
    'DEPARTMENT_NAME' : goal_user_data[0]['DEPARTMENT_NAME'],
    'USER_RANK' : goal_user_data[0]['USER_RANK'],
    'POSITION_NAME' : goal_user_data[0]['POSITION_NAME'],
    'USER_NAME' : goal_user_data[0]['USER_NAME'],
    'USER_NAME_FURIGANA' : goal_user_data[0]['USER_NAME_FURIGANA'],
    'USER_AVATER' : goal_user_data[0]['USER_AVATER'],
    'GRADE_ID' : goal_user_data[0]['GRADE_ID'],
    'EVAL_STATUS' : goal_user_data[0]['EVAL_STATUS'],
    'EVAL_NUM' : goal_user_data[0]['EVAL_NUM'],
    'EVAL_NO_COMPLETE_SELF' : goal_user_data[0]['EVAL_NO_COMPLETE_SELF'],
    'EVAL_NO_COMPLETE_FIRST' : goal_user_data[0]['EVAL_NO_COMPLETE_FIRST'],
    'EVAL_NO_COMPLETE_SECOND' : goal_user_data[0]['EVAL_NO_COMPLETE_SECOND'],
    'GOAL_EDIT_FLG' : goal_user_data[0]['GOAL_EDIT_FLG'],
    'TOTAL_GOAL_TITLE_1' : goal_user_data[0]['TOTAL_GOAL_TITLE_1'],
    'TOTAL_GOAL_TITLE_2' : goal_user_data[0]['TOTAL_GOAL_TITLE_2'],
    'TOTAL_GOAL_TITLE_3' : goal_user_data[0]['TOTAL_GOAL_TITLE_3'],
    'HUMAN_POWER_TITLE' : goal_user_data[0]['HUMAN_POWER_TITLE'],
    'CHALLENGE_GOAL_TITLE' : goal_user_data[0]['CHALLENGE_GOAL_TITLE'],
    'TOTAL_TARGET_TITLE' : goal_user_data[0]['TOTAL_TARGET_TITLE'],
    'COMMENT_TITLE' : goal_user_data[0]['COMMENT_TITLE'],
    'LAST_CONFIRM_TITLE' : goal_user_data[0]['LAST_CONFIRM_TITLE'],
    'CHALLENGE_GOAL_GUIDE' : goal_user_data[0]['CHALLENGE_GOAL_GUIDE'],
    'TASK_SELF_TITLE_1' : goal_user_data[0]['TASK_SELF_TITLE_1'],
    'TASK_SELF_TITLE_2' : goal_user_data[0]['TASK_SELF_TITLE_2'],
    'TASK_SELF_TITLE_3' : goal_user_data[0]['TASK_SELF_TITLE_3'],
    'TASK_MANAGE_TITLE_1' : goal_user_data[0]['TASK_MANAGE_TITLE_1'],
    'TASK_MANAGE_TITLE_2' : goal_user_data[0]['TASK_MANAGE_TITLE_2'],
    'TASK_MANAGE_TITLE_3' : goal_user_data[0]['TASK_MANAGE_TITLE_3'],
    'HUMAN_POWER_RATE' : goal_user_data[0]['HUMAN_POWER_RATE'],
    'CHALLENGE_GOAL_RATE' : goal_user_data[0]['CHALLENGE_GOAL_RATE'],
    'ACT_EMT_1_ID' : goal_user_data[0]['ACT_EMT_1_ID'],
    'ACT_EMT_1_NAME' : goal_user_data[0]['ACT_EMT_1_NAME'],
    'ACT_EMT_1_CONTENT1' : goal_user_data[0]['ACT_EMT_1_CONTENT1'],
    'ACT_EMT_1_CONTENT2' : goal_user_data[0]['ACT_EMT_1_CONTENT2'],
    'ACT_EMT_1_WEIGHT1' : goal_user_data[0]['ACT_EMT_1_WEIGHT1'],
    'ACT_EMT_1_WEIGHT2' : goal_user_data[0]['ACT_EMT_1_WEIGHT2'],
    'ACT_EMT_2_ID' : goal_user_data[0]['ACT_EMT_2_ID'],
    'ACT_EMT_2_NAME' : goal_user_data[0]['ACT_EMT_2_NAME'],
    'ACT_EMT_2_CONTENT1' : goal_user_data[0]['ACT_EMT_2_CONTENT1'],
    'ACT_EMT_2_CONTENT2' : goal_user_data[0]['ACT_EMT_2_CONTENT2'],
    'ACT_EMT_2_WEIGHT1' : goal_user_data[0]['ACT_EMT_2_WEIGHT1'],
    'ACT_EMT_2_WEIGHT2' : goal_user_data[0]['ACT_EMT_2_WEIGHT2'],
    'ACT_EMT_3_ID' : goal_user_data[0]['ACT_EMT_3_ID'],
    'ACT_EMT_3_NAME' : goal_user_data[0]['ACT_EMT_3_NAME'],
    'ACT_EMT_3_CONTENT1' : goal_user_data[0]['ACT_EMT_3_CONTENT1'],
    'ACT_EMT_3_CONTENT2' : goal_user_data[0]['ACT_EMT_3_CONTENT2'],
    'ACT_EMT_3_WEIGHT1' : goal_user_data[0]['ACT_EMT_3_WEIGHT1'],
    'ACT_EMT_3_WEIGHT2' : goal_user_data[0]['ACT_EMT_3_WEIGHT2'],
    'ACT_EMT_4_ID' : goal_user_data[0]['ACT_EMT_4_ID'],
    'ACT_EMT_4_NAME' : goal_user_data[0]['ACT_EMT_4_NAME'],
    'ACT_EMT_4_CONTENT1' : goal_user_data[0]['ACT_EMT_4_CONTENT1'],
    'ACT_EMT_4_CONTENT2' : goal_user_data[0]['ACT_EMT_4_CONTENT2'],
    'ACT_EMT_4_WEIGHT1' : goal_user_data[0]['ACT_EMT_4_WEIGHT1'],
    'ACT_EMT_4_WEIGHT2' : goal_user_data[0]['ACT_EMT_4_WEIGHT2'],
    'ACT_EMT_5_ID' : goal_user_data[0]['ACT_EMT_5_ID'],
    'ACT_EMT_5_NAME' : goal_user_data[0]['ACT_EMT_5_NAME'],
    'ACT_EMT_5_CONTENT1' : goal_user_data[0]['ACT_EMT_5_CONTENT1'],
    'ACT_EMT_5_CONTENT2' : goal_user_data[0]['ACT_EMT_5_CONTENT2'],
    'ACT_EMT_5_WEIGHT1' : goal_user_data[0]['ACT_EMT_5_WEIGHT1'],
    'ACT_EMT_5_WEIGHT2' : goal_user_data[0]['ACT_EMT_5_WEIGHT2'],
    'ACT_EMT_6_ID' : goal_user_data[0]['ACT_EMT_6_ID'],
    'ACT_EMT_6_NAME' : goal_user_data[0]['ACT_EMT_6_NAME'],
    'ACT_EMT_6_CONTENT1' : goal_user_data[0]['ACT_EMT_6_CONTENT1'],
    'ACT_EMT_6_CONTENT2' : goal_user_data[0]['ACT_EMT_6_CONTENT2'],
    'ACT_EMT_6_WEIGHT1' : goal_user_data[0]['ACT_EMT_6_WEIGHT1'],
    'ACT_EMT_6_WEIGHT2' : goal_user_data[0]['ACT_EMT_6_WEIGHT2'],
    'ACT_EMT_GOAL_VAL' : goal_user_data[0]['ACT_EMT_GOAL_VAL'],
    'CHG_GOAL_1_CONTENT' : goal_user_data[0]['CHG_GOAL_1_CONTENT'],
    'CHG_GOAL_1_GOAL_VAL' : goal_user_data[0]['CHG_GOAL_1_GOAL_VAL'],
    'CHG_GOAL_1_WEIGHT' : goal_user_data[0]['CHG_GOAL_1_WEIGHT'],
    'CHG_GOAL_2_CONTENT' : goal_user_data[0]['CHG_GOAL_2_CONTENT'],
    'CHG_GOAL_2_GOAL_VAL' : goal_user_data[0]['CHG_GOAL_2_GOAL_VAL'],
    'CHG_GOAL_2_WEIGHT' : goal_user_data[0]['CHG_GOAL_2_WEIGHT'],
    'CHG_GOAL_3_CONTENT' : goal_user_data[0]['CHG_GOAL_3_CONTENT'],
    'CHG_GOAL_3_GOAL_VAL' : goal_user_data[0]['CHG_GOAL_3_GOAL_VAL'],
    'CHG_GOAL_3_WEIGHT' : goal_user_data[0]['CHG_GOAL_3_WEIGHT'],
    'CHG_GOAL_4_CONTENT' : goal_user_data[0]['CHG_GOAL_4_CONTENT'],
    'CHG_GOAL_4_GOAL_VAL' : goal_user_data[0]['CHG_GOAL_4_GOAL_VAL'],
    'CHG_GOAL_4_WEIGHT' : goal_user_data[0]['CHG_GOAL_4_WEIGHT'],
    'FIRST_USER_ID' : goal_user_data[0]['FIRST_USER_ID'],
    'FIRST_USER_NAME' : goal_user_data[0]['FIRST_USER_NAME'],
    'SECOND_USER_ID' : goal_user_data[0]['SECOND_USER_ID'],
    'SECOND_USER_NAME' : goal_user_data[0]['SECOND_USER_NAME'],
    'EVAL_MONTH_1' : goal_user_data[0]['EVAL_MONTH_1'],
    'EVAL_MONTH_2' : goal_user_data[0]['EVAL_MONTH_2'],
    'EVAL_MONTH_3' : goal_user_data[0]['EVAL_MONTH_3'],
    'EVAL_MONTH_4' : goal_user_data[0]['EVAL_MONTH_4'],
    'EVAL_MONTH_5' : goal_user_data[0]['EVAL_MONTH_5'],
    'EVAL_MONTH_6' : goal_user_data[0]['EVAL_MONTH_6'],
    'EVAL_MONTH_7' : goal_user_data[0]['EVAL_MONTH_7'],
    'EVAL_MONTH_8' : goal_user_data[0]['EVAL_MONTH_8'],
    'EVAL_MONTH_9' : goal_user_data[0]['EVAL_MONTH_9'],
    'EVAL_MONTH_10' : goal_user_data[0]['EVAL_MONTH_10'],
    'EVAL_MONTH_11' : goal_user_data[0]['EVAL_MONTH_11'],
    'EVAL_MONTH_12' : goal_user_data[0]['EVAL_MONTH_12'],
    'EVAL_COMMENT' : goal_user_data[0]['EVAL_COMMENT'],
    'HUMAN_POWER_SCORE' : goal_user_data[0]['HUMAN_POWER_SCORE'],
    'CHALLENGE_GOAL_SCORE' : goal_user_data[0]['CHALLENGE_GOAL_SCORE'],
    'EVALUATION_SCORE' : goal_user_data[0]['EVALUATION_SCORE'],
    'LAST_INTERVIEW_DATE' : goal_user_data[0]['LAST_INTERVIEW_DATE'],
    'TOTAL_GOAL_1_CONTENT' : goal_content_data[0]['TOTAL_GOAL_1_CONTENT'],
    'TOTAL_GOAL_2_CONTENT' : goal_content_data[0]['TOTAL_GOAL_2_CONTENT'],
    'TOTAL_GOAL_3_CONTENT' : goal_content_data[0]['TOTAL_GOAL_3_CONTENT'],
    'TASK_SELF_1_CONTENT_1' : goal_content_data[0]['TASK_SELF_1_CONTENT_1'],
    'TASK_SELF_1_CONTENT_2' : goal_content_data[0]['TASK_SELF_1_CONTENT_2'],
    'TASK_SELF_1_CONTENT_3' : goal_content_data[0]['TASK_SELF_1_CONTENT_3'],
    'TASK_SELF_1_CONTENT_4' : goal_content_data[0]['TASK_SELF_1_CONTENT_4'],
    'TASK_SELF_1_CONTENT_5' : goal_content_data[0]['TASK_SELF_1_CONTENT_5'],
    'TASK_SELF_1_CONTENT_6' : goal_content_data[0]['TASK_SELF_1_CONTENT_6'],
    'TASK_SELF_1_CONTENT_7' : goal_content_data[0]['TASK_SELF_1_CONTENT_7'],
    'TASK_SELF_1_CONTENT_8' : goal_content_data[0]['TASK_SELF_1_CONTENT_8'],
    'TASK_SELF_1_CONTENT_9' : goal_content_data[0]['TASK_SELF_1_CONTENT_9'],
    'TASK_SELF_1_CONTENT_10' : goal_content_data[0]['TASK_SELF_1_CONTENT_10'],
    'TASK_SELF_1_CONTENT_11' : goal_content_data[0]['TASK_SELF_1_CONTENT_11'],
    'TASK_SELF_1_CONTENT_12' : goal_content_data[0]['TASK_SELF_1_CONTENT_12'],
    'TASK_SELF_2_CONTENT_1' : goal_content_data[0]['TASK_SELF_2_CONTENT_1'],
    'TASK_SELF_2_CONTENT_2' : goal_content_data[0]['TASK_SELF_2_CONTENT_2'],
    'TASK_SELF_2_CONTENT_3' : goal_content_data[0]['TASK_SELF_2_CONTENT_3'],
    'TASK_SELF_2_CONTENT_4' : goal_content_data[0]['TASK_SELF_2_CONTENT_4'],
    'TASK_SELF_2_CONTENT_5' : goal_content_data[0]['TASK_SELF_2_CONTENT_5'],
    'TASK_SELF_2_CONTENT_6' : goal_content_data[0]['TASK_SELF_2_CONTENT_6'],
    'TASK_SELF_2_CONTENT_7' : goal_content_data[0]['TASK_SELF_2_CONTENT_7'],
    'TASK_SELF_2_CONTENT_8' : goal_content_data[0]['TASK_SELF_2_CONTENT_8'],
    'TASK_SELF_2_CONTENT_9' : goal_content_data[0]['TASK_SELF_2_CONTENT_9'],
    'TASK_SELF_2_CONTENT_10' : goal_content_data[0]['TASK_SELF_2_CONTENT_10'],
    'TASK_SELF_2_CONTENT_11' : goal_content_data[0]['TASK_SELF_2_CONTENT_11'],
    'TASK_SELF_2_CONTENT_12' : goal_content_data[0]['TASK_SELF_2_CONTENT_12'],
    'TASK_SELF_3_CONTENT_1' : goal_content_data[0]['TASK_SELF_3_CONTENT_1'],
    'TASK_SELF_3_CONTENT_2' : goal_content_data[0]['TASK_SELF_3_CONTENT_2'],
    'TASK_SELF_3_CONTENT_3' : goal_content_data[0]['TASK_SELF_3_CONTENT_3'],
    'TASK_SELF_3_CONTENT_4' : goal_content_data[0]['TASK_SELF_3_CONTENT_4'],
    'TASK_SELF_3_CONTENT_5' : goal_content_data[0]['TASK_SELF_3_CONTENT_5'],
    'TASK_SELF_3_CONTENT_6' : goal_content_data[0]['TASK_SELF_3_CONTENT_6'],
    'TASK_SELF_3_CONTENT_7' : goal_content_data[0]['TASK_SELF_3_CONTENT_7'],
    'TASK_SELF_3_CONTENT_8' : goal_content_data[0]['TASK_SELF_3_CONTENT_8'],
    'TASK_SELF_3_CONTENT_9' : goal_content_data[0]['TASK_SELF_3_CONTENT_9'],
    'TASK_SELF_3_CONTENT_10' : goal_content_data[0]['TASK_SELF_3_CONTENT_10'],
    'TASK_SELF_3_CONTENT_11' : goal_content_data[0]['TASK_SELF_3_CONTENT_11'],
    'TASK_SELF_3_CONTENT_12' : goal_content_data[0]['TASK_SELF_3_CONTENT_12'],
    'TASK_MANAGE_1_CONTENT_1' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_1'],
    'TASK_MANAGE_1_CONTENT_2' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_2'],
    'TASK_MANAGE_1_CONTENT_3' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_3'],
    'TASK_MANAGE_1_CONTENT_4' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_4'],
    'TASK_MANAGE_1_CONTENT_5' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_5'],
    'TASK_MANAGE_1_CONTENT_6' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_6'],
    'TASK_MANAGE_1_CONTENT_7' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_7'],
    'TASK_MANAGE_1_CONTENT_8' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_8'],
    'TASK_MANAGE_1_CONTENT_9' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_9'],
    'TASK_MANAGE_1_CONTENT_10' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_10'],
    'TASK_MANAGE_1_CONTENT_11' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_11'],
    'TASK_MANAGE_1_CONTENT_12' : goal_content_data[0]['TASK_MANAGE_1_CONTENT_12'],
    'TASK_MANAGE_2_CONTENT_1' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_1'],
    'TASK_MANAGE_2_CONTENT_2' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_2'],
    'TASK_MANAGE_2_CONTENT_3' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_3'],
    'TASK_MANAGE_2_CONTENT_4' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_4'],
    'TASK_MANAGE_2_CONTENT_5' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_5'],
    'TASK_MANAGE_2_CONTENT_6' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_6'],
    'TASK_MANAGE_2_CONTENT_7' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_7'],
    'TASK_MANAGE_2_CONTENT_8' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_8'],
    'TASK_MANAGE_2_CONTENT_9' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_9'],
    'TASK_MANAGE_2_CONTENT_10' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_10'],
    'TASK_MANAGE_2_CONTENT_11' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_11'],
    'TASK_MANAGE_2_CONTENT_12' : goal_content_data[0]['TASK_MANAGE_2_CONTENT_12'],
    'TASK_MANAGE_3_CONTENT_1' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_1'],
    'TASK_MANAGE_3_CONTENT_2' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_2'],
    'TASK_MANAGE_3_CONTENT_3' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_3'],
    'TASK_MANAGE_3_CONTENT_4' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_4'],
    'TASK_MANAGE_3_CONTENT_5' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_5'],
    'TASK_MANAGE_3_CONTENT_6' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_6'],
    'TASK_MANAGE_3_CONTENT_7' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_7'],
    'TASK_MANAGE_3_CONTENT_8' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_8'],
    'TASK_MANAGE_3_CONTENT_9' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_9'],
    'TASK_MANAGE_3_CONTENT_10' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_10'],
    'TASK_MANAGE_3_CONTENT_11' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_11'],
    'TASK_MANAGE_3_CONTENT_12' : goal_content_data[0]['TASK_MANAGE_3_CONTENT_12'],
    'CHG_GOAL_1_SELF_SCORE_1' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_1'],
    'CHG_GOAL_1_SELF_SCORE_2' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_2'],
    'CHG_GOAL_1_SELF_SCORE_3' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_3'],
    'CHG_GOAL_1_SELF_SCORE_4' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_4'],
    'CHG_GOAL_1_SELF_SCORE_5' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_5'],
    'CHG_GOAL_1_SELF_SCORE_6' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_6'],
    'CHG_GOAL_1_SELF_SCORE_7' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_7'],
    'CHG_GOAL_1_SELF_SCORE_8' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_8'],
    'CHG_GOAL_1_SELF_SCORE_9' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_9'],
    'CHG_GOAL_1_SELF_SCORE_10' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_10'],
    'CHG_GOAL_1_SELF_SCORE_11' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_11'],
    'CHG_GOAL_1_SELF_SCORE_12' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_12'],
    'CHG_GOAL_2_SELF_SCORE_1' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_1'],
    'CHG_GOAL_2_SELF_SCORE_2' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_2'],
    'CHG_GOAL_2_SELF_SCORE_3' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_3'],
    'CHG_GOAL_2_SELF_SCORE_4' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_4'],
    'CHG_GOAL_2_SELF_SCORE_5' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_5'],
    'CHG_GOAL_2_SELF_SCORE_6' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_6'],
    'CHG_GOAL_2_SELF_SCORE_7' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_7'],
    'CHG_GOAL_2_SELF_SCORE_8' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_8'],
    'CHG_GOAL_2_SELF_SCORE_9' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_9'],
    'CHG_GOAL_2_SELF_SCORE_10' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_10'],
    'CHG_GOAL_2_SELF_SCORE_11' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_11'],
    'CHG_GOAL_2_SELF_SCORE_12' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_12'],
    'CHG_GOAL_3_SELF_SCORE_1' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_1'],
    'CHG_GOAL_3_SELF_SCORE_2' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_2'],
    'CHG_GOAL_3_SELF_SCORE_3' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_3'],
    'CHG_GOAL_3_SELF_SCORE_4' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_4'],
    'CHG_GOAL_3_SELF_SCORE_5' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_5'],
    'CHG_GOAL_3_SELF_SCORE_6' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_6'],
    'CHG_GOAL_3_SELF_SCORE_7' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_7'],
    'CHG_GOAL_3_SELF_SCORE_8' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_8'],
    'CHG_GOAL_3_SELF_SCORE_9' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_9'],
    'CHG_GOAL_3_SELF_SCORE_10' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_10'],
    'CHG_GOAL_3_SELF_SCORE_11' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_11'],
    'CHG_GOAL_3_SELF_SCORE_12' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_12'],
    'CHG_GOAL_4_SELF_SCORE_1' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_1'],
    'CHG_GOAL_4_SELF_SCORE_2' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_2'],
    'CHG_GOAL_4_SELF_SCORE_3' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_3'],
    'CHG_GOAL_4_SELF_SCORE_4' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_4'],
    'CHG_GOAL_4_SELF_SCORE_5' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_5'],
    'CHG_GOAL_4_SELF_SCORE_6' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_6'],
    'CHG_GOAL_4_SELF_SCORE_7' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_7'],
    'CHG_GOAL_4_SELF_SCORE_8' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_8'],
    'CHG_GOAL_4_SELF_SCORE_9' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_9'],
    'CHG_GOAL_4_SELF_SCORE_10' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_10'],
    'CHG_GOAL_4_SELF_SCORE_11' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_11'],
    'CHG_GOAL_4_SELF_SCORE_12' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_12'],
    'CHG_GOAL_1_FIRST_SCORE_1' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_1'],
    'CHG_GOAL_1_FIRST_SCORE_2' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_2'],
    'CHG_GOAL_1_FIRST_SCORE_3' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_3'],
    'CHG_GOAL_1_FIRST_SCORE_4' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_4'],
    'CHG_GOAL_1_FIRST_SCORE_5' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_5'],
    'CHG_GOAL_1_FIRST_SCORE_6' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_6'],
    'CHG_GOAL_1_FIRST_SCORE_7' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_7'],
    'CHG_GOAL_1_FIRST_SCORE_8' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_8'],
    'CHG_GOAL_1_FIRST_SCORE_9' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_9'],
    'CHG_GOAL_1_FIRST_SCORE_10' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_10'],
    'CHG_GOAL_1_FIRST_SCORE_11' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_11'],
    'CHG_GOAL_1_FIRST_SCORE_12' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_12'],
    'CHG_GOAL_2_FIRST_SCORE_1' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_1'],
    'CHG_GOAL_2_FIRST_SCORE_2' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_2'],
    'CHG_GOAL_2_FIRST_SCORE_3' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_3'],
    'CHG_GOAL_2_FIRST_SCORE_4' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_4'],
    'CHG_GOAL_2_FIRST_SCORE_5' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_5'],
    'CHG_GOAL_2_FIRST_SCORE_6' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_6'],
    'CHG_GOAL_2_FIRST_SCORE_7' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_7'],
    'CHG_GOAL_2_FIRST_SCORE_8' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_8'],
    'CHG_GOAL_2_FIRST_SCORE_9' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_9'],
    'CHG_GOAL_2_FIRST_SCORE_10' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_10'],
    'CHG_GOAL_2_FIRST_SCORE_11' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_11'],
    'CHG_GOAL_2_FIRST_SCORE_12' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_12'],
    'CHG_GOAL_3_FIRST_SCORE_1' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_1'],
    'CHG_GOAL_3_FIRST_SCORE_2' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_2'],
    'CHG_GOAL_3_FIRST_SCORE_3' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_3'],
    'CHG_GOAL_3_FIRST_SCORE_4' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_4'],
    'CHG_GOAL_3_FIRST_SCORE_5' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_5'],
    'CHG_GOAL_3_FIRST_SCORE_6' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_6'],
    'CHG_GOAL_3_FIRST_SCORE_7' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_7'],
    'CHG_GOAL_3_FIRST_SCORE_8' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_8'],
    'CHG_GOAL_3_FIRST_SCORE_9' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_9'],
    'CHG_GOAL_3_FIRST_SCORE_10' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_10'],
    'CHG_GOAL_3_FIRST_SCORE_11' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_11'],
    'CHG_GOAL_3_FIRST_SCORE_12' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_12'],
    'CHG_GOAL_4_FIRST_SCORE_1' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_1'],
    'CHG_GOAL_4_FIRST_SCORE_2' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_2'],
    'CHG_GOAL_4_FIRST_SCORE_3' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_3'],
    'CHG_GOAL_4_FIRST_SCORE_4' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_4'],
    'CHG_GOAL_4_FIRST_SCORE_5' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_5'],
    'CHG_GOAL_4_FIRST_SCORE_6' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_6'],
    'CHG_GOAL_4_FIRST_SCORE_7' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_7'],
    'CHG_GOAL_4_FIRST_SCORE_8' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_8'],
    'CHG_GOAL_4_FIRST_SCORE_9' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_9'],
    'CHG_GOAL_4_FIRST_SCORE_10' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_10'],
    'CHG_GOAL_4_FIRST_SCORE_11' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_11'],
    'CHG_GOAL_4_FIRST_SCORE_12' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_12'],
    'CHG_GOAL_1_SELF_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_1_SELF_SCORE_TOTAL'],
    'CHG_GOAL_2_SELF_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_2_SELF_SCORE_TOTAL'],
    'CHG_GOAL_3_SELF_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_3_SELF_SCORE_TOTAL'],
    'CHG_GOAL_4_SELF_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_4_SELF_SCORE_TOTAL'],
    'CHG_GOAL_1_FIRST_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_1_FIRST_SCORE_TOTAL'],
    'CHG_GOAL_2_FIRST_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_2_FIRST_SCORE_TOTAL'],
    'CHG_GOAL_3_FIRST_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_3_FIRST_SCORE_TOTAL'],
    'CHG_GOAL_4_FIRST_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_4_FIRST_SCORE_TOTAL'],
    'CHG_GOAL_1_SECOND_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_1_SECOND_SCORE_TOTAL'],
    'CHG_GOAL_2_SECOND_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_2_SECOND_SCORE_TOTAL'],
    'CHG_GOAL_3_SECOND_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_3_SECOND_SCORE_TOTAL'],
    'CHG_GOAL_4_SECOND_SCORE_TOTAL' : goal_challenge_data[0]['CHG_GOAL_4_SECOND_SCORE_TOTAL'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_1'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_2'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_3'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_4'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_5'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_6'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_7'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_8'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_9'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_10'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_11'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_12'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_1'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_2'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_3'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_4'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_5'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_6'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_7'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_8'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_9'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_10'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_11'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_12'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_1'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_2'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_3'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_4'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_5'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_6'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_7'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_8'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_9'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_10'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_11'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_12'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_1' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_1'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_2' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_2'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_3' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_3'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_4' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_4'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_5' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_5'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_6' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_6'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_7' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_7'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_8' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_8'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_9' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_9'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_10' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_10'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_11' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_11'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_12' : goal_actionpoint_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_12'],
    'ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_1_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_1_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_2_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_2_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_3_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_3_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_4_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_4_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_5_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_5_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_6_GOAL1_SELF_SCORE_TOTAL'],
    'ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_6_GOAL2_SELF_SCORE_TOTAL'],
    'ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_1_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_1_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_2_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_2_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_3_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_3_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_4_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_4_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_5_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_5_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_6_GOAL1_FIRST_SCORE_TOTAL'],
    'ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL' : goal_actiontotal_data[0]['ACT_EMT_6_GOAL2_FIRST_SCORE_TOTAL'],
    'ACT_EMT_1_GOAL1_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_1_GOAL1_SECOND_SCORE'],
    'ACT_EMT_1_GOAL2_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_1_GOAL2_SECOND_SCORE'],
    'ACT_EMT_2_GOAL1_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_2_GOAL1_SECOND_SCORE'],
    'ACT_EMT_2_GOAL2_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_2_GOAL2_SECOND_SCORE'],
    'ACT_EMT_3_GOAL1_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_3_GOAL1_SECOND_SCORE'],
    'ACT_EMT_3_GOAL2_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_3_GOAL2_SECOND_SCORE'],
    'ACT_EMT_4_GOAL1_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_4_GOAL1_SECOND_SCORE'],
    'ACT_EMT_4_GOAL2_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_4_GOAL2_SECOND_SCORE'],
    'ACT_EMT_5_GOAL1_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_5_GOAL1_SECOND_SCORE'],
    'ACT_EMT_5_GOAL2_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_5_GOAL2_SECOND_SCORE'],
    'ACT_EMT_6_GOAL1_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_6_GOAL1_SECOND_SCORE'],
    'ACT_EMT_6_GOAL2_SECOND_SCORE' : goal_actiontotal_data[0]['ACT_EMT_6_GOAL2_SECOND_SCORE'],
    'UPDATED_AT' : update_date
  }]
  
  return eval_data

#******************************************************************************
# * 関数名 | calc_diff_year(target_ymd, calc_ymd) 
# * 概要   | 引数に設定された日付を差し引きし、差分の年を返却
# * 引数   | target_ymd：対象年月日、calc_ymd：計算に使用する年月日
# * 戻り値 | 差分の年
# * 詳細   | 引数に設定された日付を差し引きし、差分の年(小数切り捨て)を返却
# ******************************************************************************
def calc_diff_year(target_ymd, calc_ymd):
  target_y = int(target_ymd[0:4])
  target_m = int(target_ymd[4:6])
  target_d = int(target_ymd[6:8])
  
  calc_y = int(calc_ymd[0:4])
  calc_m = int(calc_ymd[4:6])
  calc_d = int(calc_ymd[6:8])
  
  #対象年月日のdatetime型を作成
  dt_target = datetime.datetime(target_y, target_m, target_d)
  #計算年月日のdatetime型を作成
  dt_calc = datetime.datetime(calc_y, calc_m, calc_d)
  
  #年の差分計算
  diff_year = dt_target.year - dt_calc.year
  dt_target_new = datetime.datetime(dt_target.year, dt_calc.month, dt_calc.day)
  diff_days = (dt_target - dt_target_new).days
  diff_year = math.floor(diff_year + diff_days/365)

  return diff_year
  