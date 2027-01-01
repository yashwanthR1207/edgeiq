/**
 * Server Box — Global UI Interactions
 * Mobile nav, accessible accordions, doc/glossary modal, RMA lookup.
 */
(function () {
  "use strict";

  let lastFocus = null;

  function openModal(title, eyebrow, bodyHtml) {
    const backdrop = document.getElementById("global-modal");
    if (!backdrop) return;
    lastFocus = document.activeElement;
    document.getElementById("global-modal-eyebrow").textContent = eyebrow || "Reference";
    document.getElementById("global-modal-title").textContent = title || "";
    document.getElementById("global-modal-body").innerHTML = bodyHtml || "";
    backdrop.hidden = false;
    document.body.style.overflow = "hidden";
    const closeBtn = backdrop.querySelector(".modal__close");
    if (closeBtn) closeBtn.focus();
  }

  function closeModal() {
    const backdrop = document.getElementById("global-modal");
    if (!backdrop || backdrop.hidden) return;
    backdrop.hidden = true;
    document.body.style.overflow = "";
    if (lastFocus && typeof lastFocus.focus === "function") {
      lastFocus.focus();
    }
  }

  window.SBModal = { open: openModal, close: closeModal };

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  document.addEventListener("DOMContentLoaded", () => {
    // Mobile menu toggle
    const menuBtn = document.getElementById("mobile-menu-btn");
    const mobileNav = document.getElementById("mobile-nav");
    if (menuBtn && mobileNav) {
      menuBtn.addEventListener("click", () => {
        const isOpen = mobileNav.classList.toggle("is-open");
        menuBtn.setAttribute("aria-expanded", isOpen ? "true" : "false");
        menuBtn.setAttribute("aria-label", isOpen ? "Close navigation menu" : "Open navigation menu");
      });
    }

    // Accessible accordions
    document.querySelectorAll(".accordion__trigger").forEach((trigger) => {
      trigger.addEventListener("click", () => {
        const expanded = trigger.getAttribute("aria-expanded") === "true";
        const panelId = trigger.getAttribute("aria-controls");
        const panel = panelId ? document.getElementById(panelId) : null;
        trigger.setAttribute("aria-expanded", expanded ? "false" : "true");
        if (panel) panel.hidden = expanded;
      });
    });

    // Global modal dismiss
    const backdrop = document.getElementById("global-modal");
    if (backdrop) {
      backdrop.addEventListener("click", (e) => {
        if (e.target === backdrop || e.target.closest("[data-modal-close]")) {
          closeModal();
        }
      });
    }

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeModal();
    });

    // Glossary term helper buttons
    const glossaryDataEl = document.getElementById("sb-glossary-data");
    let glossary = {};
    if (glossaryDataEl) {
      try {
        glossary = JSON.parse(glossaryDataEl.textContent || "{}");
      } catch (_err) {
        glossary = {};
      }
    }

    document.body.addEventListener("click", (e) => {
      const termBtn = e.target.closest("[data-glossary-term]");
      if (termBtn) {
        const term = termBtn.getAttribute("data-glossary-term");
        const def = glossary[term];
        if (def) {
          openModal(
            term,
            "Plain-Language Glossary",
            `<p style="line-height:1.65;color:var(--slate-700);font-size:1rem;">${escapeHtml(def)}</p>`
          );
        }
        return;
      }

      const docBtn = e.target.closest("[data-doc-slug]");
      if (docBtn) {
        const slug = docBtn.getAttribute("data-doc-slug");
        fetch("/api/docs/" + encodeURIComponent(slug))
          .then((res) => (res.ok ? res.json() : Promise.reject(new Error("Not found"))))
          .then((doc) => {
            const listHtml = (doc.body || [])
              .map(
                (p, i) =>
                  `<div style="display:flex;gap:0.85rem;margin-bottom:1rem;align-items:flex-start;">
                    <span class="mono" style="flex-shrink:0;font-size:0.75rem;font-weight:700;color:var(--accent-600);background:var(--accent-50);padding:0.2rem 0.45rem;border-radius:4px;">0${i + 1}</span>
                    <p style="line-height:1.62;color:var(--slate-700);font-size:0.95rem;">${escapeHtml(p)}</p>
                  </div>`
              )
              .join("");
            openModal(
              doc.title,
              `${doc.category} · ${doc.read_time} · ${doc.updated}`,
              `<p style="margin-bottom:1.25rem;color:var(--slate-600);font-size:0.95rem;">${escapeHtml(doc.summary)}</p>
               ${listHtml}
               <div class="callout callout--info" style="margin-top:1.25rem;">
                 <div class="callout__body">Need help with this step? <a href="/contact?intent=support" style="font-weight:600;">Open a support ticket</a> or include your server serial number.</div>
               </div>`
            );
          })
          .catch(() => {
            window.SBStore.showToast("Could not load guide.", "warn");
          });
      }
    });

    // Docs search filter on /support
    const docSearch = document.getElementById("doc-search-input");
    if (docSearch) {
      const cards = Array.from(document.querySelectorAll("[data-doc-card]"));
      const emptyEl = document.getElementById("doc-empty-state");
      docSearch.addEventListener("input", () => {
        const q = docSearch.value.trim().toLowerCase();
        let shown = 0;
        cards.forEach((card) => {
          const text = card.getAttribute("data-search") || "";
          const match = !q || text.includes(q);
          card.hidden = !match;
          if (match) shown++;
        });
        if (emptyEl) emptyEl.hidden = shown > 0;
      });
    }

    // Sample RMA / Serial lookup on /support
    const rmaForm = document.getElementById("rma-lookup-form");
    const rmaResult = document.getElementById("rma-result");
    if (rmaForm && rmaResult) {
      rmaForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const input = document.getElementById("rma-serial-input");
        const serial = (input.value || "").trim();
        if (!serial) {
          rmaResult.innerHTML = `<div class="callout callout--warn"><div class="callout__body">Enter a sample serial number such as <code>SB-R240-001</code>.</div></div>`;
          input.focus();
          return;
        }
        rmaResult.innerHTML = `<p class="text-sm text-muted">Checking sample warranty registry…</p>`;
        fetch("/api/rma?serial=" + encodeURIComponent(serial))
          .then((res) => res.json().then((data) => ({ ok: res.ok, data })))
          .then(({ ok, data }) => {
            if (!ok || !data.found) {
              rmaResult.innerHTML = `<div class="callout callout--danger"><div class="callout__body"><strong>Not found:</strong> ${escapeHtml(data.error || "No matching serial.")}</div></div>`;
              return;
            }
            const r = data.record;
            const badgeClass = r.status === "Active" ? "badge-stock" : "badge-bto";
            rmaResult.innerHTML = `
              <div class="card" style="padding:1.25rem;">
                <div class="flex-row flex-wrap" style="justify-content:space-between;margin-bottom:0.75rem;">
                  <div>
                    <span class="mono text-xs text-muted">${escapeHtml(r.sku)} · Sample Record</span>
                    <h4 style="font-size:1.1rem;margin-top:0.15rem;">${escapeHtml(r.model)} — ${escapeHtml(r.serial)}</h4>
                  </div>
                  <span class="badge ${badgeClass}"><span class="badge-dot"></span>${escapeHtml(r.status)}</span>
                </div>
                <div class="spec-mini" style="margin-bottom:0.75rem;">
                  <div class="spec-mini__row"><span class="spec-mini__label">Warranty Plan</span><span class="spec-mini__value">${escapeHtml(r.plan)}</span></div>
                  <div class="spec-mini__row"><span class="spec-mini__label">Coverage Window</span><span class="spec-mini__value mono">${escapeHtml(r.purchased)} → ${escapeHtml(r.expires)}</span></div>
                  <div class="spec-mini__row"><span class="spec-mini__label">QA Burn-in</span><span class="spec-mini__value">${escapeHtml(r.burn_in)}</span></div>
                </div>
                <p class="text-sm" style="color:var(--slate-600);">${escapeHtml(r.note)}</p>
              </div>`;
          })
          .catch(() => {
            rmaResult.innerHTML = `<div class="callout callout--danger"><div class="callout__body">Unable to reach warranty registry. Please try again.</div></div>`;
          });
      });

      document.querySelectorAll("[data-sample-serial]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const input = document.getElementById("rma-serial-input");
          if (input) {
            input.value = btn.getAttribute("data-sample-serial");
            rmaForm.dispatchEvent(new Event("submit"));
          }
        });
      });
    }
  });
})();
