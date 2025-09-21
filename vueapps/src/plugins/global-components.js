import Atoms from '@/components/Atoms';

const components = [...Atoms];

function install(Vue) {
  components.forEach((component) => {
    Vue.component(component.name, component);
  });
}

export default { install };
