import Encouragements from './encouragements';
import Evaluation from './evaluation';
import Sum from './sum';
import Other from './other';

export default [
  {
    name: 'Top',
    path: '/',
    component: () => import('@/views/Index.vue'),
  },

  ...Encouragements,
  ...Evaluation,
  ...Sum,
  ...Other,
];
