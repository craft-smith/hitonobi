import axios from 'axios';
import config from '../../const.js';
import { getSessionStorageItem } from '../../common.js';

export default async (to, from, next) => {
  // 認証がある場合はガード通過し次のルートへ通す
  let userInfo = getSessionStorageItem();

  if (userInfo) {
    // sessionの有無を返すAPIにリクエスト
    await axios
      .get(config.CONNECT_URL + '/session/' + userInfo.SESSION_ID)
      .then((res) => {
        // 認証切れの際はAPIで401を返し、画面側ではログイン画面にリダイレクト
        if (res.status === 401) {
          next({ name: 'Login' });
        } else {
          next();
        }
        return;
      })
      // ネットワークエラーの場合もログイン画面にリダイレクト
      .catch((error) => {
        if (error.status === 401) {
          next({ name: 'Login' });
        }
        return;
      });
  } else {
    // ユーザ情報が存在しな場合はログイン画面にリダイレクト
    next({ name: 'Login' });
  }
};
