const LS_KEYS = {
  apiBase: "ai_agent_api_base",
  clientId: "ai_agent_client_id",
  userId: "ai_agent_user_id",
  sessionId: "ai_agent_session_id",
};

const DEFAULTS = {
  apiBase: window.location.origin,
  clientId: "web_default",
  userId: `web_user_${Math.random().toString(36).slice(2, 8)}`,
  sessionId: `session_${Date.now()}`,
};

const els = {
  apiBase: document.getElementById("apiBase"),
  saveApi: document.getElementById("saveApi"),

  clientId: document.getElementById("clientId"),
  userId: document.getElementById("userId"),
  sessionId: document.getElementById("sessionId"),
  newSession: document.getElementById("newSession"),
  saveContext: document.getElementById("saveContext"),
  resetSession: document.getElementById("resetSession"),

  apiLabel: document.getElementById("apiLabel"),
  clientLabel: document.getElementById("clientLabel"),
  userLabel: document.getElementById("userLabel"),
  sessionLabel: document.getElementById("sessionLabel"),
  modelLabel: document.getElementById("modelLabel"),

  messages: document.getElementById("messages"),
  composer: document.getElementById("composer"),
  prompt: document.getElementById("prompt"),
  send: document.getElementById("send"),
};

function getLocalStorageValue(key, fallback) {
  const value = localStorage.getItem(key);
  return value && value.trim() ? value : fallback;
}

function setLocalStorageValue(key, value) {
  localStorage.setItem(key, value);
}

function generateSessionId() {
  return `session_${Date.now()}_${Math.random().toString(36).slice(2, 6)}`;
}

function getCurrentContext() {
  return {
    apiBase: els.apiBase.value.trim(),
    clientId: els.clientId.value.trim(),
    userId: els.userId.value.trim(),
    sessionId: els.sessionId.value.trim(),
    channel: "web",
  };
}

function saveContextToStorage() {
  const context = getCurrentContext();

  setLocalStorageValue(LS_KEYS.apiBase, context.apiBase);
  setLocalStorageValue(LS_KEYS.clientId, context.clientId);
  setLocalStorageValue(LS_KEYS.userId, context.userId);
  setLocalStorageValue(LS_KEYS.sessionId, context.sessionId);

  renderRuntimeInfo();
}

