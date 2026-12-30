const state = {
  base: "",
  proposal: null,
  live: false,
  snapshotUrl: null,
  config: null,
};

const deadZone = {
  xMin: 0.38,
  xMax: 0.62,
  yMin: 0.35,
  yMax: 0.65,
};

const el = (id) => document.getElementById(id);

function log(message, data) {
  const line = `[${new Date().toLocaleTimeString()}] ${message}`;
  const detail = data ? `\n${JSON.stringify(data, null, 2)}` : "";
  el("log").textContent = `${line}${detail}\n\n${el("log").textContent}`.slice(0, 6000);
}

async function api(path, options = {}) {
  const response = await fetch(`${state.base}${path}`, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const contentType = response.headers.get("content-type") || "";
  const body = contentType.includes("application/json") ? await response.json() : await response.blob();
  if (!response.ok) {
    throw new Error(typeof body === "object" && body.detail ? body.detail : response.statusText);
  }
  return body;
}

async function refreshStatus() {
  const [health, config, frame, follow] = await Promise.all([
    api("/health"),
    api("/config"),
    api("/frame/status"),
    api("/follow/status"),
  ]);
  state.live = health.backend === "obsbot" && config.dry_run === false;
  state.config = config;
  el("serviceLine").textContent = health.ok ? "Service online" : "Service degraded";
  el("backend").textContent = health.backend;
  el("dryRun").textContent = String(config.dry_run);
  el("frameState").textContent = frame.is_running ? (frame.has_frame ? "running" : "starting") : "stopped";
  el("restState").textContent = `${config.obsbot_host}:${config.obsbot_rest_port}`;
  renderManualLimits(config);
  renderFollowStatus(follow);
  updateModeBanner(health, config);
  log("status refreshed", { health, config, frame });
}

function renderManualLimits(config) {
  const speedMax = Math.max(config.max_pan_speed, config.max_tilt_speed, config.max_zoom_speed);
  el("manualAngle").max = String(config.max_manual_angle_degrees);
  el("manualSpeed").max = String(speedMax);
  el("angleMax").textContent = `max ${config.max_manual_angle_degrees} deg`;
  el("speedMax").textContent =
    `max pan ${config.max_pan_speed}, tilt ${config.max_tilt_speed}, zoom ${config.max_zoom_speed}`;
}

function renderFollowStatus(follow) {
  const appearance = follow.appearance_score == null
    ? ""
    : ` · match ${Math.round(follow.appearance_score * 100)}%`;
  el("followState").textContent = follow.is_active
    ? `tracking ${follow.target || "target"} · ${follow.frames_tracked} frames · ${follow.elapsed_seconds}/${follow.max_duration_seconds}s · ${follow.corrections}/${follow.max_corrections} corrections${appearance}`
    : follow.last_error || follow.last_action || "follow inactive";
}

async function refreshFollowStatus() {
  const follow = await api("/follow/status");
  renderFollowStatus(follow);
  if (follow.is_active && follow.bounding_box) {
    await refreshFollowSnapshot(follow);
  } else {
    el("targetBox").hidden = true;
    el("deadZone").hidden = true;
  }
}

async function refreshFollowSnapshot(follow) {
  const response = await fetch(`/frame/snapshot?t=${Date.now()}`);
  if (!response.ok) return;
  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const image = el("snapshotImage");
  image.onload = () => {
    if (state.snapshotUrl) URL.revokeObjectURL(state.snapshotUrl);
    state.snapshotUrl = url;
    image.parentElement.classList.add("has-image");
    positionDeadZone();
    positionTargetBox(follow.bounding_box, follow.target);
  };
  image.src = url;
}

function renderedImageMetrics() {
  const image = el("snapshotImage");
  const viewport = image.parentElement;
  if (!image.naturalWidth || !image.naturalHeight) return null;

  const containerWidth = viewport.clientWidth;
  const containerHeight = viewport.clientHeight;
  const scale = Math.min(
    containerWidth / image.naturalWidth,
    containerHeight / image.naturalHeight
  );
  const renderedWidth = image.naturalWidth * scale;
  const renderedHeight = image.naturalHeight * scale;
  const offsetX = (containerWidth - renderedWidth) / 2;
  const offsetY = (containerHeight - renderedHeight) / 2;
  return { offsetX, offsetY, renderedWidth, renderedHeight };
}

function positionDeadZone() {
  const metrics = renderedImageMetrics();
  if (!metrics) return;
  const zone = el("deadZone");
  zone.style.left = `${metrics.offsetX + deadZone.xMin * metrics.renderedWidth}px`;
  zone.style.top = `${metrics.offsetY + deadZone.yMin * metrics.renderedHeight}px`;
  zone.style.width = `${(deadZone.xMax - deadZone.xMin) * metrics.renderedWidth}px`;
  zone.style.height = `${(deadZone.yMax - deadZone.yMin) * metrics.renderedHeight}px`;
  zone.hidden = false;
}

function positionTargetBox(box, label) {
  const metrics = renderedImageMetrics();
  if (!metrics) return;
  const targetBox = el("targetBox");
  targetBox.style.left = `${metrics.offsetX + box.x * metrics.renderedWidth}px`;
  targetBox.style.top = `${metrics.offsetY + box.y * metrics.renderedHeight}px`;
  targetBox.style.width = `${box.width * metrics.renderedWidth}px`;
  targetBox.style.height = `${box.height * metrics.renderedHeight}px`;
  el("targetLabel").textContent = label || "target";
  targetBox.hidden = false;
}

function updateModeBanner(health, config) {
  const banner = el("modeBanner");
  banner.classList.remove("safe", "rest-live", "live");
  if (health.backend === "obsbot" && config.dry_run === false) {
    banner.textContent = "LIVE OBSBOT: PTZ and preset REST can affect hardware";
    banner.classList.add("live");
    return;
  }
  if (String(config.obsbot_host).length > 0) {
    banner.textContent = "SAFE PTZ: preset REST still writes to camera";
    banner.classList.add("rest-live");
    return;
  }
  banner.textContent = "SAFE / MOCK";
  banner.classList.add("safe");
}

async function sendCommand(command) {
  const result = await api("/command", {
    method: "POST",
    body: JSON.stringify({ command }),
  });
  log(`command: ${command}`, result);
  await refreshStatus();
}

async function sendManualMove(direction) {
  const angleDegrees = Number(el("manualAngle").value);
  const speed = Number(el("manualSpeed").value);
  const result = await api("/ptz/manual", {
    method: "POST",
    body: JSON.stringify({
      direction,
      angle_degrees: angleDegrees,
      speed,
    }),
  });
  log(`manual ptz: ${direction}`, result);
  await refreshStatus();
}

async function resetPtz() {
  if (state.live) {
    const confirmed = window.confirm(
      "PTZ-Nullstellung ausfuehren?\n\nDie Kamera faehrt ihre echte Reset-/Neutralposition an."
    );
    if (!confirmed) return;
  }
  const result = await api("/ptz/reset", { method: "POST" });
  log("ptz reset", result);
  await refreshStatus();
}

async function sendDirector(command) {
  clearProposal();
  const result = await api("/director/command", {
    method: "POST",
    body: JSON.stringify({ command }),
  });
  el("directorResult").textContent = JSON.stringify(result, null, 2);
  showProposal(result.proposal);
  log(`director: ${command}`, result);
  await refreshStatus();
}

function showProposal(proposal) {
  if (!proposal) {
    clearProposal();
    return;
  }
  state.proposal = proposal;
  const move = proposal.move;
  el("proposalSummary").textContent =
    `pan ${move.pan}, tilt ${move.tilt}, zoom ${move.zoom}, ${move.duration_ms} ms`;
  el("proposalActions").hidden = false;
}

function clearProposal() {
  state.proposal = null;
  el("proposalActions").hidden = true;
}

async function confirmProposal() {
  const proposal = state.proposal;
  if (!proposal) return;
  const move = proposal.move;
  const confirmed = window.confirm(
    `Execute camera move?\n\npan ${move.pan}, tilt ${move.tilt}, zoom ${move.zoom}, ${move.duration_ms} ms\n\nThis can move connected hardware.`
  );
  if (!confirmed) return;

  const result = await api(`/director/proposals/${proposal.id}/confirm`, { method: "POST" });
  clearProposal();
  el("directorResult").textContent = JSON.stringify(result, null, 2);
  log("director proposal executed", result);
  await refreshStatus();
}

async function cancelProposal() {
  const proposal = state.proposal;
  if (!proposal) return;
  const result = await api(`/director/proposals/${proposal.id}/cancel`, { method: "POST" });
  clearProposal();
  log("director proposal discarded", result);
}

async function startFollow() {
  const command = el("directorInput").value.trim() || "Folge der Person";
  const maxDurationSeconds = Number(el("followDuration").value);
  const maxCorrections = Number(el("followCorrections").value);
  let confirmLive = false;
  if (state.live) {
    confirmLive = window.confirm(
      "Start live follow mode?\n\nThe camera may move automatically in short, safety-limited steps until Stop is pressed."
    );
    if (!confirmLive) return;
  }
  const result = await api("/follow/start", {
    method: "POST",
    body: JSON.stringify({
      command,
      confirm_live: confirmLive,
      max_duration_seconds: maxDurationSeconds,
      max_corrections: maxCorrections,
    }),
  });
  log("follow started", result);
  await refreshStatus();
}

async function stopFollow() {
  const result = await api("/follow/stop", { method: "POST" });
  log("follow stopped", result);
  await refreshStatus();
}

async function loadSnapshot() {
  const response = await fetch("/frame/snapshot");
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "No snapshot available");
  }
  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const image = el("snapshotImage");
  if (state.snapshotUrl) URL.revokeObjectURL(state.snapshotUrl);
  state.snapshotUrl = url;
  image.src = url;
  image.parentElement.classList.add("has-image");
  positionDeadZone();
  log("snapshot loaded");
}

