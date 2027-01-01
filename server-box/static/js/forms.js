/**
 * Server Box — Accessible Form Validation & Quote Bag Checkout
 */
(function () {
  "use strict";

  const EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

  function escapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function setFieldError(form, name, msg) {
    const input = form.querySelector(`[name="${name}"]`);
    const err = form.querySelector(`[data-error-for="${name}"]`);
    if (input) {
      if (msg) input.setAttribute("aria-invalid", "true");
      else input.removeAttribute("aria-invalid");
    }
    if (err) err.textContent = msg || "";
  }

  function clearAllErrors(form) {
    form.querySelectorAll("[aria-invalid]").forEach((el) => el.removeAttribute("aria-invalid"));
    form.querySelectorAll("[data-error-for]").forEach((el) => (el.textContent = ""));
  }

  function validateInquiryForm(form) {
    clearAllErrors(form);
    const errors = {};
    const name = (form.name?.value || "").trim();
    const email = (form.email?.value || "").trim();
    const company = (form.company?.value || "").trim();
    const intent = form.intent?.value || "quote";
    const message = (form.message?.value || "").trim();
    const consent = Boolean(form.consent?.checked);

    if (name.length < 2) errors.name = "Please enter your full name.";
    if (!email || !EMAIL_RE.test(email)) errors.email = "Please enter a valid work email address.";
    if (company.length < 2) errors.company = "Please enter your company or organization name.";
    if (intent === "support" && message.length < 10) {
      errors.message = "Please describe the issue (at least 10 characters).";
    }
    if (!consent) errors.consent = "Please confirm you want Server Box to respond to this sample request.";

    Object.entries(errors).forEach(([k, v]) => setFieldError(form, k, v));
    const firstKey = Object.keys(errors)[0];
    if (firstKey) {
      const target = form.querySelector(`[name="${firstKey}"]`);
      if (target) target.focus();
      return false;
    }
    return true;
  }

  function renderConfirmation(target, data, extraNote) {
    target.innerHTML = `
      <div class="confirmation-panel" role="status" aria-live="polite">
        <div class="flex-row flex-wrap" style="justify-content:space-between;margin-bottom:1.25rem;">
          <span class="badge badge-stock"><span class="badge-dot"></span>Request Confirmed (Sample)</span>
          <span class="confirmation-panel__ref">${escapeHtml(data.reference)}</span>
        </div>
        <h2 style="font-size:1.5rem;margin-bottom:0.65rem;">Thank you, ${escapeHtml(data.summary.name)}.</h2>
        <p style="color:var(--slate-600);margin-bottom:1.25rem;">${escapeHtml(data.message)}</p>
        <div class="spec-mini" style="margin-bottom:1.25rem;">
          <div class="spec-mini__row"><span class="spec-mini__label">Company</span><span class="spec-mini__value">${escapeHtml(data.summary.company)}</span></div>
          <div class="spec-mini__row"><span class="spec-mini__label">Reply email</span><span class="spec-mini__value">${escapeHtml(data.summary.email)}</span></div>
          <div class="spec-mini__row"><span class="spec-mini__label">Expected response</span><span class="spec-mini__value">${escapeHtml(data.expected_response)}</span></div>
          <div class="spec-mini__row"><span class="spec-mini__label">Timeline</span><span class="spec-mini__value">${escapeHtml(data.summary.timeline)}</span></div>
        </div>
        ${extraNote ? `<p class="text-sm text-muted" style="margin-bottom:1.25rem;">${escapeHtml(extraNote)}</p>` : ""}
        <div class="flex-row flex-wrap" style="gap:0.75rem;">
          <button type="button" class="btn btn-secondary" onclick="window.print()">Print Summary</button>
          <a href="/catalog" class="btn btn-dark">Return to Catalog</a>
        </div>
      </div>`;
    target.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  document.addEventListener("DOMContentLoaded", () => {
    // Contact page intent tabs
    const contactForm = document.getElementById("contact-form");
    const contactConfirm = document.getElementById("contact-confirmation");
    const intentInput = document.getElementById("contact-intent-input");
    const intentHeading = document.getElementById("contact-form-heading");
    const INTENT_TITLES = {
      quote: "Request a Formal Quote",
      sales: "Talk to Sales Engineering",
      colocation: "Colocation & Hosting Inquiry",
      support: "Open a Technical Support Request",
    };

    document.querySelectorAll("[data-intent-tab]").forEach((tab) => {
      tab.addEventListener("click", () => {
        const nextIntent = tab.getAttribute("data-intent-tab");
        document.querySelectorAll("[data-intent-tab]").forEach((t) => {
          const active = t === tab;
          t.classList.toggle("is-active", active);
          t.setAttribute("aria-selected", active ? "true" : "false");
        });
        if (intentInput) intentInput.value = nextIntent;
        if (intentHeading) intentHeading.textContent = INTENT_TITLES[nextIntent] || "Send a Request";
        const serverRow = document.getElementById("contact-server-row");
        if (serverRow) serverRow.hidden = nextIntent === "support";
      });
    });

    if (contactForm && contactConfirm) {
      contactForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        if (!validateInquiryForm(contactForm)) return;
        const submitBtn = contactForm.querySelector('button[type="submit"]');
        const origText = submitBtn.textContent;
        submitBtn.disabled = true;
        submitBtn.textContent = "Submitting…";

        const payload = {
          intent: contactForm.intent?.value || "quote",
          order_mode: "formal_quote",
          name: contactForm.name.value,
          email: contactForm.email.value,
          company: contactForm.company.value,
          phone: contactForm.phone?.value || "",
          quantity: contactForm.quantity?.value || 1,
          timeline: contactForm.timeline?.value || "Within 30 days",
          server_slug: contactForm.server_slug?.value || "",
          message: contactForm.message?.value || "",
          consent: contactForm.consent.checked,
        };

        try {
          const res = await fetch("/api/inquiries", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload),
          });
          const data = await res.json();
          if (!res.ok || !data.ok) {
            Object.entries(data.errors || {}).forEach(([k, v]) => setFieldError(contactForm, k, v));
            submitBtn.disabled = false;
            submitBtn.textContent = origText;
            return;
          }
          contactForm.hidden = true;
          contactConfirm.hidden = false;
          renderConfirmation(contactConfirm, data, "");
        } catch (_err) {
          window.SBStore.showToast("Submission failed. Please try again.", "warn");
          submitBtn.disabled = false;
          submitBtn.textContent = origText;
        }
      });
    }

    // Quote Bag Page (/quote)
    const bagListEl = document.getElementById("quote-bag-list");
    const bagEmptyEl = document.getElementById("quote-bag-empty");
    const bagLayoutEl = document.getElementById("quote-bag-layout");
    const bagSubtotalEl = document.getElementById("bag-subtotal");
    const bagShippingEl = document.getElementById("bag-shipping");
    const bagTotalEl = document.getElementById("bag-total");
    const bagMonthlyRow = document.getElementById("bag-monthly-row");
    const bagMonthlyEl = document.getElementById("bag-monthly");
    const bagForm = document.getElementById("quote-checkout-form");
    const bagConfirm = document.getElementById("quote-confirmation");

    function renderQuoteBag() {
      if (!bagListEl) return;
      const items = window.SBStore.getQuoteItems();
      const fmt = window.SBStore.formatUSD;

      if (!items.length) {
        if (bagLayoutEl) bagLayoutEl.hidden = true;
        if (bagEmptyEl) bagEmptyEl.hidden = false;
        return;
      }

      if (bagEmptyEl) bagEmptyEl.hidden = true;
      if (bagLayoutEl) bagLayoutEl.hidden = false;

      let subtotal = 0;
      let monthlyTotal = 0;
      let totalQty = 0;

      bagListEl.innerHTML = items
        .map((item) => {
          const qty = Number(item.qty) || 1;
          const lineOneTime = (Number(item.unitPrice) || 0) * qty;
          const lineMonthly = (Number(item.unitMonthly) || 0) * qty;
          subtotal += lineOneTime;
          monthlyTotal += lineMonthly;
          totalQty += qty;
          const specsHtml = (item.summaryLines || [])
            .map((l) => `<li><strong>${escapeHtml(l.label)}:</strong> ${escapeHtml(l.value)}</li>`)
            .join("");

          return `
            <article class="card" style="padding:1.25rem;">
              <div style="display:flex;gap:1rem;align-items:flex-start;flex-wrap:wrap;">
                <img src="${escapeHtml(item.image)}" alt="" style="width:96px;height:72px;object-fit:cover;border-radius:8px;border:1px solid var(--slate-200);flex-shrink:0;" />
                <div style="flex:1;min-width:220px;">
                  <div class="flex-row flex-wrap" style="justify-content:space-between;gap:0.5rem;">
                    <div>
                      <span class="mono text-xs text-muted">${escapeHtml(item.sku)}</span>
                      <h3 style="font-size:1.1rem;"><a href="/servers/${encodeURIComponent(item.slug)}" style="color:var(--navy-900);">${escapeHtml(item.name)}</a></h3>
                    </div>
                    <div style="text-align:right;">
                      <strong class="tabular" style="font-size:1.1rem;color:var(--navy-900);">${item.pricing_mode === "quote" ? "Est. " : ""}${fmt(lineOneTime)}</strong>
                      ${lineMonthly > 0 ? `<div class="text-xs text-muted">+${fmt(lineMonthly)}/mo hosting</div>` : ""}
                    </div>
                  </div>
                  <ul style="margin-top:0.65rem;display:grid;gap:0.2rem;font-size:0.8rem;color:var(--slate-600);">${specsHtml}</ul>
                  <div class="flex-row flex-wrap" style="margin-top:0.9rem;gap:0.75rem;justify-content:space-between;">
                    <label class="flex-row" style="gap:0.45rem;font-size:0.82rem;font-weight:600;">
                      Qty
                      <input type="number" min="1" max="50" value="${qty}" class="input" style="width:74px;min-height:34px;padding:0.25rem 0.5rem;" data-bag-qty="${escapeHtml(item.key)}" />
                    </label>
                    <button type="button" class="btn btn-secondary btn-sm" data-bag-remove="${escapeHtml(item.key)}">Remove</button>
                  </div>
                </div>
              </div>
            </article>`;
        })
        .join("");

      const hasAllColo = items.every((i) => (Number(i.unitMonthly) || 0) > 0);
      const shippingEst = hasAllColo ? 0 : Math.min(950, totalQty * 145);

      if (bagSubtotalEl) bagSubtotalEl.textContent = fmt(subtotal);
      if (bagShippingEl) bagShippingEl.textContent = shippingEst === 0 ? "$0 (racked in colo)" : `${fmt(shippingEst)} est. freight`;
      if (bagTotalEl) bagTotalEl.textContent = fmt(subtotal + shippingEst);
      if (bagMonthlyRow && bagMonthlyEl) {
        bagMonthlyRow.hidden = monthlyTotal <= 0;
        bagMonthlyEl.textContent = `${fmt(monthlyTotal)} / mo`;
      }
    }

    if (bagListEl) {
      bagListEl.addEventListener("change", (e) => {
        const qtyEl = e.target.closest("[data-bag-qty]");
        if (!qtyEl) return;
        window.SBStore.updateQuoteQty(qtyEl.getAttribute("data-bag-qty"), qtyEl.value);
        renderQuoteBag();
      });

      bagListEl.addEventListener("click", (e) => {
        const rm = e.target.closest("[data-bag-remove]");
        if (!rm) return;
        window.SBStore.removeQuoteItem(rm.getAttribute("data-bag-remove"));
        renderQuoteBag();
      });

      renderQuoteBag();
    }

    if (bagForm && bagConfirm) {
      bagForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        if (!validateInquiryForm(bagForm)) return;
        const items = window.SBStore.getQuoteItems();
        if (!items.length) return;
        const btn = bagForm.querySelector('button[type="submit"]');
        const orig = btn.textContent;
        btn.disabled = true;
        btn.textContent = "Submitting request…";

        try {
          const res = await fetch("/api/inquiries", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              intent: "quote",
              order_mode: bagForm.order_mode?.value || "formal_quote",
              name: bagForm.name.value,
              email: bagForm.email.value,
              company: bagForm.company.value,
              phone: bagForm.phone?.value || "",
              timeline: bagForm.timeline?.value || "Within 30 days",
              message: bagForm.message?.value || "",
              consent: bagForm.consent.checked,
              items: items.map((i) => ({
                sku: i.sku,
                name: i.name,
                qty: i.qty,
                unitPrice: i.unitPrice,
                unitMonthly: i.unitMonthly,
                summary: (i.summaryLines || []).map((l) => `${l.label}: ${l.value}`).join("; "),
              })),
            }),
          });
          const data = await res.json();
          if (!res.ok || !data.ok) {
            Object.entries(data.errors || {}).forEach(([k, v]) => setFieldError(bagForm, k, v));
            btn.disabled = false;
            btn.textContent = orig;
            return;
          }
          window.SBStore.clearQuoteItems();
          if (bagLayoutEl) bagLayoutEl.hidden = true;
          bagConfirm.hidden = false;
          renderConfirmation(
            bagConfirm,
            data,
            "Your sample quote list has been cleared. Use your reference number above if printing this summary."
          );
        } catch (_err) {
          window.SBStore.showToast("Submission failed. Please try again.", "warn");
          btn.disabled = false;
          btn.textContent = orig;
        }
      });
    }
  });
})();
