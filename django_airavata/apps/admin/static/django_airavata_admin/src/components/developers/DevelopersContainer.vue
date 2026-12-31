<template>
  <div>
    <div class="row">
      <div class="col">
        <h1 class="h4 mb-4">Developer Console</h1>
      </div>
    </div>
    <b-card header="Download a settings_local.py file for local development">
      <b-link :href="utils.URLUtils.portalUrl('/auth/settings-local')">
        <i class="fas fa-download"></i>
        Download
      </b-link>
    </b-card>
  </div>
</template>
<script>
import { utils } from "django-airavata-api";
export default {
  data() {
    return { utils };
  },
};
</script>
