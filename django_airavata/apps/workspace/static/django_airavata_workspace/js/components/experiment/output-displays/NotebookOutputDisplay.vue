<template>
  <iframe :src="url"></iframe>
</template>

<script>
import { models, utils } from "django-airavata-api";
export default {
  name: "notebook-output-display",
  props: {
    experimentOutput: {
      type: models.OutputDataObjectType,
      required: true,
    },
    dataProducts: {
      type: Array,
      required: true,
    },
    experimentId: {
      type: String,
      required: true,
    },
    providerId: {
      type: String,
      required: true,
    },
  },
  data() {
    return {
      rawOutput: null,
    };
  },
  computed: {
    url() {
      return utils.URLUtils.portalUrl(
        "/api/notebook-output?" +
        "experiment-id=" +
        encodeURIComponent(this.experimentId) +
        "&experiment-output-name=" +
        encodeURIComponent(this.experimentOutput.name) +
        "&provider-id=" +
        encodeURIComponent(this.providerId)
      );
    },
  },
};
</script>

<style scoped>
iframe {
  width: 100%;
  height: 400px;
  border: none;
}
</style>