function restoreContextFromStorage() {
  els.apiBase.value = getLocalStorageValue(LS_KEYS.apiBase, DEFAULTS.apiBase);
  els.clientId.value = getLocalStorageValue(LS_KEYS.clientId, DEFAULTS.clientId);
  els.userId.value = getLocalStorageValue(LS_KEYS.userId, DEFAULTS.userId);
  els.sessionId.value = getLocalStorageValue(LS_KEYS.sessionId, DEFAULTS.sessionId);
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function appendMessage(role, text) {
  const item = document.createElement("div");
  item.className = `msg ${role}`;

  item.innerHTML = `
    <div class="msg-role">${escapeHtml(role)}</div>
    <div class="msg-text">${escapeHtml(text)}</div>
  `;

  els.messages.appendChild(item);
  els.messages.scrollTop = els.messages.scrollHeight;
}

function appendSystemMessage(text) {
  appendMessage("system", text);
}

function setSendingState(isSending) {
  els.send.disabled = isSending;
  els.prompt.disabled = isSending;
  els.send.textContent = isSending ? "Отправка..." : "Отправить";
}

function renderRuntimeInfo() {
  const context = getCurrentContext();

  els.apiLabel.textContent = context.apiBase || "—";
  els.clientLabel.textContent = context.clientId || "—";
  els.userLabel.textContent = context.userId || "—";
  els.sessionLabel.textContent = context.sessionId || "—";
}

function buildApiUrl(path) {
  const apiBase = els.apiBase.value.trim();

  if (!apiBase) {
    return path;
  }

  return `${apiBase.replace(/\/$/, "")}${path}`;
}

async function safeReadJson(response) {
  try {
    return await response.json();
  } catch (error) {
    return null;
  }
}

async function loadClientModel() {
  const { clientId } = getCurrentContext();

  if (!clientId) {
    els.modelLabel.textContent = "—";
    return;
  }

  els.modelLabel.textContent = "загрузка...";

  try {
    const response = await fetch(
      buildApiUrl(`/v1/client-model/${encodeURIComponent(clientId)}`),
      {
        method: "GET",
      }
    );

    const data = await safeReadJson(response);

    if (!response.ok) {
      const detail =
        data && typeof data.detail === "string"
          ? data.detail
          : `Ошибка HTTP ${response.status}`;
      throw new Error(detail);
    }

    els.modelLabel.textContent = data && data.model_name ? data.model_name : "не указана";
  } catch (error) {
    els.modelLabel.textContent = "недоступна";
  }
}

async function sendMessage(text) {
  const context = getCurrentContext();

  if (!context.apiBase || !context.clientId || !context.userId || !context.sessionId) {
    throw new Error("Заполните API base, client_id, user_id и session_id");
  }

  const payload = {
    client_id: context.clientId,
    user_id: context.userId,
    session_id: context.sessionId,
    channel: context.channel,
    text: text,
  };

  const response = await fetch(buildApiUrl("/v1/chat"), {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  const data = await safeReadJson(response);

  if (!response.ok) {
    const detail =
      data && typeof data.detail === "string"
        ? data.detail
        : `Ошибка HTTP ${response.status}`;
    throw new Error(detail);
  }

  if (data && typeof data.answer === "string") {
    return data.answer;
  }

  if (data && Array.isArray(data.parts)) {
    return data.parts.join("\n");
  }

  throw new Error("Сервер вернул неожиданный формат ответа");
}

async function resetCurrentSession() {
  const context = getCurrentContext();

  if (!context.apiBase || !context.clientId || !context.userId || !context.sessionId) {
    throw new Error("Заполните API base, client_id, user_id и session_id");
  }

  const payload = {
    client_id: context.clientId,
    user_id: context.userId,
    session_id: context.sessionId,
  };

  const response = await fetch(buildApiUrl("/v1/reset"), {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  const data = await safeReadJson(response);

  if (!response.ok) {
    const detail =
      data && typeof data.detail === "string"
        ? data.detail
        : `Ошибка HTTP ${response.status}`;
    throw new Error(detail);
  }

  return data;
}

function bindEvents() {
  els.saveApi.addEventListener("click", async () => {
    saveContextToStorage();
    await loadClientModel();
    appendSystemMessage("API base сохранён.");
  });

  els.saveContext.addEventListener("click", async () => {
    saveContextToStorage();
    await loadClientModel();
    appendSystemMessage("Контекст сохранён.");
  });

  els.newSession.addEventListener("click", () => {
    els.sessionId.value = generateSessionId();
    saveContextToStorage();
    renderRuntimeInfo();
    appendSystemMessage(`Создана новая сессия: ${els.sessionId.value}`);
  });

  els.resetSession.addEventListener("click", async () => {
    try {
      await resetCurrentSession();
      els.messages.innerHTML = "";
      appendSystemMessage("История текущей сессии очищена.");
    } catch (error) {
      appendSystemMessage(`Ошибка reset: ${error.message}`);
    }
  });

  els.composer.addEventListener("submit", async (event) => {
    event.preventDefault();

    const text = els.prompt.value.trim();
    if (!text) {
      return;
    }

    appendMessage("user", text);
    els.prompt.value = "";
    setSendingState(true);

    try {
      saveContextToStorage();
      const answer = await sendMessage(text);
      appendMessage("assistant", answer);
    } catch (error) {
      appendSystemMessage(`Ошибка запроса: ${error.message}`);
    } finally {
      setSendingState(false);
      els.prompt.focus();
    }
  });
}

async function init() {
  restoreContextFromStorage();
  renderRuntimeInfo();
  bindEvents();
  appendSystemMessage("Интерфейс готов к работе.");
  await loadClientModel();
}

init();