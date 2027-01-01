/**
 * Server Box — Side-by-Side Comparison Matrix (/compare)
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
    const dataEl = document.getElementById("sb-compare-servers-data");
    const preEl = document.getElementById("sb-compare-preselected");
    const tableWrap = document.getElementById("compare-table-wrap");
    const emptyEl = document.getElementById("compare-empty");
    const diffToggle = document.getElementById("compare-diff-only");
    const addSelect = document.getElementById("compare-add-select");
    const clearBtn = document.getElementById("compare-clear-btn");

    if (!dataEl || !tableWrap) return;

    const allServers = JSON.parse(dataEl.textContent || "[]");
    const serverBySlug = new Map(allServers.map((s) => [s.slug, s]));
    const preselected = preEl ? JSON.parse(preEl.textContent || "[]") : [];

    // Seed store from URL ?ids= if provided
    if (preselected.length) {
      const seeded = preselected
        .filter((slug) => serverBySlug.has(slug))
        .map((slug) => {
          const s = serverBySlug.get(slug);
          return { slug: s.slug, name: s.name, sku: s.sku };
        });
      window.SBStore.setCompareList(seeded);
    }

    let diffOnly = false;

    const COMPARE_GROUPS = [
      {
        title: "Overview & Availability",
        rows: [
          { label: "SKU", get: (s) => s.sku },
          { label: "Form Factor", get: (s) => s.form_factor },
          { label: "Rack Space", get: (s) => (s.rack_units > 0 ? `${s.rack_units}U` : "Tower (0U)") },
          { label: "Primary Workload", get: (s) => s.short_summary.workload },
          { label: "Sample Price", get: (s) => `${s.price_display} (${s.price_note})` },
          { label: "Availability", get: (s) => s.stock_label },
        ],
      },
      {
        title: "Compute & Memory",
        rows: [
          { label: "CPU Family", get: (s) => s.cpu_family },
          { label: "Processor", get: (s) => s.short_summary.processor },
          { label: "Base Core Count", get: (s) => `${s.metrics.base_cores} cores` },
          { label: "Memory Range", get: (s) => s.short_summary.memory },
          { label: "Max Memory Capacity", get: (s) => `${s.metrics.max_memory_gb} GB` },
        ],
      },
      {
        title: "Storage, Power & Compatibility",
        rows: [
          { label: "Storage & Bays", get: (s) => s.short_summary.storage },
          { label: "Max Drive Bays", get: (s) => `${s.metrics.max_bays} bays` },
          { label: "Est. Base Power", get: (s) => `~${s.metrics.base_watts} W` },
          { label: "Supported OS", get: (s) => (s.compatibility?.os_list || []).slice(0, 4).join(", ") },
          { label: "Power Input", get: (s) => s.compatibility?.power_req || "—" },
        ],
      },
    ];

    function populateAddSelect(selectedSlugs) {
      if (!addSelect) return;
      const available = allServers.filter((s) => !selectedSlugs.has(s.slug));
      addSelect.innerHTML = `<option value="">+ Add server to compare…</option>`;
      available.forEach((s) => {
        const opt = document.createElement("option");
        opt.value = s.slug;
        opt.textContent = `${s.name} (${s.form_factor} · ${s.price_display})`;
        addSelect.appendChild(opt);
      });
      addSelect.disabled = selectedSlugs.size >= window.SBStore.MAX_COMPARE || available.length === 0;
    }

    function render() {
      const list = window.SBStore.getCompareList()
        .map((item) => serverBySlug.get(item.slug))
        .filter(Boolean);
      const slugSet = new Set(list.map((s) => s.slug));
      populateAddSelect(slugSet);

      if (!list.length) {
        tableWrap.hidden = true;
        if (emptyEl) emptyEl.hidden = false;
        return;
      }

      if (emptyEl) emptyEl.hidden = true;
      tableWrap.hidden = false;

      const headCols = list
        .map(
          (s) => `
          <th class="compare-col-head">
            <div style="display:flex;flex-direction:column;gap:0.65rem;">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;">
                <span class="mono text-xs text-muted">${escapeHtml(s.sku)}</span>
                <button type="button" class="btn btn-secondary btn-sm" style="min-height:28px;padding:0 0.5rem;font-size:0.72rem;" data-remove-compare="${escapeHtml(s.slug)}" aria-label="Remove ${escapeHtml(s.name)}">Remove</button>
              </div>
              <img src="${escapeHtml(s.image)}" alt="${escapeHtml(s.image_alt)}" style="width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:8px;border:1px solid var(--slate-200);background:#f5f7fa;" />
              <div>
                <a href="/servers/${encodeURIComponent(s.slug)}" style="font-size:1.05rem;font-weight:700;color:var(--navy-900);display:block;">${escapeHtml(s.name)}</a>
                <span class="text-xs text-muted">${escapeHtml(s.form_factor)}</span>
              </div>
              <div class="flex-row" style="gap:0.4rem;">
                <a href="/servers/${encodeURIComponent(s.slug)}" class="btn btn-dark btn-sm" style="flex:1;">Configure</a>
                <a href="/contact?intent=quote&server=${encodeURIComponent(s.slug)}" class="btn btn-secondary btn-sm">Quote</a>
              </div>
            </div>
          </th>`
        )
        .join("");

      const bodyRows = COMPARE_GROUPS.map((group) => {
        const groupHeader = `<tr class="compare-group-row"><td colspan="${list.length + 1}">${escapeHtml(group.title)}</td></tr>`;
        const rowsHtml = group.rows
          .map((row) => {
            const vals = list.map((s) => row.get(s));
            const unique = new Set(vals);
            const isDiff = list.length > 1 && unique.size > 1;
            const cls = isDiff ? "is-diff" : "is-same" + (diffOnly ? " is-hidden-same" : "");
            const tds = vals.map((v) => `<td>${escapeHtml(v)}</td>`).join("");
            return `<tr class="${cls}"><th scope="row" class="compare-row-label">${escapeHtml(row.label)}</th>${tds}</tr>`;
          })
          .join("");
        return groupHeader + rowsHtml;
      }).join("");

      tableWrap.innerHTML = `
        <table class="data-table compare-matrix">
          <thead>
            <tr>
              <th class="compare-row-label" style="vertical-align:bottom;padding:1rem;">Specification</th>
              ${headCols}
            </tr>
          </thead>
          <tbody>${bodyRows}</tbody>
        </table>`;
    }

    tableWrap.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-remove-compare]");
      if (!btn) return;
      window.SBStore.removeCompare(btn.getAttribute("data-remove-compare"));
      render();
    });

    if (addSelect) {
      addSelect.addEventListener("change", () => {
        const slug = addSelect.value;
        if (!slug) return;
        const s = serverBySlug.get(slug);
        if (s) {
          window.SBStore.toggleCompare({ slug: s.slug, name: s.name, sku: s.sku });
          render();
        }
      });
    }

    if (diffToggle) {
      diffToggle.addEventListener("change", () => {
        diffOnly = diffToggle.checked;
        render();
      });
    }

    if (clearBtn) {
      clearBtn.addEventListener("click", () => {
        window.SBStore.clearCompare();
        render();
      });
    }

    window.addEventListener("sb:compare-change", render);
    render();
  });
})();
