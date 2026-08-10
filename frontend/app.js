"use strict";

const API_BASE_URL = "http://localhost:8000/api";
const STATUSES = ["Open", "In Progress", "Resolved"];
const FORM_FIELDS = ["title", "description", "category", "priority"];

const elements = {};
let selectedStatus = "";
let latestListRequest = 0;

document.addEventListener("DOMContentLoaded", () => {
  Object.assign(elements, {
    summaryLoading: document.querySelector("#summary-loading"),
    summaryCards: document.querySelector("#summary-cards"),
    summaryError: document.querySelector("#summary-error"),
    summaryStatus: document.querySelector("#summary-status"),
    countOpen: document.querySelector("#count-open"),
    countProgress: document.querySelector("#count-progress"),
    countResolved: document.querySelector("#count-resolved"),
    form: document.querySelector("#ticket-form"),
    formError: document.querySelector("#form-error"),
    submitButton: document.querySelector("#submit-ticket"),
    submitLabel: document.querySelector("#submit-label"),
    filter: document.querySelector("#status-filter"),
    listLoading: document.querySelector("#list-loading"),
    listError: document.querySelector("#list-error"),
    emptyState: document.querySelector("#empty-state"),
    ticketList: document.querySelector("#ticket-list"),
    ticketCount: document.querySelector("#ticket-count"),
  });

  elements.form.addEventListener("submit", handleCreateTicket);
  elements.filter.addEventListener("change", handleFilterChange);
  loadInitialData();
});

async function request(path, options = {}) {
  let response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`, {
      ...options,
      headers: { "Content-Type": "application/json", ...options.headers },
    });
  } catch (cause) {
    throw { type: "network", message: "เชื่อมต่อ Backend ไม่สำเร็จ กรุณาตรวจสอบว่า Backend ทำงานอยู่ที่ localhost:8000", cause };
  }

  let data = null;
  try {
    data = await response.json();
  } catch {
    // Some server failures may not include a JSON response body.
  }

  if (!response.ok) {
    throw { type: "api", status: response.status, data, message: getErrorMessage(data, response.status) };
  }
  return data;
}

async function loadInitialData() {
  await Promise.allSettled([loadSummary(), loadTickets()]);
}

async function loadSummary() {
  setSummaryState("loading");
  try {
    const summary = await request("/tickets/summary");
    elements.countOpen.textContent = summary.Open;
    elements.countProgress.textContent = summary["In Progress"];
    elements.countResolved.textContent = summary.Resolved;
    elements.summaryStatus.textContent = "อัปเดตล่าสุดเมื่อสักครู่";
    setSummaryState("ready");
  } catch (error) {
    showReloadError(elements.summaryError, error.message);
    setSummaryState("error");
  }
}

async function loadTickets() {
  const requestId = ++latestListRequest;
  setListState("loading");
  const query = selectedStatus ? `?${new URLSearchParams({ status: selectedStatus })}` : "";

  try {
    const tickets = await request(`/tickets${query}`);
    if (requestId !== latestListRequest) return;
    renderTickets(tickets);
    setListState(tickets.length === 0 ? "empty" : "ready");
  } catch (error) {
    if (requestId !== latestListRequest) return;
    showReloadError(elements.listError, error.message);
    elements.ticketCount.textContent = "";
    setListState("error");
  }
}

async function handleCreateTicket(event) {
  event.preventDefault();
  clearFormErrors();

  if (!elements.form.checkValidity()) {
    showBrowserValidationErrors();
    return;
  }

  const formData = new FormData(elements.form);
  const payload = Object.fromEntries(FORM_FIELDS.map((field) => [field, formData.get(field)]));
  setSubmitting(true);

  try {
    await request("/tickets", { method: "POST", body: JSON.stringify(payload) });
    elements.form.reset();
    await Promise.allSettled([loadSummary(), loadTickets()]);
  } catch (error) {
    if (error.status === 422 && Array.isArray(error.data?.detail)) {
      const mappedAnyField = mapValidationErrors(error.data.detail);
      if (!mappedAnyField) showFormError(error.message);
    } else {
      showFormError(error.message);
    }
  } finally {
    setSubmitting(false);
  }
}

function handleFilterChange(event) {
  selectedStatus = event.target.value;
  loadTickets();
}

async function handleStatusUpdate(ticket, select, errorElement) {
  const previousStatus = ticket.status;
  const nextStatus = select.value;
  select.disabled = true;
  errorElement.hidden = true;

  try {
    await request(`/tickets/${encodeURIComponent(ticket.id)}/status`, {
      method: "PATCH",
      body: JSON.stringify({ status: nextStatus }),
    });
    await Promise.allSettled([loadSummary(), loadTickets()]);
  } catch (error) {
    select.value = previousStatus;
    select.disabled = false;
    errorElement.textContent = error.message;
    errorElement.hidden = false;
  }
}

function renderTickets(tickets) {
  elements.ticketList.replaceChildren();
  elements.ticketCount.textContent = `${tickets.length} รายการ${selectedStatus ? ` · ${selectedStatus}` : ""}`;

  tickets.forEach((ticket) => {
    const article = createElement("article", "rounded-2xl border border-ink/10 bg-white p-5 shadow-card sm:p-6");
    const top = createElement("div", "flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between");
    const headingWrap = createElement("div", "min-w-0");
    const id = createElement("p", "mb-2 font-mono text-xs font-bold tracking-wider text-forest", ticket.id);
    const title = createElement("h3", "break-words text-xl font-black tracking-tight", ticket.title);
    headingWrap.append(id, title);

    const priority = createElement(
      "span",
      `w-fit shrink-0 rounded-full px-3 py-1 text-xs font-black ${priorityClass(ticket.priority)}`,
      ticket.priority,
    );
    top.append(headingWrap, priority);

    const description = createElement("p", "mt-4 whitespace-pre-wrap break-words text-sm leading-6 text-ink/65", ticket.description);
    const divider = createElement("div", "my-5 border-t border-ink/10");
    const footer = createElement("div", "grid gap-4 sm:grid-cols-[1fr_auto] sm:items-end");
    const metadata = createElement("dl", "grid grid-cols-2 gap-4 text-sm");
    metadata.append(createMetadata("Category", ticket.category), createMetadata("Status", ticket.status));

    const statusControl = createElement("div", "sm:min-w-44");
    const label = createElement("label", "mb-1.5 block text-xs font-bold text-ink/55", "อัปเดตสถานะ");
    const selectId = `status-${ticket.id}`;
    label.htmlFor = selectId;
    const select = createElement("select", "focus-ring w-full rounded-xl border border-ink/15 bg-paper/60 px-3 py-2.5 text-sm font-bold");
    select.id = selectId;
    STATUSES.forEach((status) => {
      const option = document.createElement("option");
      option.value = status;
      option.textContent = status;
      option.selected = status === ticket.status;
      select.append(option);
    });
    const updateError = createElement("p", "mt-2 text-xs text-red-700");
    updateError.hidden = true;
    select.addEventListener("change", () => handleStatusUpdate(ticket, select, updateError));
    statusControl.append(label, select, updateError);
    footer.append(metadata, statusControl);
    article.append(top, description, divider, footer);
    elements.ticketList.append(article);
  });
}

function createMetadata(label, value) {
  const wrap = document.createElement("div");
  const term = createElement("dt", "text-xs font-bold uppercase tracking-wider text-ink/40", label);
  const detail = createElement("dd", "mt-1 font-bold", value);
  wrap.append(term, detail);
  return wrap;
}

function createElement(tag, className, text) {
  const element = document.createElement(tag);
  element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
}

function priorityClass(priority) {
  if (priority === "High") return "bg-red-100 text-red-800";
  if (priority === "Medium") return "bg-amber-100 text-amber-800";
  return "bg-emerald-100 text-emerald-800";
}

function setSummaryState(state) {
  elements.summaryLoading.hidden = state !== "loading";
  elements.summaryCards.classList.toggle("hidden", state !== "ready");
  elements.summaryCards.classList.toggle("grid", state === "ready");
  elements.summaryError.hidden = state !== "error";
}

function setListState(state) {
  elements.listLoading.hidden = state !== "loading";
  elements.ticketList.classList.toggle("hidden", state !== "ready");
  elements.emptyState.hidden = state !== "empty";
  elements.listError.hidden = state !== "error";
  elements.filter.disabled = state === "loading";
}

function setSubmitting(isSubmitting) {
  elements.submitButton.disabled = isSubmitting;
  elements.submitLabel.textContent = isSubmitting ? "กำลังส่ง…" : "ส่ง Ticket";
}

function clearFormErrors() {
  elements.formError.hidden = true;
  FORM_FIELDS.forEach((field) => {
    const input = elements.form.elements[field];
    const error = document.querySelector(`#${field}-error`);
    input.removeAttribute("aria-invalid");
    error.hidden = true;
    error.textContent = "";
  });
}

