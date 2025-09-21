import boto3
import base64
from chalicelib import CommonUtil

#******************************************************************************
# * 関数名 | entry_thubnail(avater_name, avater_image)
# * 概要   | サムネイル登録関数
# * 引数   | avater_name：サムネイルファイル名、avater_image：サムネイルイメージ(Base64文字列)
# * 戻り値 | なし
# * 詳細   | 引数で渡されたサムネイルイメージをS3バケットに登録 
# ******************************************************************************
def entry_thubnail(avater_name, avater_image) :
  
  s3 = boto3.resource('s3')
  bucket = s3.Bucket(CommonUtil.S3_BUCKET_NAME)
  img = base64.b64decode(avater_image.split(',')[1].encode("UTF-8"))

  key = 'avater/' + avater_name + '.jpg'

  bucket.put_object(
      Body = img,
      Key = key,
      ContentType='image/jpg'
  )

  return

#******************************************************************************
# * 関数名 | copy_noimage_thubnail(avater_name)
# * 概要   | NO_IMAGEサムネイルコピー関数
# * 引数   | avater_name：サムネイルファイル名
# * 戻り値 | なし
# * 詳細   | NO_IMAGE画像をS3から取得し、引数のサムネイルファイル名でNO_IMAGE画像をS3バケットに登録 
# ******************************************************************************
def copy_noimage_thubnail(avater_name) :
  
  s3 = boto3.resource('s3')
  bucket = s3.Bucket(CommonUtil.S3_BUCKET_NAME)

  file_path = 'avater/NO_IMAGE.jpg'
  obj = bucket.Object(file_path)
  response = obj.get()
  no_image = response['Body'].read()
  
  key = 'avater/' + avater_name + '.jpg'

  bucket.put_object(
      Body = no_image,
      Key = key,
      ContentType='image/jpg'
  )

  return

#******************************************************************************
# * 関数名 | delete_thubnail(avater_name)
# * 概要   | サムネイル削除委関数
# * 引数   | avater_name：サムネイルファイル名
# * 戻り値 | なし
# * 詳細   | S3から引数のサムネイルファイル名に該当する画像を削除 
# ******************************************************************************
def delete_thubnail(avater_name) :
  
  s3_client = boto3.client('s3')
  bucket = CommonUtil.S3_BUCKET_NAME
  
  delFilename = 'avater/' + avater_name + '.jpg'
  s3_client.delete_object(Bucket=bucket, Key=delFilename)

  return


