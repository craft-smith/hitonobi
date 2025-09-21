<template>
  <v-navigation-drawer app :value="drawer" height="100%" color="#FCE8A5">
    <v-container>
      <v-img
        :src="require('@/assets/logo.svg')"
        class="my-3"
        contain
        height="75"
      />
      <v-list-item>
        <v-list-item-content>
          <v-list-item-title class="title grey--text text--darken-2">
            <router-link :to="{ name: 'Top' }"> Menu </router-link>
          </v-list-item-title>
        </v-list-item-content>
      </v-list-item>
      <v-divider></v-divider>

      <v-list nav dense>
        <template v-for="(nav_list, index) in nav_lists">
          <v-list-group no-action :prepend-icon="nav_list.icon" :key="index">
            <template v-slot:activator>
              <v-list-item-content>
                <v-list-item-title>
                  {{ nav_list.name }}
                </v-list-item-title>
              </v-list-item-content>
            </template>

            <template v-if="nav_list.innerLists !== null">
              <v-list-item
                v-for="(innerList, index) in nav_list.innerLists"
                :key="index"
              >
                <router-link :to="{ name: innerList.routingName }">
                  <v-list-item-title :key="index">
                    {{ innerList.name }}
                  </v-list-item-title>
                </router-link>
              </v-list-item>
            </template>
          </v-list-group>
        </template>
      </v-list>
    </v-container>
  </v-navigation-drawer>
</template>

<script>
import {
  SIDE_MENU_OWNER,
  SIDE_MENU_PURASU_TOP,
  SIDE_MENU_PURASU_OTHER,
  SIDE_MENU_JINJI_TOP,
  SIDE_MENU_JINJI_M,
  SIDE_MENU_JINJI_S,
  SIDE_MENU_JINJI_J,
  SIDE_MENU_JINJI_OTHER,
  SIDE_MENU_ALL_TOP,
  SIDE_MENU_ALL_M,
  SIDE_MENU_ALL_S,
  SIDE_MENU_ALL_J,
  SIDE_MENU_ALL_OTHER,
} from '@/utils/constants/navigationItems';
import { getSessionStorageItem } from '@/common.js';
import config from '../../const.js';

export default {
  name: 'Sidebar',

  props: {
    drawer: {
      type: Boolean,
    },
  },

  data() {
    return {
      nav_lists: '',
      expiration: '',
      userRank: '',
    };
  },

  created() {
    let userInfo = getSessionStorageItem();
    if (userInfo) {
      this.expiration = userInfo.ORGANIZATION_EXPIRATION;
      this.userRank = userInfo.USER_RANK;
    }

    // サイドメニュー調整
    if (this.userRank == config.USER_RANK_OWNER) {
      //----- システムオーナー
      this.nav_lists = SIDE_MENU_OWNER;
    } else {
      if (this.expiration == config.EXPIRATION_PURASUNOKI) {
        //---- プラスの氣
        if (
          this.userRank == config.USER_RANK_TOP ||
          this.userRank == config.USER_RANK_SYSOP
        ) {
          // TOP あるいは sysop
          this.nav_lists = SIDE_MENU_PURASU_TOP;
        } else {
          // 上記以外
          this.nav_lists = SIDE_MENU_PURASU_OTHER;
        }
      } else if (this.expiration == config.EXPIRATION_JINJI) {
        //---- 人事考課
        if (
          this.userRank == config.USER_RANK_TOP ||
          this.userRank == config.USER_RANK_SYSOP
        ) {
          // TOP あるいは sysop
          this.nav_lists = SIDE_MENU_JINJI_TOP;
        } else if (this.userRank == config.USER_RANK_M) {
          // M
          this.nav_lists = SIDE_MENU_JINJI_M;
        } else if (this.userRank == config.USER_RANK_S) {
          // S
          this.nav_lists = SIDE_MENU_JINJI_S;
        } else if (this.userRank == config.USER_RANK_J) {
          // J
          this.nav_lists = SIDE_MENU_JINJI_J;
        } else {
          // 上記以外
          this.nav_lists = SIDE_MENU_JINJI_OTHER;
        }
      } else {
        //---- 両方
        if (
          this.userRank == config.USER_RANK_TOP ||
          this.userRank == config.USER_RANK_SYSOP
        ) {
          // TOP あるいは sysop
          this.nav_lists = SIDE_MENU_ALL_TOP;
        } else if (this.userRank == config.USER_RANK_M) {
          // M
          this.nav_lists = SIDE_MENU_ALL_M;
        } else if (this.userRank == config.USER_RANK_S) {
          // S
          this.nav_lists = SIDE_MENU_ALL_S;
        } else if (this.userRank == config.USER_RANK_J) {
          // J
          this.nav_lists = SIDE_MENU_ALL_J;
        } else {
          // 上記以外
          this.nav_lists = SIDE_MENU_ALL_OTHER;
        }
      }
    }
  },

  methods: {},
};
</script>

<style scoped>
.v-application a {
  text-decoration: none !important;
}

.v-navigation-drawer {
  max-height: 100% !important;
  border-bottom: 5px solid #e55513 !important;
}
</style>
