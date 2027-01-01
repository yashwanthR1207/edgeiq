/**
 * Server Box — Live Server Configurator & Compatibility Engine
 */
(function () {
  "use strict";

  const GROUP_LABELS = {
    gpu: "GPU Accelerators",
    cpu: "Processor",
    ram: "ECC Memory",
    boot: "OS / Boot Mirror",
    storage: "Data Storage",
    controller: "Storage Controller",
    network: "Networking",
    psu: "Power Supply",
  };

  function escapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  document.addEventListener("DOMContentLoaded", () => {
    const serverDataEl = document.getElementById("sb-server-data");
    const warrantyEl = document.getElementById("sb-warranty-data");
    const deployEl = document.getElementById("sb-deploy-data");
    if (!serverDataEl) return;

    const server = JSON.parse(serverDataEl.textContent || "{}");
    const warranties = warrantyEl ? JSON.parse(warrantyEl.textContent || "[]") : [];
    const deployments = deployEl ? JSON.parse(deployEl.textContent || "[]") : [];

    // Initialize selection with first option of each group
    const selection = {};
    Object.entries(server.config || {}).forEach(([group, opts]) => {
      if (opts && opts.length) selection[group] = opts[0].id;
    });
    let selectedWarranty = warranties.length ? warranties[0].id : "";
    let selectedDeploy = deployments.length ? deployments[0].id : "";
    let qty = 1;

    const priceEl = document.getElementById("cfg-total-price");
    const monthlyEl = document.getElementById("cfg-monthly");
    const monthlyRow = document.getElementById("cfg-monthly-row");
    const wattsEl = document.getElementById("cfg-watts");
    const coresEl = document.getElementById("cfg-cores");
    const baysEl = document.getElementById("cfg-bays");
    const summaryEl = document.getElementById("cfg-summary-lines");
    const alertsEl = document.getElementById("cfg-compat-alerts");
    const stickyPriceEl = document.getElementById("sticky-buy-price");
    const stickySubEl = document.getElementById("sticky-buy-sub");
    const qtyInput = document.getElementById("cfg-qty");
    const addToQuoteBtn = document.getElementById("cfg-add-quote");
    const requestQuoteLink = document.getElementById("cfg-request-quote");
    const stickyActionBtn = document.getElementById("sticky-buy-btn");
    const stickyBar = document.getElementById("sticky-buy-bar");
    const buyBox = document.getElementById("config-sidebar");

    function getSelectedOpt(group) {
      const opts = (server.config || {})[group] || [];
      return opts.find((o) => o.id === selection[group]) || opts[0] || null;
    }

    function evaluateRules() {
      const issues = [];
      (server.compatibility_rules || []).forEach((rule) => {
        const when = rule.when || {};
        const matches = Object.entries(when).every(([field, allowed]) => allowed.includes(selection[field]));
        if (matches) issues.push(rule);
      });
      return issues;
    }

    function compute() {
      let oneTime = Number(server.base_price) || 0;
      let watts = Number(server.metrics?.base_watts) || 0;
      let cores = Number(server.metrics?.base_cores) || 0;
      let baysUsed = 0;
      const lines = [];

      Object.keys(server.config || {}).forEach((group) => {
        const opt = getSelectedOpt(group);
        if (!opt) return;
        oneTime += Number(opt.delta) || 0;
        watts += Number(opt.watts) || 0;
        if (typeof opt.cores === "number") cores = opt.cores;
        if (typeof opt.bays === "number") baysUsed += opt.bays;
        lines.push({ label: GROUP_LABELS[group] || group, value: opt.label });
      });

      const warranty = warranties.find((w) => w.id === selectedWarranty);
      if (warranty) {
        oneTime += Number(warranty.delta) || 0;
        lines.push({ label: "Warranty", value: warranty.label });
      }

      const deploy = deployments.find((d) => d.id === selectedDeploy);
      let monthly = 0;
      if (deploy) {
        oneTime += Number(deploy.delta) || 0;
        const billedUnits = Math.max(1, Number(server.rack_units) || 1);
        monthly = deploy.monthly_per_u ? deploy.monthly_per_u * billedUnits : 0;
        lines.push({ label: "Deployment", value: deploy.label });
      }

      return {
        unitPrice: Math.max(0, oneTime),
        totalPrice: Math.max(0, oneTime) * qty,
        unitMonthly: monthly,
        totalMonthly: monthly * qty,
        watts,
        cores,
        baysUsed,
        lines,
        issues: evaluateRules(),
      };
    }

    function render() {
      // Sync selected radio states visually
      document.querySelectorAll("[data-cfg-group]").forEach((labelEl) => {
        const g = labelEl.getAttribute("data-cfg-group");
        const v = labelEl.getAttribute("data-cfg-value");
        const active =
          g === "__warranty"
            ? v === selectedWarranty
            : g === "__deploy"
            ? v === selectedDeploy
            : selection[g] === v;
        labelEl.classList.toggle("is-selected", active);
        const input = labelEl.querySelector("input");
        if (input) input.checked = active;
      });

      const res = compute();
      const fmt = window.SBStore.formatUSD;
      const prefix = server.pricing_mode === "quote" ? "Est. " : "";
      const priceText = prefix + fmt(res.totalPrice);

      if (priceEl) priceEl.textContent = priceText;
      if (stickyPriceEl) stickyPriceEl.textContent = priceText;
      if (stickySubEl) {
        stickySubEl.textContent =
          res.totalMonthly > 0
            ? `${qty}× configured · +${fmt(res.totalMonthly)}/mo hosting`
            : `${qty}× configured · ${server.stock_label}`;
      }

      if (monthlyRow && monthlyEl) {
        if (res.totalMonthly > 0) {
          monthlyRow.hidden = false;
          monthlyEl.textContent = `${fmt(res.totalMonthly)} / mo`;
        } else {
          monthlyRow.hidden = true;
        }
      }

      if (wattsEl) wattsEl.textContent = `~${res.watts} W`;
      if (coresEl) coresEl.textContent = `${res.cores} cores`;
      if (baysEl) baysEl.textContent = `${res.baysUsed} / ${server.metrics?.max_bays || 0}`;

      if (summaryEl) {
        summaryEl.innerHTML = res.lines
          .map(
            (l) =>
              `<div class="summary-line"><span>${escapeHtml(l.label)}</span><strong>${escapeHtml(l.value)}</strong></div>`
          )
          .join("");
      }

      // Compatibility alerts
      if (alertsEl) {
        if (!res.issues.length) {
          alertsEl.innerHTML = `<div class="callout callout--success"><div class="callout__body"><strong>Configuration verified:</strong> All selected components match power, bay, and chassis constraints.</div></div>`;
        } else {
          alertsEl.innerHTML = res.issues
            .map((issue) => {
              const cls =
                issue.severity === "error"
                  ? "callout--danger"
                  : issue.severity === "warning"
                  ? "callout--warn"
                  : "callout--info";
              const title =
                issue.severity === "error"
                  ? "Compatibility check required:"
                  : issue.severity === "warning"
                  ? "Recommended adjustment:"
                  : "Engineering note:";
              const fixBtn = issue.fix_field
                ? `<div class="callout__action"><button type="button" class="btn btn-secondary btn-sm" data-fix-field="${escapeHtml(issue.fix_field)}" data-fix-value="${escapeHtml(issue.fix_value)}">${escapeHtml(issue.fix_label || "Apply fix")}</button></div>`
                : "";
              return `<div class="callout ${cls}" role="alert"><div class="callout__body"><strong>${title}</strong> ${escapeHtml(issue.message)}${fixBtn}</div></div>`;
            })
            .join("");
        }
      }

      const hasBlockingError = res.issues.some((i) => i.severity === "error");
      if (addToQuoteBtn) {
        addToQuoteBtn.disabled = hasBlockingError;
        addToQuoteBtn.textContent = hasBlockingError
          ? "Resolve compatibility issue first"
          : server.pricing_mode === "quote"
          ? "Add to Formal Quote Request"
          : "Add Configured Server to Quote";
      }

      // Keep direct contact quote link synced with chosen summary
      if (requestQuoteLink) {
        const noteText =
          `${server.name} (${server.sku}) × ${qty}\n` +
          res.lines.map((l) => `- ${l.label}: ${l.value}`).join("\n") +
          `\nEst. sample total: ${priceText}` +
          (res.totalMonthly > 0 ? ` + ${fmt(res.totalMonthly)}/mo hosting` : "");
        requestQuoteLink.href =
          `/contact?intent=quote&server=${encodeURIComponent(server.slug)}&note=${encodeURIComponent(noteText)}`;
      }
    }

    // Bind option changes
    document.querySelectorAll("[data-cfg-group] input").forEach((input) => {
      input.addEventListener("change", () => {
        const labelEl = input.closest("[data-cfg-group]");
        const g = labelEl.getAttribute("data-cfg-group");
        const v = labelEl.getAttribute("data-cfg-value");
        if (g === "__warranty") selectedWarranty = v;
        else if (g === "__deploy") selectedDeploy = v;
        else selection[g] = v;
        render();
      });
    });

    // Apply auto-fix buttons inside compatibility alerts
    if (alertsEl) {
      alertsEl.addEventListener("click", (e) => {
        const btn = e.target.closest("[data-fix-field]");
        if (!btn) return;
        const field = btn.getAttribute("data-fix-field");
        const value = btn.getAttribute("data-fix-value");
        selection[field] = value;
        render();
        window.SBStore.showToast("Updated configuration for compatibility.");
      });
    }

    if (qtyInput) {
      qtyInput.addEventListener("input", () => {
        qty = Math.max(1, Math.min(50, Number(qtyInput.value) || 1));
        render();
      });
    }

    function addCurrentToBag() {
      const res = compute();
      if (res.issues.some((i) => i.severity === "error")) {
        window.SBStore.showToast("Please resolve the compatibility alert first.", "warn");
        return;
      }
      const key =
        server.slug +
        "|" +
        JSON.stringify(selection) +
        "|" +
        selectedWarranty +
        "|" +
        selectedDeploy;
      window.SBStore.addQuoteItem({
        key,
        slug: server.slug,
        sku: server.sku,
        name: server.name,
        image: server.image,
        pricing_mode: server.pricing_mode,
        unitPrice: res.unitPrice,
        unitMonthly: res.unitMonthly,
        qty,
        summaryLines: res.lines,
        watts: res.watts,
        rack_units: server.rack_units,
      });
    }

    if (addToQuoteBtn) {
      addToQuoteBtn.addEventListener("click", addCurrentToBag);
    }

    if (stickyActionBtn) {
      stickyActionBtn.addEventListener("click", () => {
        if (buyBox) buyBox.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    }

    // Show bottom sticky bar when sidebar scrolls off-screen on desktop
    if (stickyBar && buyBox && "IntersectionObserver" in window) {
      const observer = new IntersectionObserver(
        (entries) => {
          const onDesktop = window.innerWidth > 1024;
          if (!onDesktop) {
            stickyBar.classList.add("is-visible");
            return;
          }
          stickyBar.classList.toggle("is-visible", !entries[0].isIntersecting);
        },
        { threshold: 0.1 }
      );
      observer.observe(buyBox);
    }

    render();
  });
})();
