<template>
  <tr>
    <td>{{ parser.id }}</td>
    <td>{{ parser.imageName }}</td>
    <td>{{ parser.executionCommand }}</td>
    <td>
      <a
        class="action-link"
        :href="apiUtils.URLUtils.portalUrl('/dataparsers/edit/' + encodeURIComponent(parser.id) + '/')"
      >
        Edit <i class="fa fa-edit"></i>
      </a>
    </td>
  </tr>
</template>

<script>
import { utils as apiUtils } from "django-airavata-api";
export default {
  name: "parser-list-item",
  data() {
    return {
      apiUtils,
      show: false,
      deleteButtonVariant: "link",
      yesButtonVariant: "danger",
      noButtonVariant: "secondary",
      headerBgVariant: "danger",
      bodyBgVariant: "light",
      headerTextVariant: "light",
      deleting: false,
    };
  },
  props: ["parser"],
  computed: {},
  methods: {},
};
</script>

<style></style>