window.addEventListener("resize", () => {
  if (!el("deadZone").hidden) {
    positionDeadZone();
  }
});

async function loadPresets() {
  const result = await api("/presets");
  const container = el("presetList");
  container.innerHTML = "";
  if (!result.presets.length) {
    container.innerHTML = "<span>No presets found</span>";
    log("presets loaded", result);
    return;
  }
  result.presets.forEach((preset) => {
    const row = document.createElement("div");
    row.className = "preset-item";
    const label = document.createElement("div");
    const title = document.createElement("strong");
    title.textContent = preset.name || `Preset ${preset.id}`;
    const meta = document.createElement("small");
    meta.textContent = `id ${preset.id}`;
    label.append(title, meta);

    const button = document.createElement("button");
    button.type = "button";
    button.textContent = "Call";
    button.addEventListener("click", () => {
      callPreset(preset.id).catch((error) => log("preset call failed", { error: error.message }));
    });
    row.append(label, button);
    container.append(row);
  });
  log("presets loaded", result);
}

async function callPreset(id) {
  const result = await api(`/presets/${id}/call`, { method: "POST" });
  log(`preset call: ${id}`, result);
  await refreshStatus();
}

async function savePreset(id, name) {
  const confirmed = window.confirm(
    `Save current camera position as preset ${id} (${name})?\n\nThis writes to the OBSBOT camera via REST.`
  );
  if (!confirmed) {
    log("preset save cancelled", { id, name });
    return;
  }
  const result = await api(`/presets/${id}/set`, {
    method: "POST",
    body: JSON.stringify({ name }),
  });
  log(`preset saved: ${id}; reloading presets`, result);
  await loadPresets();
}

