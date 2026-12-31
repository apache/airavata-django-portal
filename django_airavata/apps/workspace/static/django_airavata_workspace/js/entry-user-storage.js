import {components, entry} from "django-airavata-common-ui";
import UserStorageContainer from "./containers/UserStorageContainer.vue";
import UserStoragePathViewer from "./components/storage/UserStoragePathViewer.vue";

import VueRouter from "vue-router";
import { utils as apiUtils } from "django-airavata-api";

const routes = [
  {
    path: "*",
    component: UserStoragePathViewer,
  },
];
const router = new VueRouter({
  mode: "history",
  base: apiUtils.URLUtils.portalUrl("/workspace/storage"),
  routes: routes,
});
entry((Vue) => {
  Vue.use(VueRouter);
  new Vue({
    render(h) {
      return h(components.MainLayout, [h(UserStorageContainer)]);
    },
    router,
  }).$mount("#user-storage");
});
