/**
 * Server Box — Catalog Search, Multi-Facet Filter, Sorting & Grid/Table Views
 */
(function () {
  "use strict";

  function escapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  document.addEventListener("DOMContentLoaded", () => {
    const dataEl = document.getElementById("sb-catalog-data");
    const gridEl = document.getElementById("catalog-grid");
    const tableWrap = document.getElementById("catalog-table-wrap");
    const tableBody = document.getElementById("catalog-table-body");
    const emptyEl = document.getElementById("catalog-empty");
    const countEl = document.getElementById("catalog-count");
    const activeChipsEl = document.getElementById("active-filters");
    const searchInput = document.getElementById("catalog-search");
    const searchClear = document.getElementById("catalog-search-clear");
    const sortSelect = document.getElementById("catalog-sort");
    const stockCheck = document.getElementById("filter-in-stock");
    const minRamSelect = document.getElementById("filter-min-ram");
    const mobileFilterBtn = document.getElementById("mobile-filter-btn");
    const filterPanel = document.getElementById("filter-panel");

    if (!dataEl || !gridEl) return;

    let servers = [];
    try {
      servers = JSON.parse(dataEl.textContent || "[]");
    } catch (_err) {
      servers = [];
    }

    let currentView = "grid";

    // Keyboard shortcut "/" focuses search
    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName)) {
        e.preventDefault();
        if (searchInput) searchInput.focus();
      }
    });

    if (mobileFilterBtn && filterPanel) {
      mobileFilterBtn.addEventListener("click", () => {
        const open = filterPanel.classList.toggle("is-open");
        mobileFilterBtn.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }

    function getRadio(name) {
      const el = document.querySelector(`input[name="${name}"]:checked`);
      return el ? el.value : "all";
    }

    function setRadio(name, value) {
      const el = document.querySelector(`input[name="${name}"][value="${value}"]`);
      if (el) el.checked = true;
    }

    function getState() {
      return {
        q: searchInput ? searchInput.value.trim() : "",
        workload: getRadio("workload"),
        form_factor: getRadio("form_factor"),
        cpu_family: getRadio("cpu_family"),
        pricing: getRadio("pricing"),
        in_stock: stockCheck ? stockCheck.checked : false,
        min_ram: minRamSelect ? Number(minRamSelect.value) || 0 : 0,
        sort: sortSelect ? sortSelect.value : "recommended",
      };
    }

    function syncUrl(state) {
      const params = new URLSearchParams();
      if (state.q) params.set("q", state.q);
      if (state.workload !== "all") params.set("workload", state.workload);
      if (state.form_factor !== "all") params.set("form_factor", state.form_factor);
      if (state.cpu_family !== "all") params.set("cpu_family", state.cpu_family);
      if (state.pricing !== "all") params.set("pricing", state.pricing);
      if (state.in_stock) params.set("in_stock", "1");
      if (state.min_ram > 0) params.set("min_ram", String(state.min_ram));
      if (state.sort !== "recommended") params.set("sort", state.sort);
      const next = window.location.pathname + (params.toString() ? "?" + params.toString() : "");
      window.history.replaceState(null, "", next);
    }

    function filterList(state) {
      const qTokens = state.q ? state.q.toLowerCase().split(/\s+/).filter(Boolean) : [];
      let list = servers.filter((s) => {
        if (qTokens.length) {
          const hay = [
            s.name,
            s.sku,
            s.tagline,
            s.category,
            s.form_factor,
            s.cpu_family,
            ...(s.workloads || []),
            ...Object.values(s.short_summary || {}),
          ]
            .join(" ")
            .toLowerCase();
          if (!qTokens.every((t) => hay.includes(t))) return false;
        }
        if (state.workload !== "all" && !(s.workloads || []).includes(state.workload)) return false;
        if (state.form_factor !== "all" && s.form_factor !== state.form_factor) return false;
        if (state.cpu_family !== "all" && s.cpu_family !== state.cpu_family) return false;
        if (state.pricing !== "all" && s.pricing_mode !== state.pricing) return false;
        if (state.in_stock && s.stock_status !== "in_stock") return false;
        if (state.min_ram > 0 && (s.metrics?.max_memory_gb || 0) < state.min_ram) return false;
        return true;
      });

      list = list.slice();
      if (state.sort === "price_asc") list.sort((a, b) => a.base_price - b.base_price);
      else if (state.sort === "price_desc") list.sort((a, b) => b.base_price - a.base_price);
      else if (state.sort === "memory_desc") list.sort((a, b) => b.metrics.max_memory_gb - a.metrics.max_memory_gb);
      else if (state.sort === "cores_desc") list.sort((a, b) => b.metrics.base_cores - a.metrics.base_cores);
      else if (state.sort === "name_asc") list.sort((a, b) => a.name.localeCompare(b.name));
      else list.sort((a, b) => a.popularity_rank - b.popularity_rank);
      return list;
    }

    function renderCard(s) {
      const stockClass = s.stock_status === "in_stock" ? "badge-stock" : "badge-bto";
      const stockShort = s.stock_status === "in_stock" ? `In stock · ${s.lead_time_days}d` : `Build to order · ${s.lead_time_days}d`;
      const priceHtml =
        s.pricing_mode === "quote"
          ? `<span class="price-figure price-figure--quote">Quote required</span>`
          : `<span class="price-figure">${escapeHtml(s.price_display)}</span>`;
      const featuredBadge = s.featured ? `<span class="badge badge-navy">Featured</span>` : `<span></span>`;
      return `
        <article class="product-card">
          <a href="/servers/${encodeURIComponent(s.slug)}" class="product-card__media" aria-label="View ${escapeHtml(s.name)}">
            <img src="${escapeHtml(s.image)}" alt="${escapeHtml(s.image_alt)}" loading="lazy" />
            <div class="product-card__media-badges">
              ${featuredBadge}
              <span class="badge ${stockClass}"><span class="badge-dot"></span>${escapeHtml(stockShort)}</span>
            </div>
          </a>
          <div class="product-card__body">
            <div class="product-card__meta">
              <span class="product-card__sku">${escapeHtml(s.sku)}</span>
              <span class="badge badge-neutral">${escapeHtml(s.form_factor)}</span>
            </div>
            <h3 class="product-card__title"><a href="/servers/${encodeURIComponent(s.slug)}">${escapeHtml(s.name)}</a></h3>
            <p class="product-card__tagline">${escapeHtml(s.tagline)}</p>
            <div class="spec-mini">
              <div class="spec-mini__row"><span class="spec-mini__label">Processor</span><span class="spec-mini__value">${escapeHtml(s.short_summary.processor)}</span></div>
              <div class="spec-mini__row"><span class="spec-mini__label">Memory</span><span class="spec-mini__value">${escapeHtml(s.short_summary.memory)}</span></div>
              <div class="spec-mini__row"><span class="spec-mini__label">Storage</span><span class="spec-mini__value">${escapeHtml(s.short_summary.storage)}</span></div>
              <div class="spec-mini__row"><span class="spec-mini__label">Workload</span><span class="spec-mini__value">${escapeHtml(s.short_summary.workload)}</span></div>
            </div>
            <div class="product-card__footer">
              <div class="product-card__pricing">
                ${priceHtml}
                <span class="price-caption">${escapeHtml(s.price_note)}</span>
              </div>
              <div class="product-card__actions">
                <a href="/servers/${encodeURIComponent(s.slug)}" class="btn btn-dark btn-sm">Configure &amp; View</a>
                <button type="button" class="compare-toggle" data-compare-toggle data-slug="${escapeHtml(s.slug)}" data-name="${escapeHtml(s.name)}" data-sku="${escapeHtml(s.sku)}" aria-pressed="false">
                  <span data-compare-label>Compare</span>
                </button>
              </div>
            </div>
          </div>
        </article>`;
    }

    function renderRow(s) {
      const stockClass = s.stock_status === "in_stock" ? "badge-stock" : "badge-bto";
      const stockShort = s.stock_status === "in_stock" ? "In stock" : "Build to order";
      return `
        <tr>
          <td>
            <div style="display:flex;align-items:center;gap:0.75rem;min-width:200px;">
              <img src="${escapeHtml(s.image)}" alt="" style="width:64px;height:48px;object-fit:cover;border-radius:6px;border:1px solid var(--slate-200);flex-shrink:0;" />
              <div>
                <a href="/servers/${encodeURIComponent(s.slug)}" style="font-weight:650;color:var(--slate-900);display:block;">${escapeHtml(s.name)}</a>
                <span class="mono text-xs text-muted">${escapeHtml(s.sku)}</span>
              </div>
            </div>
          </td>
          <td>${escapeHtml(s.short_summary.processor)}</td>
          <td class="tabular">${escapeHtml(s.short_summary.memory)}</td>
          <td>${escapeHtml(s.short_summary.storage)}</td>
          <td><span class="badge badge-neutral">${escapeHtml(s.form_factor)}</span></td>
          <td>${escapeHtml(s.short_summary.workload)}</td>
          <td class="tabular">
            <strong style="color:var(--navy-900);display:block;">${escapeHtml(s.price_display)}</strong>
            <span class="badge ${stockClass}" style="margin-top:4px;">${escapeHtml(stockShort)}</span>
          </td>
          <td>
            <div style="display:flex;flex-direction:column;gap:0.35rem;min-width:120px;">
              <a href="/servers/${encodeURIComponent(s.slug)}" class="btn btn-dark btn-sm">Configure</a>
              <button type="button" class="compare-toggle" style="justify-content:center;" data-compare-toggle data-slug="${escapeHtml(s.slug)}" data-name="${escapeHtml(s.name)}" data-sku="${escapeHtml(s.sku)}" aria-pressed="false">
                <span data-compare-label>Compare</span>
              </button>
            </div>
          </td>
        </tr>`;
    }

    function renderChips(state) {
      if (!activeChipsEl) return;
      const chips = [];
      if (state.q) chips.push({ label: `Search: "${state.q}"`, clear: () => { searchInput.value = ""; } });
      if (state.workload !== "all") chips.push({ label: `Workload: ${state.workload}`, clear: () => setRadio("workload", "all") });
      if (state.form_factor !== "all") chips.push({ label: `Form factor: ${state.form_factor}`, clear: () => setRadio("form_factor", "all") });
      if (state.cpu_family !== "all") chips.push({ label: `CPU: ${state.cpu_family}`, clear: () => setRadio("cpu_family", "all") });
      if (state.pricing !== "all") chips.push({ label: state.pricing === "instant" ? "Instant pricing" : "Quote required", clear: () => setRadio("pricing", "all") });
      if (state.in_stock) chips.push({ label: "In stock only", clear: () => { stockCheck.checked = false; } });
      if (state.min_ram > 0) chips.push({ label: `Max RAM ≥ ${state.min_ram} GB`, clear: () => { minRamSelect.value = "0"; } });

      activeChipsEl.innerHTML = "";
      chips.forEach((chip) => {
        const span = document.createElement("span");
        span.className = "active-chip";
        span.textContent = chip.label + " ";
        const btn = document.createElement("button");
        btn.type = "button";
        btn.setAttribute("aria-label", `Remove filter ${chip.label}`);
        btn.textContent = "×";
        btn.addEventListener("click", () => {
          chip.clear();
          update();
        });
        span.appendChild(btn);
        activeChipsEl.appendChild(span);
      });
    }

    function update() {
      const state = getState();
      if (searchClear) searchClear.hidden = !state.q;
      const results = filterList(state);
      syncUrl(state);
      renderChips(state);

      if (countEl) {
        countEl.textContent = `${results.length} ${results.length === 1 ? "server" : "servers"} found`;
      }

      if (results.length === 0) {
        gridEl.hidden = true;
        if (tableWrap) tableWrap.hidden = true;
        if (emptyEl) emptyEl.hidden = false;
        return;
      }

      if (emptyEl) emptyEl.hidden = true;
      if (currentView === "table") {
        gridEl.hidden = true;
        if (tableWrap) tableWrap.hidden = false;
        if (tableBody) tableBody.innerHTML = results.map(renderRow).join("");
      } else {
        if (tableWrap) tableWrap.hidden = true;
        gridEl.hidden = false;
        gridEl.innerHTML = results.map(renderCard).join("");
      }

      window.SBStore.syncCompareUI();
    }

    function resetAll() {
      if (searchInput) searchInput.value = "";
      setRadio("workload", "all");
      setRadio("form_factor", "all");
      setRadio("cpu_family", "all");
      setRadio("pricing", "all");
      if (stockCheck) stockCheck.checked = false;
      if (minRamSelect) minRamSelect.value = "0";
      if (sortSelect) sortSelect.value = "recommended";
      update();
    }

    // Bind controls
    if (searchInput) {
      let timer;
      searchInput.addEventListener("input", () => {
        window.clearTimeout(timer);
        timer = window.setTimeout(update, 100);
      });
    }
    if (searchClear) {
      searchClear.addEventListener("click", () => {
        searchInput.value = "";
        searchInput.focus();
        update();
      });
    }
    document.querySelectorAll('#filter-panel input[type="radio"], #filter-panel input[type="checkbox"], #filter-panel select, #catalog-sort').forEach((el) => {
      el.addEventListener("change", update);
    });
    document.querySelectorAll("[data-reset-filters]").forEach((btn) => {
      btn.addEventListener("click", resetAll);
    });

    // View toggle buttons
    document.querySelectorAll("[data-view-mode]").forEach((btn) => {
      btn.addEventListener("click", () => {
        currentView = btn.getAttribute("data-view-mode");
        document.querySelectorAll("[data-view-mode]").forEach((b) => {
          const on = b === btn;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-pressed", on ? "true" : "false");
        });
        update();
      });
    });

    update();
  });
})();
