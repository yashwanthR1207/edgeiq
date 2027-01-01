/**
 * Server Box — Interactive Product Media Tabs & Front/Rear SVG Callouts
 */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", () => {
    const tabs = document.querySelectorAll("[data-media-tab]");
    const panels = document.querySelectorAll("[data-media-panel]");

    tabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        const target = tab.getAttribute("data-media-tab");
        tabs.forEach((t) => {
          const active = t === tab;
          t.classList.toggle("is-active", active);
          t.setAttribute("aria-selected", active ? "true" : "false");
        });
        panels.forEach((p) => {
          p.hidden = p.getAttribute("data-media-panel") !== target;
        });
      });
    });

    // Link callout buttons with SVG markers
    document.querySelectorAll("[data-diagram-root]").forEach((root) => {
      const callouts = root.querySelectorAll("[data-callout-btn]");
      const markers = root.querySelectorAll("[data-callout-marker]");

      function activate(id) {
        callouts.forEach((c) => {
          const on = c.getAttribute("data-callout-btn") === id;
          c.classList.toggle("is-active", on);
          c.setAttribute("aria-pressed", on ? "true" : "false");
        });
        markers.forEach((m) => {
          const on = m.getAttribute("data-callout-marker") === id;
          m.classList.toggle("is-active", on);
          const circle = m.querySelector("circle");
          if (circle) {
            circle.setAttribute("fill", on ? "#0066FF" : "#0B1320");
            circle.setAttribute("r", on ? "13" : "11");
          }
        });
      }

      callouts.forEach((c) => {
        c.addEventListener("click", () => activate(c.getAttribute("data-callout-btn")));
        c.addEventListener("mouseenter", () => activate(c.getAttribute("data-callout-btn")));
      });

      markers.forEach((m) => {
        m.style.cursor = "pointer";
        m.addEventListener("click", () => activate(m.getAttribute("data-callout-marker")));
      });

      if (callouts.length) {
        activate(callouts[0].getAttribute("data-callout-btn"));
      }
    });
  });
})();
