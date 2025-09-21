<template>
  <v-app>
    <v-navigation-drawer app v-model="drawer" clipped>
      <v-container>
        <v-list-item>
          <v-list-item-content>
            <v-list-item-title class="title grey--text text--darken-2">
              Menu
            </v-list-item-title>
          </v-list-item-content>
        </v-list-item>
        <v-divider></v-divider>
        <v-list nav dense>
          <template v-for="nav_list in nav_lists">
            <v-list-item
              v-if="!nav_list.lists"
              :to="nav_list.link"
              :key="nav_list.name"
              @click="onClickMenuTransition(nav_list.name)"
            >
              <v-list-item-content>
                <v-list-item-title>
                  {{ nav_list.name }}
                </v-list-item-title>
              </v-list-item-content>
            </v-list-item>
            <v-list-group
              v-else
              no-action
              :prepend-icon="nav_list.icon"
              :key="nav_list.name"
              v-model="nav_list.active"
            >
              <template v-slot:activator>
                <v-list-item-content>
                  <v-list-item-title>
                    {{ nav_list.name }}
                  </v-list-item-title>
                </v-list-item-content>
              </template>
              <v-list-item
                v-for="list in nav_list.lists"
                :key="list.name"
                @click="onClickOtherMenuTransition(list.name)"
              >
                <v-list-item-title>
                  {{ list.name }}
                </v-list-item-title>
              </v-list-item>
            </v-list-group>
          </template>
        </v-list>
      </v-container>
    </v-navigation-drawer>
    <v-app-bar color="#008080" dark app>
      <v-app-bar-nav-icon @click="drawer = !drawer"></v-app-bar-nav-icon>
      <v-toolbar-title>{{ organizationName }}</v-toolbar-title>
      <v-spacer></v-spacer>
      <v-btn text>{{ userName }} </v-btn>
    </v-app-bar>

    <v-content>
      <router-view />
    </v-content>

    <Footer />
  </v-app>
</template>

<script>
import config from '../const.js';
import { getSessionStorageItem } from '../common.js';
import Footer from '@/components/Templates/Footer.vue';

export default {
  components: {
    Footer,
  },
  data() {
    return {
      drawer: null,
      // パラメータ取得
      organizationName: '',
      userName: '',
      positionName: '',

      nav_lists: [
        { name: config.MENU_OWNER_SOSHIKI },
        { name: config.MENU_OWNER_BULK_ENTRY },
        { name: config.MENU_OWNER_LOGIN_INFO },
        {
          name: 'Other Menu',
          lists: [{ name: config.OTHER_MENU_LOGOUT }],
        },
      ],
    };
  },
  created() {
    // sessionStrageからユーザ情報を取得
    let userInfo = getSessionStorageItem();

    this.organizationName = userInfo.ORGANIZATION_NAME;
    this.userName = userInfo.USER_NAME;
    this.positionName = userInfo.POSITION_NAME;
    this.userRank = userInfo.USER_RANK;
  },
  methods: {
    onClickMenuTransition(name) {
      if (name == config.MENU_OWNER_SOSHIKI) {
        // 組織管理
        this.$router.push({ name: 'OwnerTop' });
      } else if (name == config.MENU_OWNER_BULK_ENTRY) {
        // 一括登録
        this.$router.push({ name: 'BulkEntry' });
      } else if (name == config.MENU_OWNER_LOGIN_INFO) {
        // ログイン情報設定
        this.$router.push({ name: 'LoginInfo' });
      }
    },
    onClickOtherMenuTransition(name) {
      if (name == config.OTHER_MENU_LOGOUT) {
        // ログアウト
        this.$router.push({ path: '/' });
      }
    },
  },
};
</script>
