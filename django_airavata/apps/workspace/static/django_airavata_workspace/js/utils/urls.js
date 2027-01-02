import { utils as apiUtils } from "django-airavata-api";

export default {
  editExperiment(experiment) {
    return apiUtils.URLUtils.portalUrl(
      "/workspace/experiments/" +
      encodeURIComponent(experiment.experimentId) +
      "/edit"
    );
  },
  navigateToEditExperiment(experiment) {
    window.location.assign(this.editExperiment(experiment));
  },
  experimentsList() {
    return apiUtils.URLUtils.portalUrl("/workspace/experiments");
  },
  navigateToExperimentsList() {
    window.location.assign(this.experimentsList());
  },
  viewExperiment(experiment, { launching = false } = {}) {
    return apiUtils.URLUtils.portalUrl(
      "/workspace/experiments/" +
      encodeURIComponent(experiment.experimentId) +
      "/" +
      (launching ? "?launching=true" : "")
    );
  },
  navigateToViewExperiment(experiment, { launching = false } = {}) {
    window.location.assign(
      this.viewExperiment(experiment, { launching: launching })
    );
  },
  createExperiment(appModule) {
    return apiUtils.URLUtils.portalUrl(
      "/workspace/applications/" +
      encodeURIComponent(appModule.appModuleId) +
      "/create_experiment"
    );
  },
  navigateToCreateExperiment(appModule) {
    window.location.assign(this.createExperiment(appModule));
  },
  editProject(project) {
    return apiUtils.URLUtils.portalUrl("/workspace/projects/" + encodeURIComponent(project.projectID) + "/");
  },
  projectsList() {
    return apiUtils.URLUtils.portalUrl("/workspace/projects");
  },
  navigateToProjectsList() {
    window.location.assign(this.projectsList());
  },
  viewGroupResourceProfile(groupResourceProfile) {
    return apiUtils.URLUtils.portalUrl(`/admin/group-resource-profiles/${encodeURIComponent(
      groupResourceProfile.groupResourceProfileId
    )}`);
  },
};
