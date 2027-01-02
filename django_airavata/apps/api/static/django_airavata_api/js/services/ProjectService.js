import Project from "../models/Project";
import PaginationIterator from "../utils/PaginationIterator";
import FetchUtils from "../utils/FetchUtils";
import URLUtils from "../utils/URLUtils";

class ProjectService {
  list(data = {}) {
    if (data && data.results) {
      return Promise.resolve(new PaginationIterator(data, Project));
    } else {
      return fetch(URLUtils.portalUrl("/api/projects/"), {
        credentials: "include",
      })
        .then((response) => response.json())
        .then((json) => new PaginationIterator(json, Project));
    }
  }

  listAll() {
    return fetch(URLUtils.portalUrl("/api/projects/list_all/"), {
      credentials: "include",
    })
      .then((response) => response.json())
      .then((json) => json.map((project) => new Project(project)));
  }

  create(project) {
    return FetchUtils.post("/api/projects/", JSON.stringify(project)).then(
      (result) => new Project(result)
    );
  }

  update() {
    // TODO
  }

  get(projectId, data = null) {
    if (data) {
      return Promise.resolve(new Project(data));
    } else {
      return FetchUtils.get(
        "/api/projects/" + encodeURIComponent(projectId) + "/"
      ).then((result) => new Project(result));
    }
  }
}

// Export as a singleton
export default new ProjectService();
