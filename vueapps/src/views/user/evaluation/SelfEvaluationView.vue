<template>
  <v-container>
    <Breadcrumbs :crumbs="crumbs" />
    <PageHeader>
      <template v-slot:header>自己評価閲覧</template>
      <template v-slot:annotation
        >{{ item.NAME }}さんの一次評価を行います</template
      >
    </PageHeader>

    <TotalTarget :totalTargets="totalTargets" :preview="true" />

    <ActionTarget
      :actionTargets="actionTargets"
      :isSelf="true"
      :preview="true"
    />

    <ChallengeTarget
      :challengeTargets="challengeTargets"
      :isSelf="true"
      :preview="true"
    />

    <Comment :comment="comment" :preview="true" />
  </v-container>
</template>

<script>
import TotalTarget from '@/components/pages/Evaluations/TotalTarget.vue';
import ActionTarget from '@/components/pages/Evaluations/ActionTarget.vue';
import ChallengeTarget from '@/components/pages/Evaluations/ChallengeTarget.vue';
import Comment from '@/components/pages/Evaluations/Comment.vue';

export default {
  components: {
    TotalTarget,
    ActionTarget,
    ChallengeTarget,
    Comment,
  },

  data() {
    return {
      crumbs: [
        {
          name: '自己評価',
          route: 'FirstEvaluation',
        },
        {
          name: '自己評価閲覧',
          route: 'FirstEvaluationView',
        },
      ],

      loading: false,
      item: {
        NAME: 'テスト',
      },

      totalTargets: [],
      actionTargets: [],
      challengeTargets: [],
      comment: {},
      tab: 0,
    };
  },

  created() {
    this.totalTargets = [
      { TITLE: '人生、夢、目標' },
      { TITLE: '自己啓発目標' },
      { TITLE: '３ヶ月後のありたい姿' },
    ];

    this.actionTargets = [
      {
        ID: 1,
        BEHAVIOR_ELEMENT: '「意欲・自己成長」に関する項目',
        ACTION_DETAIL: '感謝の気持ちを言葉にしている',
        SELF_EVALUATION: '☆☆',
        YOUR_EVALUATION: '',
      },
    ];

    this.challengeTargets = [
      {
        CHALLENGE_TARGET: '感謝の気持ちを言葉にしている',
        SELF_EVALUATION: '☆☆',
        YOUR_EVALUATION: '',
      },
    ];

    this.comment = { comment: '' };
  },

  methods: {},
};
</script>