function showBrowserValidationErrors() {
  FORM_FIELDS.forEach((field) => {
    const input = elements.form.elements[field];
    if (!input.validity.valid) showFieldError(field, "กรุณากรอกข้อมูลในช่องนี้");
  });
  elements.form.querySelector(":invalid")?.focus();
}

function mapValidationErrors(details) {
  let mapped = false;
  details.forEach((detail) => {
    const field = [...detail.loc].reverse().find((item) => FORM_FIELDS.includes(item));
    if (field) {
      showFieldError(field, translateValidationMessage(detail.msg));
      mapped = true;
    }
  });
  elements.form.querySelector("[aria-invalid='true']")?.focus();
  return mapped;
}

function showFieldError(field, message) {
  const input = elements.form.elements[field];
  const error = document.querySelector(`#${field}-error`);
  input.setAttribute("aria-invalid", "true");
  error.textContent = message;
  error.hidden = false;
}

function translateValidationMessage(message = "") {
  if (message.includes("must not be blank")) return "กรุณากรอกข้อความที่ไม่ใช่ช่องว่าง";
  if (message.toLowerCase().includes("required")) return "กรุณากรอกข้อมูลในช่องนี้";
  return "ข้อมูลไม่ถูกต้อง กรุณาตรวจสอบอีกครั้ง";
}

function showFormError(message) {
  elements.formError.textContent = message;
  elements.formError.hidden = false;
}

function showReloadError(container, message) {
  container.replaceChildren();
  const text = createElement("p", "font-semibold", message);
  const retry = createElement("button", "focus-ring mt-3 rounded-lg bg-red-800 px-3 py-2 text-xs font-bold text-white", "โหลดหน้าใหม่");
  retry.type = "button";
  retry.addEventListener("click", () => window.location.reload());
  container.append(text, retry);
}

function getErrorMessage(data, status) {
  if (typeof data?.detail === "string") return data.detail;
  if (status === 422) return "ข้อมูลไม่ถูกต้อง กรุณาตรวจสอบอีกครั้ง";
  if (status === 404) return "ไม่พบ Ticket ที่ต้องการ";
  if (status === 409) return "ไม่สามารถสร้าง Ticket ได้ เนื่องจากรหัส Ticket เต็มหรือซ้ำกัน";
  return "เกิดข้อผิดพลาดจากระบบ กรุณาลองใหม่อีกครั้ง";
}