document.querySelectorAll("[data-command]").forEach((button) => {
  button.addEventListener("click", () => {
    sendCommand(button.dataset.command).catch((error) => log("command failed", { error: error.message }));
  });
});

document.querySelectorAll("[data-manual-direction]").forEach((button) => {
  button.addEventListener("click", () => {
    sendManualMove(button.dataset.manualDirection).catch((error) => log("manual ptz failed", { error: error.message }));
  });
});

el("stopBtn").addEventListener("click", () => {
  sendCommand("stop").catch((error) => log("stop failed", { error: error.message }));
});

el("ptzReset").addEventListener("click", () => {
  resetPtz().catch((error) => log("ptz reset failed", { error: error.message }));
});

el("directorForm").addEventListener("submit", (event) => {
  event.preventDefault();
  sendDirector(el("directorInput").value).catch((error) => log("director failed", { error: error.message }));
});

el("confirmProposal").addEventListener("click", () => {
  confirmProposal().catch((error) => log("proposal execution failed", { error: error.message }));
});

el("cancelProposal").addEventListener("click", () => {
  cancelProposal().catch((error) => log("proposal discard failed", { error: error.message }));
});

el("followStart").addEventListener("click", () => {
  startFollow().catch((error) => log("follow start failed", { error: error.message }));
});

el("followStop").addEventListener("click", () => {
  stopFollow().catch((error) => log("follow stop failed", { error: error.message }));
});

el("frameStart").addEventListener("click", async () => {
  try {
    const result = await api("/frame/start", { method: "POST" });
    log("frame started", result);
    await refreshStatus();
  } catch (error) {
    log("frame start failed", { error: error.message });
  }
});

el("frameStop").addEventListener("click", async () => {
  const result = await api("/frame/stop", { method: "POST" });
  log("frame stopped", result);
  await refreshStatus();
});

el("snapshot").addEventListener("click", () => {
  loadSnapshot().catch((error) => log("snapshot failed", { error: error.message }));
});

el("loadPresets").addEventListener("click", () => {
  loadPresets().catch((error) => log("preset load failed", { error: error.message }));
});

el("presetForm").addEventListener("submit", (event) => {
  event.preventDefault();
  const id = Number(el("presetId").value);
  const name = el("presetName").value.trim();
  savePreset(id, name).catch((error) => log("preset save failed", { error: error.message }));
});

el("refresh").addEventListener("click", () => {
  refreshStatus().catch((error) => log("refresh failed", { error: error.message }));
});

refreshStatus().catch((error) => log("initial refresh failed", { error: error.message }));
window.setInterval(() => {
  refreshFollowStatus().catch(() => {});
}, 1500);
