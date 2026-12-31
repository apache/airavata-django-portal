function getBasePath() {
  const configuredBasePath =
    window.AiravataPortalConfig && window.AiravataPortalConfig.basePath;
  if (!configuredBasePath || configuredBasePath === "/") {
    return "";
  }
  return configuredBasePath.replace(/\/$/, "");
}

function portalUrl(url) {
  if (typeof url !== "string" || !url.startsWith("/") || url.startsWith("//")) {
    return url;
  }

  const basePath = getBasePath();
  if (!basePath || url === basePath || url.startsWith(`${basePath}/`)) {
    return url;
  }
  return `${basePath}${url}`;
}

export default {
  portalUrl,
};
