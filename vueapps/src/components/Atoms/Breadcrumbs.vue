<template>
  <div>
    <v-breadcrumbs :items="[{ name: 'HOME', route: '' }, ...crumbs]">
      <template v-slot:item="{ item }">
        <v-breadcrumbs-item
          v-if="item.name === 'HOME'"
          exact
          :to="{ path: '/' }"
        >
          <v-icon size="28" color="orange darken-2">mdi-home</v-icon>
        </v-breadcrumbs-item>
        <v-breadcrumbs-item v-else exact :to="{ name: item.route }">
          {{ item.name.toUpperCase() }}
        </v-breadcrumbs-item>
      </template>
      <template v-slot:divider>
        <v-icon>mdi-chevron-right</v-icon>
      </template>
    </v-breadcrumbs>
  </div>
</template>

<script>
export default {
  name: 'Breadcrumbs',
  props: {
    crumbs: {
      type: Array,
      default: () => [],
    },
  },
};
</script>
