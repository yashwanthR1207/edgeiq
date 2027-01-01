/**
 * Server Box — Persistent Client State (Compare list + Quote bag + Toasts)
 * Stores only user selections in localStorage; no tracking or external calls.
 */
(function (window) {
  "use strict";

  const COMPARE_KEY = "sb_compare_v1";
  const QUOTE_KEY = "sb_quote_v1";
  const MAX_COMPARE = 4;

  function readJson(key, fallback) {
    try {
      const raw = window.localStorage.getItem(key);
      if (!raw) return fallback;
      const parsed = JSON.parse(raw);
      return Array.isArray(parsed) ? parsed : fallback;
    } catch (_err) {
      return fallback;
    }
  }

  function writeJson(key, value) {
    try {
      window.localStorage.setItem(key, JSON.stringify(value));
    } catch (_err) {
      // ignore storage quota / privacy mode issues
    }
  }

  function formatUSD(amount) {
    const n = Number(amount) || 0;
    return "$" + Math.round(n).toLocaleString("en-US");
  }

  function showToast(message, variant) {
    const container = document.getElementById("toast-stack");
    if (!container) return;
    const el = document.createElement("div");
    el.className = "toast" + (variant ? " toast--" + variant : "");
    el.setAttribute("role", "status");
    el.textContent = message;
    container.appendChild(el);
    window.setTimeout(() => {
      el.style.opacity = "0";
      el.style.transition = "opacity 180ms ease";
      window.setTimeout(() => el.remove(), 200);
    }, 3200);
  }

  // Compare list stores objects { slug, name, sku }
  function getCompareList() {
    return readJson(COMPARE_KEY, []);
  }

  function setCompareList(list) {
    const trimmed = list.slice(0, MAX_COMPARE);
    writeJson(COMPARE_KEY, trimmed);
    syncCompareUI();
    window.dispatchEvent(new CustomEvent("sb:compare-change", { detail: trimmed }));
  }

  function toggleCompare(item) {
    const list = getCompareList();
    const idx = list.findIndex((x) => x.slug === item.slug);
    if (idx >= 0) {
      list.splice(idx, 1);
      setCompareList(list);
      showToast(`Removed ${item.name} from compare.`);
      return false;
    }
    if (list.length >= MAX_COMPARE) {
      showToast(`Compare supports up to ${MAX_COMPARE} servers at once.`, "warn");
      return false;
    }
    list.push({ slug: item.slug, name: item.name, sku: item.sku || "" });
    setCompareList(list);
    showToast(`Added ${item.name} to compare (${list.length}/${MAX_COMPARE}).`);
    return true;
  }

  function removeCompare(slug) {
    const list = getCompareList().filter((x) => x.slug !== slug);
    setCompareList(list);
  }

  function clearCompare() {
    setCompareList([]);
  }

  function syncCompareUI() {
    const list = getCompareList();
    const slugs = new Set(list.map((x) => x.slug));

    // Update header badge
    document.querySelectorAll("[data-compare-count]").forEach((el) => {
      el.textContent = list.length ? String(list.length) : "";
      el.setAttribute("data-count", String(list.length));
    });

    // Update toggle buttons on any page
    document.querySelectorAll("[data-compare-toggle]").forEach((btn) => {
      const slug = btn.getAttribute("data-slug");
      const active = slugs.has(slug);
      btn.classList.toggle("is-selected", active);
      btn.setAttribute("aria-pressed", active ? "true" : "false");
      const labelEl = btn.querySelector("[data-compare-label]");
      if (labelEl) {
        labelEl.textContent = active ? "Comparing" : "Compare";
      }
    });

    // Update sticky compare tray (hidden on /compare itself)
    const tray = document.getElementById("compare-tray");
    if (!tray) return;
    const isComparePage = window.location.pathname === "/compare";
    if (!list.length || isComparePage) {
      tray.classList.remove("is-visible");
      tray.setAttribute("aria-hidden", "true");
      return;
    }

    const itemsEl = tray.querySelector("[data-tray-items]");
    const goBtn = tray.querySelector("[data-tray-go]");
    if (itemsEl) {
      itemsEl.innerHTML = "";
      list.forEach((item) => {
        const pill = document.createElement("span");
        pill.className = "compare-pill";
        pill.textContent = item.name + " ";
        const rm = document.createElement("button");
        rm.type = "button";
        rm.setAttribute("aria-label", `Remove ${item.name} from compare`);
        rm.textContent = "×";
        rm.addEventListener("click", () => removeCompare(item.slug));
        pill.appendChild(rm);
        itemsEl.appendChild(pill);
      });
    }
    if (goBtn) {
      goBtn.href = "/compare?ids=" + encodeURIComponent(list.map((x) => x.slug).join(","));
      goBtn.textContent = `Compare (${list.length})`;
    }
    tray.classList.add("is-visible");
    tray.setAttribute("aria-hidden", "false");
  }

  // Quote bag stores configured line items
  function getQuoteItems() {
    return readJson(QUOTE_KEY, []);
  }

  function setQuoteItems(items) {
    writeJson(QUOTE_KEY, items);
    syncQuoteUI();
    window.dispatchEvent(new CustomEvent("sb:quote-change", { detail: items }));
  }

  function addQuoteItem(newItem) {
    const items = getQuoteItems();
    const existing = items.find((x) => x.key === newItem.key);
    if (existing) {
      existing.qty = Math.min(99, (existing.qty || 1) + (newItem.qty || 1));
    } else {
      items.push({ ...newItem, qty: newItem.qty || 1 });
    }
    setQuoteItems(items);
    showToast(`Added ${newItem.name} to quote list.`);
  }

  function updateQuoteQty(key, qty) {
    const next = Math.max(1, Math.min(99, Number(qty) || 1));
    const items = getQuoteItems().map((x) => (x.key === key ? { ...x, qty: next } : x));
    setQuoteItems(items);
  }

  function removeQuoteItem(key) {
    setQuoteItems(getQuoteItems().filter((x) => x.key !== key));
  }

  function clearQuoteItems() {
    setQuoteItems([]);
  }

  function syncQuoteUI() {
    const items = getQuoteItems();
    const totalQty = items.reduce((sum, x) => sum + (Number(x.qty) || 1), 0);
    document.querySelectorAll("[data-quote-count]").forEach((el) => {
      el.textContent = totalQty ? String(totalQty) : "";
      el.setAttribute("data-count", String(totalQty));
    });
  }

  window.SBStore = {
    MAX_COMPARE,
    formatUSD,
    showToast,
    getCompareList,
    setCompareList,
    toggleCompare,
    removeCompare,
    clearCompare,
    syncCompareUI,
    getQuoteItems,
    setQuoteItems,
    addQuoteItem,
    updateQuoteQty,
    removeQuoteItem,
    clearQuoteItems,
    syncQuoteUI,
  };

  document.addEventListener("DOMContentLoaded", () => {
    syncCompareUI();
    syncQuoteUI();

    document.body.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-compare-toggle]");
      if (!btn) return;
      e.preventDefault();
      toggleCompare({
        slug: btn.getAttribute("data-slug"),
        name: btn.getAttribute("data-name"),
        sku: btn.getAttribute("data-sku") || "",
      });
    });

    const clearBtn = document.querySelector("[data-tray-clear]");
    if (clearBtn) {
      clearBtn.addEventListener("click", clearCompare);
    }
  });
})(window);
