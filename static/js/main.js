/**
 * Server Box — Interactive Flagship Product Experience
 * Scroll-driven 3D chassis orbit, lid explode, drag/touch/keyboard controls,
 * specs tabs, side-by-side compare, live configurator, warranty check & modal.
 * Zero external dependencies. Respects prefers-reduced-motion.
 */
(function () {
  "use strict";

  const EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function parseJsonEl(id, fallback) {
    const el = document.getElementById(id);
    if (!el) return fallback;
    try {
      return JSON.parse(el.textContent || "");
    } catch (_err) {
      return fallback;
    }
  }

  function escapeHtml(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fmtUSD(n) {
    return "$" + Math.round(Number(n) || 0).toLocaleString("en-US");
  }

  const models = parseJsonEl("sb-models-json", []);
  const deployments = parseJsonEl("sb-deploy-json", []);
  const warranties = parseJsonEl("sb-warranty-json", []);
  const modelById = new Map(models.map((m) => [m.id, m]));

  // ---------------------------------------------------------------------------
  // 1. Mobile Navigation Drawer & Scroll Progress Rail
  // ---------------------------------------------------------------------------
  const navToggle = document.getElementById("nav-toggle");
  const mobileDrawer = document.getElementById("mobile-drawer");
  if (navToggle && mobileDrawer) {
    navToggle.addEventListener("click", () => {
      const open = mobileDrawer.classList.toggle("is-open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    mobileDrawer.querySelectorAll("a, button").forEach((el) => {
      el.addEventListener("click", () => {
        mobileDrawer.classList.remove("is-open");
        navToggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  const progressRail = document.getElementById("scroll-progress");
  const heroImg = document.getElementById("hero-server-img");

  // ---------------------------------------------------------------------------
  // 2. Subtle Reveal-On-Scroll Observer
  // ---------------------------------------------------------------------------
  if ("IntersectionObserver" in window && !prefersReducedMotion) {
    const revObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            revObs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );
    document.querySelectorAll(".sr-reveal").forEach((el) => revObs.observe(el));
  } else {
    document.querySelectorAll(".sr-reveal").forEach((el) => el.classList.add("is-in"));
  }

  // ---------------------------------------------------------------------------
  // 3. Central 3D Scroll-Driven Product Reveal (with Drag + Keyboard + Fallback)
  // ---------------------------------------------------------------------------
  const revealSection = document.getElementById("reveal");
  const chassis = document.getElementById("sb3d-chassis");
  const viewport = document.getElementById("sb3d-viewport");
  const shadow = document.getElementById("sb3d-shadow");
  const stepEl = document.getElementById("reveal-step");
  const titleEl = document.getElementById("reveal-title");
  const descEl = document.getElementById("reveal-desc");
  const explodeBtn = document.getElementById("btn-explode-lid");
  const resetBtn = document.getElementById("btn-reset-orbit");
  const fallbackAngleImg = document.getElementById("fallback-angle-img");

  const CHAPTERS = [
    {
      step: "01 / 05 · Chassis Design",
      title: "A 2U chassis built for decades in the rack.",
      desc: "Bead-blasted graphite steel, machined silver rack ears, and balanced tool-less service clearances make routine maintenance fast.",
      rx: -14,
      ry: -28,
      lid: 0,
      hotspot: 0,
      fallback: "/static/images/serverbox/sb-s2-front.jpg",
    },
    {
      step: "02 / 05 · Storage Bays",
      title: "Twelve hot-swap bays, right where hands reach.",
      desc: "Front tool-less sleds mix 3.5-inch capacity disks and 2.5-inch NVMe SSDs with individual status LEDs and a printed lid serial map.",
      rx: -4,
      ry: 0,
      lid: 0,
      hotspot: 1,
      fallback: "/static/images/serverbox/sb-detail-storage.jpg",
    },
    {
      step: "03 / 05 · Cooling & Internals",
      title: "Six counter-rotating fans. Zero guesswork airflow.",
      desc: "Lifting the top cover reveals the brushed aluminum fan wall feeding cool air straight through dual milled CPU heatsinks and 24 DDR5 channels.",
      rx: -56,
      ry: -14,
      lid: 132,
      hotspot: 2,
      fallback: "/static/images/serverbox/sb-s2-internals.jpg",
    },
    {
      step: "04 / 05 · Side Rails & Expansion",
      title: "Smooth ball-bearing rails with clean retention.",
      desc: "Heavy-duty sliding rails mount tool-lessly into standard 4-post cabinets, keeping rear cabling tidy while pulling the server forward.",
      rx: -10,
      ry: -90,
      lid: 18,
      hotspot: 0,
      fallback: "/static/images/serverbox/sb-s2-side.svg",
    },
    {
      step: "05 / 05 · Rear I/O & Power",
      title: "Redundant power and isolated remote control.",
      desc: "Dual hot-swap Titanium PSUs, a cobalt-trimmed dedicated IPMI port, twin 25GbE SFP28 cages, and eight PCIe bracket positions out back.",
      rx: -10,
      ry: -180,
      lid: 0,
      hotspot: 4,
      fallback: "/static/images/serverbox/sb-s2-rear.jpg",
    },
  ];

  let activeChapter = 0;
  let manualOrbit = false;
  let manualExplode = false;
  let curRx = CHAPTERS[0].rx;
  let curRy = CHAPTERS[0].ry;
  let curLid = 0;
  let targetRx = CHAPTERS[0].rx;
  let targetRy = CHAPTERS[0].ry;
  let targetLid = 0;

  function setChapterUI(idx) {
    const ch = CHAPTERS[idx];
    if (!ch) return;
    if (stepEl) stepEl.textContent = ch.step;
    if (titleEl) titleEl.textContent = ch.title;
    if (descEl) descEl.textContent = ch.desc;
    if (fallbackAngleImg) {
      fallbackAngleImg.src = ch.fallback;
      fallbackAngleImg.alt = ch.title;
    }

    document.querySelectorAll(".chapter-pill").forEach((b) => {
      b.classList.toggle("is-active", Number(b.getAttribute("data-chapter-btn")) === idx);
    });
    document.querySelectorAll(".hotspot-card").forEach((b) => {
      b.classList.toggle("is-active", Number(b.getAttribute("data-chapter-btn")) === ch.hotspot);
    });
  }

  function lerp(a, b, t) {
    return a + (b - a) * t;
  }

  function getScrollTargets(progress) {
    // Interpolate smoothly across 5 chapters (0.0 -> 1.0)
    const segs = CHAPTERS.length - 1;
    const scaled = Math.max(0, Math.min(segs, progress * segs));
    const i = Math.min(segs - 1, Math.floor(scaled));
    const frac = scaled - i;
    // Smoothstep easing for graceful stops around each face
    const s = frac * frac * (3 - 2 * frac);
    const a = CHAPTERS[i];
    const b = CHAPTERS[i + 1];
    return {
      rx: lerp(a.rx, b.rx, s),
      ry: lerp(a.ry, b.ry, s),
      lid: lerp(a.lid, b.lid, s),
      chapter: Math.round(scaled),
    };
  }

  function updateFromScroll() {
    const docMax = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    if (progressRail) {
      progressRail.style.width = `${(window.scrollY / docMax) * 100}%`;
    }

    // Subtle hero parallax
    if (heroImg && !prefersReducedMotion) {
      const heroY = Math.min(1, window.scrollY / window.innerHeight);
      heroImg.style.setProperty("--hero-parallax", `${heroY * 42}px`);
      heroImg.style.setProperty("--hero-scale", `${1 - heroY * 0.05}`);
    }

    if (!revealSection || prefersReducedMotion || manualOrbit) return;

    const rect = revealSection.getBoundingClientRect();
    const scrollable = Math.max(1, rect.height - window.innerHeight);
    const progress = Math.max(0, Math.min(1, -rect.top / scrollable));
    const targets = getScrollTargets(progress);

    targetRx = targets.rx;
    targetRy = targets.ry;
    targetLid = manualExplode ? 132 : targets.lid;

    if (targets.chapter !== activeChapter) {
      activeChapter = targets.chapter;
      setChapterUI(activeChapter);
    }
  }

  function tick3D() {
    if (chassis && !prefersReducedMotion) {
      curRx = lerp(curRx, targetRx, 0.14);
      curRy = lerp(curRy, targetRy, 0.14);
      curLid = lerp(curLid, targetLid, 0.14);
      chassis.style.setProperty("--rx", `${curRx.toFixed(2)}deg`);
      chassis.style.setProperty("--ry", `${curRy.toFixed(2)}deg`);
      chassis.style.setProperty("--lid-lift", `${curLid.toFixed(1)}px`);
      chassis.classList.toggle("is-exploded", curLid > 42);
      if (shadow) {
        const sScale = 0.88 + Math.abs(Math.cos((curRy * Math.PI) / 180)) * 0.18;
        shadow.style.transform = `translateY(${130 + curLid * 0.06}px) scaleX(${sScale.toFixed(2)})`;
      }
    }
    window.requestAnimationFrame(tick3D);
  }

  if (chassis) {
    setChapterUI(0);
    window.addEventListener("scroll", updateFromScroll, { passive: true });
    window.addEventListener("resize", updateFromScroll, { passive: true });
    updateFromScroll();
    if (!prefersReducedMotion) {
      window.requestAnimationFrame(tick3D);
    }
  }

  // Jump to chapter buttons (works with scroll AND reduced motion!)
  function jumpToChapter(idx) {
    const ch = CHAPTERS[idx];
    if (!ch) return;
    activeChapter = idx;
    setChapterUI(idx);

    if (prefersReducedMotion) return;

    manualOrbit = false;
    if (resetBtn) resetBtn.hidden = true;
    targetRx = ch.rx;
    targetRy = ch.ry;
    targetLid = manualExplode ? 132 : ch.lid;

    if (revealSection) {
      const top = revealSection.offsetTop;
      const scrollable = Math.max(0, revealSection.offsetHeight - window.innerHeight);
      const frac = idx / (CHAPTERS.length - 1);
      window.scrollTo({ top: top + scrollable * frac, behavior: "smooth" });
    }
  }

  document.querySelectorAll("[data-chapter-btn]").forEach((btn) => {
    btn.addEventListener("click", () => {
      jumpToChapter(Number(btn.getAttribute("data-chapter-btn")) || 0);
    });
  });

  // Manual Explode Top Lid toggle
  if (explodeBtn) {
    explodeBtn.addEventListener("click", () => {
      manualExplode = !manualExplode;
      explodeBtn.setAttribute("aria-pressed", manualExplode ? "true" : "false");
      explodeBtn.textContent = manualExplode ? "Close Top Lid" : "Explode Top Lid";
      if (manualExplode) {
        targetLid = 132;
        if (!manualOrbit && targetRx > -32) targetRx = -46;
      } else {
        targetLid = CHAPTERS[activeChapter]?.lid || 0;
      }
    });
  }

  // Free Drag / Touch Orbit on the 3D viewport
  if (viewport && !prefersReducedMotion) {
    let dragging = false;
    let startX = 0;
    let startY = 0;
    let baseRx = 0;
    let baseRy = 0;

    viewport.addEventListener("pointerdown", (e) => {
      dragging = true;
      manualOrbit = true;
      if (resetBtn) resetBtn.hidden = false;
      startX = e.clientX;
      startY = e.clientY;
      baseRx = targetRx;
      baseRy = targetRy;
      viewport.classList.add("is-dragging");
      viewport.setPointerCapture(e.pointerId);
    });

    viewport.addEventListener("pointermove", (e) => {
      if (!dragging) return;
      const dx = e.clientX - startX;
      const dy = e.clientY - startY;
      targetRy = baseRy + dx * 0.45;
      targetRx = Math.max(-75, Math.min(20, baseRx - dy * 0.35));
    });

    const endDrag = () => {
      dragging = false;
      viewport.classList.remove("is-dragging");
    };
    viewport.addEventListener("pointerup", endDrag);
    viewport.addEventListener("pointercancel", endDrag);

    // Keyboard stepping inside 3D viewport
    viewport.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") {
        e.preventDefault();
        jumpToChapter((activeChapter + 1) % CHAPTERS.length);
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        jumpToChapter((activeChapter - 1 + CHAPTERS.length) % CHAPTERS.length);
      }
    });
  }

  if (resetBtn) {
    resetBtn.addEventListener("click", () => {
      manualOrbit = false;
      resetBtn.hidden = true;
      updateFromScroll();
    });
  }

  // ---------------------------------------------------------------------------
  // 4. Specification Model Tabs
  // ---------------------------------------------------------------------------
  document.querySelectorAll("[data-spec-tab]").forEach((tab) => {
    tab.addEventListener("click", () => {
      const id = tab.getAttribute("data-spec-tab");
      document.querySelectorAll("[data-spec-tab]").forEach((t) => {
        const active = t === tab;
        t.classList.toggle("is-active", active);
        t.setAttribute("aria-selected", active ? "true" : "false");
      });
      document.querySelectorAll("[data-spec-panel]").forEach((p) => {
        p.hidden = p.getAttribute("data-spec-panel") !== id;
      });
    });
  });

  // ---------------------------------------------------------------------------
  // 5. Side-by-Side Comparison Matrix
  // ---------------------------------------------------------------------------
  const compareContainer = document.getElementById("compare-table-container");
  const diffOnlyToggle = document.getElementById("diff-only-toggle");
  const compareCheckboxes = Array.from(document.querySelectorAll("[data-compare-check]"));

  const CMP_ROWS = [
    ["Form Factor", (m) => m.summary.form_factor],
    ["Processor", (m) => m.summary.processor],
    ["Memory", (m) => m.summary.memory],
    ["Storage", (m) => m.summary.storage],
    ["Networking", (m) => m.summary.networking],
    ["Power", (m) => m.summary.power],
    ["Intended Workload", (m) => m.summary.workload],
    ["Sample Lead Time", (m) => m.lead_time],
    ["Starting Sample Price", (m) => m.price_display],
  ];

  function renderCompare() {
    if (!compareContainer) return;
    const selected = compareCheckboxes
      .filter((cb) => cb.checked)
      .map((cb) => modelById.get(cb.value))
      .filter(Boolean);

    if (!selected.length) {
      compareContainer.innerHTML = `<div style="padding:2rem;text-align:center;color:var(--muted);">Select at least one model above to view comparison specs.</div>`;
      return;
    }

    const diffOnly = Boolean(diffOnlyToggle && diffOnlyToggle.checked);
    const headerCells = selected
      .map(
        (m) => `<th>
          <div style="font-size:1rem;">${escapeHtml(m.name)}</div>
          <div class="mono" style="font-size:0.72rem;color:var(--muted);font-weight:500;margin-top:2px;">${escapeHtml(m.sku)} &middot; ${escapeHtml(m.tier)}</div>
          <button type="button" class="btn btn-outline btn-sm" style="margin-top:0.6rem;" data-load-config="${escapeHtml(m.id)}">Configure</button>
        </th>`
      )
      .join("");

    const bodyRows = CMP_ROWS.map(([label, getter]) => {
      const vals = selected.map((m) => getter(m));
      const isDiff = selected.length > 1 && new Set(vals).size > 1;
      const cls = isDiff ? "is-diff" : "is-same" + (diffOnly ? " is-hidden" : "");
      return `<tr class="${cls}"><th scope="row">${escapeHtml(label)}</th>${vals.map((v) => `<td>${escapeHtml(v)}</td>`).join("")}</tr>`;
    }).join("");

    compareContainer.innerHTML = `<table class="cmp-table"><thead><tr><th>Specification</th>${headerCells}</tr></thead><tbody>${bodyRows}</tbody></table>`;
  }

  compareCheckboxes.forEach((cb) => {
    cb.addEventListener("change", () => {
      const checked = compareCheckboxes.filter((c) => c.checked);
      if (checked.length > 3) {
        cb.checked = false;
        return;
      }
      renderCompare();
    });
  });
  if (diffOnlyToggle) diffOnlyToggle.addEventListener("change", renderCompare);
  renderCompare();

  // ---------------------------------------------------------------------------
  // 6. Live Server Box Configurator
  // ---------------------------------------------------------------------------
  const modelSelect = document.getElementById("cfg-model-select");
  const modelHeading = document.getElementById("cfg-model-heading");
  const groupsRoot = document.getElementById("cfg-groups-root");
  const deployRoot = document.getElementById("cfg-deploy-root");
  const warrantyRoot = document.getElementById("cfg-warranty-root");
  const qtyInput = document.getElementById("cfg-qty");
  const totalPriceEl = document.getElementById("cfg-total-price");
  const priceCaptionEl = document.getElementById("cfg-price-caption");
  const monthlyLineEl = document.getElementById("cfg-monthly-line");
  const coresStatEl = document.getElementById("cfg-stat-cores");
  const wattsStatEl = document.getElementById("cfg-stat-watts");
  const uStatEl = document.getElementById("cfg-stat-u");
  const alertsEl = document.getElementById("cfg-alerts");
  const summaryLinesEl = document.getElementById("cfg-summary-lines");
  const cfgQuoteBtn = document.getElementById("cfg-quote-btn");

  const GROUP_LABELS = {
    gpu: "GPU Accelerators",
    cpu: "Processor",
    ram: "ECC Memory",
    storage: "Storage Drives",
    network: "Networking",
    psu: "Power Supply",
  };

  let curModel = modelById.get("s2-core") || models[0];
  let selection = {};
  let selDeploy = deployments[0]?.id || "ship";
  let selWarranty = warranties[0]?.id || "std-3";
  let cfgQty = 1;

  function initModelSelection(model) {
    curModel = model;
    selection = {};
    Object.entries(model.config || {}).forEach(([k, opts]) => {
      if (opts && opts.length) selection[k] = opts[0].id;
    });
    if (modelSelect) modelSelect.value = model.id;
    if (modelHeading) modelHeading.textContent = model.name;
    renderConfigGroups();
    updateConfigTotals();
  }

  function renderOptionList(container, groupName, opts, currentValue, extraSub) {
    if (!container) return;
    container.innerHTML = opts
      .map((o) => {
        const active = o.id === currentValue;
        const deltaTxt =
          o.delta === 0
            ? "Included"
            : o.delta > 0
            ? `+${fmtUSD(o.delta)}`
            : `-${fmtUSD(-o.delta)}`;
        const subHtml = extraSub ? extraSub(o) : "";
        return `
          <label class="cfg-opt ${active ? "is-selected" : ""}">
            <span class="cfg-opt__left">
              <input type="radio" name="opt_${escapeHtml(groupName)}" value="${escapeHtml(o.id)}" data-cfg-group="${escapeHtml(groupName)}" ${active ? "checked" : ""} />
              <span>
                <span style="display:block;">${escapeHtml(o.label)}</span>
                ${subHtml}
              </span>
            </span>
            <span class="cfg-opt__price">${escapeHtml(deltaTxt)}</span>
          </label>`;
      })
      .join("");
  }

  function renderConfigGroups() {
    if (!groupsRoot || !curModel) return;
    groupsRoot.innerHTML = "";
    Object.entries(curModel.config || {}).forEach(([k, opts]) => {
      const wrap = document.createElement("div");
      wrap.className = "cfg-group";
      wrap.innerHTML = `<span class="cfg-group__label">${escapeHtml(GROUP_LABELS[k] || k)}</span><div class="cfg-options"></div>`;
      renderOptionList(wrap.querySelector(".cfg-options"), k, opts, selection[k]);
      groupsRoot.appendChild(wrap);
    });

    const units = Math.max(1, Number(curModel.rack_units) || 1);
    renderOptionList(deployRoot, "__deploy", deployments, selDeploy, (d) =>
      d.monthly_per_u
        ? `<span style="display:block;font-size:0.74rem;color:var(--muted);font-weight:400;">${escapeHtml(d.note)} (+${fmtUSD(d.monthly_per_u * units)}/mo)</span>`
        : `<span style="display:block;font-size:0.74rem;color:var(--muted);font-weight:400;">${escapeHtml(d.note)}</span>`
    );
    renderOptionList(warrantyRoot, "__warranty", warranties, selWarranty, (w) =>
      `<span style="display:block;font-size:0.74rem;color:var(--muted);font-weight:400;">${escapeHtml(w.note)}</span>`
    );
  }

  function computeConfig() {
    let unitPrice = Number(curModel.base_price) || 0;
    let watts = Number(curModel.metrics?.base_watts) || 0;
    let cores = Number(curModel.metrics?.base_cores) || 0;
    const lines = [];

    Object.entries(curModel.config || {}).forEach(([k, opts]) => {
      const chosen = opts.find((o) => o.id === selection[k]) || opts[0];
      if (!chosen) return;
      unitPrice += Number(chosen.delta) || 0;
      watts += Number(chosen.watts) || 0;
      if (typeof chosen.cores === "number") cores = chosen.cores;
      lines.push({ label: GROUP_LABELS[k] || k, value: chosen.label });
    });

    const dep = deployments.find((d) => d.id === selDeploy);
    let unitMonthly = 0;
    if (dep) {
      unitPrice += Number(dep.delta) || 0;
      unitMonthly = dep.monthly_per_u ? dep.monthly_per_u * Math.max(1, Number(curModel.rack_units) || 1) : 0;
      lines.push({ label: "Deployment", value: dep.label });
    }

    const war = warranties.find((w) => w.id === selWarranty);
    if (war) {
      unitPrice += Number(war.delta) || 0;
      lines.push({ label: "Warranty", value: war.label });
    }

    const issues = (curModel.compat_rules || []).filter((rule) =>
      Object.entries(rule.when || {}).every(([field, allowed]) => allowed.includes(selection[field]))
    );

    return {
      totalPrice: unitPrice * cfgQty,
      totalMonthly: unitMonthly * cfgQty,
      watts,
      cores,
      lines,
      issues,
    };
  }

  function updateConfigTotals() {
    if (!curModel) return;
    const res = computeConfig();
    const prefix = curModel.pricing_mode === "quote" ? "Est. " : "";
    if (totalPriceEl) totalPriceEl.textContent = prefix + fmtUSD(res.totalPrice);
    if (priceCaptionEl) {
      priceCaptionEl.textContent =
        curModel.pricing_mode === "quote"
          ? `Estimated Quote Build (×${cfgQty})`
          : `Configured Sample Build (×${cfgQty})`;
    }
    if (monthlyLineEl) {
      if (res.totalMonthly > 0) {
        monthlyLineEl.hidden = false;
        monthlyLineEl.textContent = `+ ${fmtUSD(res.totalMonthly)} / mo hosting estimate`;
      } else {
        monthlyLineEl.hidden = true;
      }
    }
    if (coresStatEl) coresStatEl.textContent = `${res.cores}C`;
    if (wattsStatEl) wattsStatEl.textContent = `~${res.watts}W`;
    if (uStatEl) uStatEl.textContent = curModel.rack_units > 0 ? `${curModel.rack_units}U` : "Tower";

    if (summaryLinesEl) {
      summaryLinesEl.innerHTML = res.lines
        .map((l) => `<div class="cfg-line"><span>${escapeHtml(l.label)}</span><strong>${escapeHtml(l.value)}</strong></div>`)
        .join("");
    }

    if (alertsEl) {
      if (!res.issues.length) {
        alertsEl.innerHTML = `<div class="alert alert--ok"><strong>Compatibility verified:</strong> Selected components fit chassis power and cooling limits.</div>`;
      } else {
        alertsEl.innerHTML = res.issues
          .map((iss) => {
            const cls = iss.severity === "error" ? "alert--error" : "alert--warn";
            const fix = iss.fix_field
              ? `<div style="margin-top:0.5rem;"><button type="button" class="btn btn-ghost-dark btn-sm" data-fix-field="${escapeHtml(iss.fix_field)}" data-fix-value="${escapeHtml(iss.fix_value)}">${escapeHtml(iss.fix_label)}</button></div>`
              : "";
            return `<div class="alert ${cls}" role="alert">${escapeHtml(iss.message)}${fix}</div>`;
          })
          .join("");
      }
    }

    if (cfgQuoteBtn) {
      cfgQuoteBtn.disabled = res.issues.some((i) => i.severity === "error");
    }
  }

  document.body.addEventListener("change", (e) => {
    const input = e.target;
    if (input.matches && input.matches("input[data-cfg-group]")) {
      const grp = input.getAttribute("data-cfg-group");
      if (grp === "__deploy") selDeploy = input.value;
      else if (grp === "__warranty") selWarranty = input.value;
      else selection[grp] = input.value;
      renderConfigGroups();
      updateConfigTotals();
    }
  });

  if (alertsEl) {
    alertsEl.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-fix-field]");
      if (!btn) return;
      selection[btn.getAttribute("data-fix-field")] = btn.getAttribute("data-fix-value");
      renderConfigGroups();
      updateConfigTotals();
    });
  }

  if (modelSelect) {
    modelSelect.addEventListener("change", () => {
      const m = modelById.get(modelSelect.value);
      if (m) initModelSelection(m);
    });
  }

  if (qtyInput) {
    qtyInput.addEventListener("input", () => {
      cfgQty = Math.max(1, Math.min(50, Number(qtyInput.value) || 1));
      updateConfigTotals();
    });
  }

  // Deep-link buttons ("Configure S4 Vault", Solution cards, Specs panels)
  document.body.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-load-config]");
    if (!btn) return;
    const m = modelById.get(btn.getAttribute("data-load-config"));
    if (m) {
      initModelSelection(m);
      const sec = document.getElementById("configure");
      if (sec) sec.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  });

  if (curModel) initModelSelection(curModel);

  // ---------------------------------------------------------------------------
  // 7. FAQ Accordion
  // ---------------------------------------------------------------------------
  document.querySelectorAll(".accordion__btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const expanded = btn.getAttribute("aria-expanded") === "true";
      const panel = document.getElementById(btn.getAttribute("aria-controls"));
      btn.setAttribute("aria-expanded", expanded ? "false" : "true");
      if (panel) panel.hidden = expanded;
    });
  });

  // ---------------------------------------------------------------------------
  // 8. Sample Warranty Serial Lookup
  // ---------------------------------------------------------------------------
  const warrantyForm = document.getElementById("warranty-form");
  const warrantyInput = document.getElementById("warranty-serial");
  const warrantyOutput = document.getElementById("warranty-output");

  if (warrantyForm && warrantyInput && warrantyOutput) {
    warrantyForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const serial = (warrantyInput.value || "").trim();
      if (!serial) {
        warrantyOutput.innerHTML = `<div style="padding:0.75rem 1rem;border-radius:10px;background:var(--warn-bg);color:var(--warn-fg);font-size:0.86rem;">Enter a sample serial number such as <code>SB-S2-001</code>.</div>`;
        warrantyInput.focus();
        return;
      }
      try {
        const res = await fetch("/api/warranty?serial=" + encodeURIComponent(serial));
        const data = await res.json();
        if (!res.ok || !data.found) {
          warrantyOutput.innerHTML = `<div style="padding:0.75rem 1rem;border-radius:10px;background:var(--danger-bg);color:var(--danger-fg);font-size:0.86rem;">${escapeHtml(data.error || "Serial not found.")}</div>`;
          return;
        }
        const r = data.record;
        const ok = r.status === "Active";
        warrantyOutput.innerHTML = `
          <div style="background:var(--white);border:1px solid var(--line);border-radius:12px;padding:1rem 1.25rem;display:flex;flex-wrap:wrap;justify-content:space-between;gap:1rem;align-items:center;">
            <div>
              <div class="mono" style="font-size:0.75rem;color:var(--muted);">${escapeHtml(r.serial)} &middot; Sample Record</div>
              <strong style="font-size:1.02rem;color:var(--ink);">${escapeHtml(r.model)} — ${escapeHtml(r.plan)}</strong>
              <div style="font-size:0.83rem;color:var(--body);margin-top:2px;">${escapeHtml(r.window)} &middot; ${escapeHtml(r.qa)}</div>
            </div>
            <span style="padding:0.3rem 0.7rem;border-radius:999px;font-size:0.75rem;font-weight:700;background:${ok ? "var(--success-bg)" : "var(--warn-bg)"};color:${ok ? "var(--success-fg)" : "var(--warn-fg)"};">${escapeHtml(r.status)}</span>
          </div>`;
      } catch (_err) {
        warrantyOutput.innerHTML = `<div style="padding:0.75rem 1rem;border-radius:10px;background:var(--danger-bg);color:var(--danger-fg);font-size:0.86rem;">Unable to check warranty right now.</div>`;
      }
    });

    document.querySelectorAll("[data-try-serial]").forEach((btn) => {
      btn.addEventListener("click", () => {
        warrantyInput.value = btn.getAttribute("data-try-serial");
        warrantyForm.dispatchEvent(new Event("submit"));
      });
    });
  }

  // ---------------------------------------------------------------------------
  // 9. Accessible Quote / Sales Modal & Lightbox
  // ---------------------------------------------------------------------------
  const quoteModal = document.getElementById("quote-modal");
  const lightboxModal = document.getElementById("lightbox-modal");
  const quoteForm = document.getElementById("quote-form");
  const quoteConfirm = document.getElementById("quote-confirmation");
  let lastFocus = null;

  function openModal(backdrop) {
    if (!backdrop) return;
    lastFocus = document.activeElement;
    backdrop.hidden = false;
    document.body.style.overflow = "hidden";
    const closeBtn = backdrop.querySelector(".modal__close");
    if (closeBtn) closeBtn.focus();
  }

  function closeAllModals() {
    [quoteModal, lightboxModal].forEach((m) => {
      if (m) m.hidden = true;
    });
    document.body.style.overflow = "";
    if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus();
  }

  function openQuoteWithConfig(intent, configText) {
    if (!quoteForm || !quoteConfirm) return;
    quoteForm.hidden = false;
    quoteConfirm.hidden = true;
    quoteForm.querySelectorAll("[data-err]").forEach((e) => (e.textContent = ""));
    quoteForm.querySelectorAll("[aria-invalid]").forEach((e) => e.removeAttribute("aria-invalid"));

    const isSales = intent === "sales";
    document.getElementById("qf-intent").value = isSales ? "sales" : "quote";
    document.getElementById("quote-modal-eyebrow").textContent = isSales ? "Sales Engineering" : "Sample Quote Request";
    document.getElementById("quote-modal-title").textContent = isSales ? "Talk to Sales" : "Request a Quote";
    document.getElementById("qf-config").value = configText || "";
    openModal(quoteModal);
  }

  document.body.addEventListener("click", (e) => {
    const qBtn = e.target.closest("[data-open-quote]");
    if (qBtn) {
      const intent = qBtn.getAttribute("data-intent") || "quote";
      const modelName = qBtn.getAttribute("data-model-name");
      const text = modelName ? `Inquiry for: ${modelName} (sample catalog)` : "";
      openQuoteWithConfig(intent, text);
      return;
    }

    const lbBtn = e.target.closest("[data-lightbox-src]");
    if (lbBtn && lightboxModal) {
      document.getElementById("lightbox-title").textContent = lbBtn.getAttribute("data-lightbox-title") || "Server Box View";
      const img = document.getElementById("lightbox-img");
      img.src = lbBtn.getAttribute("data-lightbox-src");
      img.alt = lbBtn.getAttribute("data-lightbox-title") || "";
      openModal(lightboxModal);
      return;
    }

    if (e.target.closest("[data-close-modal]") || e.target === quoteModal || e.target === lightboxModal) {
      closeAllModals();
    }
  });

  if (cfgQuoteBtn) {
    cfgQuoteBtn.addEventListener("click", () => {
      const res = computeConfig();
      const summaryText =
        `${curModel.name} (${curModel.sku}) × ${cfgQty}\n` +
        res.lines.map((l) => `- ${l.label}: ${l.value}`).join("\n") +
        `\nSample total: ${fmtUSD(res.totalPrice)}` +
        (res.totalMonthly > 0 ? ` + ${fmtUSD(res.totalMonthly)}/mo hosting` : "");
      openQuoteWithConfig("quote", summaryText);
    });
  }

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeAllModals();
  });

  if (quoteForm && quoteConfirm) {
    quoteForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      quoteForm.querySelectorAll("[data-err]").forEach((el) => (el.textContent = ""));
      quoteForm.querySelectorAll("[aria-invalid]").forEach((el) => el.removeAttribute("aria-invalid"));

      const name = (quoteForm.name.value || "").trim();
      const email = (quoteForm.email.value || "").trim();
      const company = (quoteForm.company.value || "").trim();
      const consent = quoteForm.consent.checked;
      const clientErrs = {};
      if (name.length < 2) clientErrs.name = "Please enter your full name.";
      if (!email || !EMAIL_RE.test(email)) clientErrs.email = "Please enter a valid work email.";
      if (company.length < 2) clientErrs.company = "Please enter your company or team name.";
      if (!consent) clientErrs.consent = "Please confirm this is a sample local request.";

      const keys = Object.keys(clientErrs);
      if (keys.length) {
        keys.forEach((k) => {
          const inp = quoteForm.querySelector(`[name="${k}"]`);
          const err = quoteForm.querySelector(`[data-err="${k}"]`);
          if (inp) inp.setAttribute("aria-invalid", "true");
          if (err) err.textContent = clientErrs[k];
        });
        quoteForm.querySelector(`[name="${keys[0]}"]`)?.focus();
        return;
      }

      const submitBtn = document.getElementById("qf-submit");
      submitBtn.disabled = true;
      submitBtn.textContent = "Submitting…";

      try {
        const res = await fetch("/api/quote", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            name,
            email,
            company,
            intent: quoteForm.intent.value,
            config_text: quoteForm.config_text.value,
            notes: quoteForm.notes.value,
            consent,
          }),
        });
        const data = await res.json();
        if (!res.ok || !data.ok) {
          Object.entries(data.errors || {}).forEach(([k, v]) => {
            const err = quoteForm.querySelector(`[data-err="${k}"]`);
            if (err) err.textContent = v;
          });
          submitBtn.disabled = false;
          submitBtn.textContent = "Submit Sample Request";
          return;
        }
        quoteForm.hidden = true;
        quoteConfirm.hidden = false;
        quoteConfirm.innerHTML = `
          <div style="text-align:left;display:grid;gap:0.9rem;">
            <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;">
              <span style="padding:0.28rem 0.7rem;border-radius:999px;background:var(--success-bg);color:var(--success-fg);font-size:0.75rem;font-weight:700;">Confirmed (Sample)</span>
              <span class="mono" style="padding:0.3rem 0.65rem;border-radius:6px;background:var(--obsidian);color:#fff;font-size:0.8rem;">${escapeHtml(data.reference)}</span>
            </div>
            <h3 style="font-size:1.3rem;">Thank you, ${escapeHtml(data.summary.name)}.</h3>
            <p style="font-size:0.9rem;color:var(--body);">${escapeHtml(data.message)}</p>
            <div style="border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:0.75rem 0;font-size:0.84rem;display:grid;gap:0.3rem;">
              <div><strong>Company:</strong> ${escapeHtml(data.summary.company)}</div>
              <div><strong>Email:</strong> ${escapeHtml(data.summary.email)}</div>
              <div><strong>Request:</strong> ${escapeHtml(data.summary.intent)}</div>
              <div><strong>Response expectation:</strong> ${escapeHtml(data.summary.expected_response)}</div>
            </div>
            <div style="display:flex;gap:0.6rem;flex-wrap:wrap;">
              <button type="button" class="btn btn-outline btn-sm" onclick="window.print()">Print Summary</button>
              <button type="button" class="btn btn-dark btn-sm" data-close-modal>Done</button>
            </div>
          </div>`;
      } catch (_err) {
        submitBtn.disabled = false;
        submitBtn.textContent = "Submit Sample Request";
      }
    });
  }
})();
