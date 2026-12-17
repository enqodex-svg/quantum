/* Enqodex Quantum — local lesson completion and path progress. */
(function () {
  "use strict";

  var KEY = "enqodex-quantum-progress";

  function load() {
    try {
      var raw = localStorage.getItem(KEY);
      var data = raw ? JSON.parse(raw) : {};
      return data.lessons && typeof data.lessons === "object" ? data.lessons : {};
    } catch (error) {
      return {};
    }
  }

  function save(lessons) {
    try {
      localStorage.setItem(KEY, JSON.stringify({ lessons: lessons, updated: new Date().toISOString() }));
    } catch (error) {
      // Storage can be unavailable; the in-memory state still works for the session.
    }
  }

  var completed = load();

  function sync() {
    document.querySelectorAll("[data-lesson-complete]").forEach(function (button) {
      var slug = button.getAttribute("data-lesson-complete");
      var done = Boolean(completed[slug]);
      button.setAttribute("aria-pressed", done ? "true" : "false");
      button.textContent = done ? "Completed" : "Mark lesson complete";
      button.classList.toggle("is-complete", done);
    });

    document.querySelectorAll("[data-lesson-state]").forEach(function (item) {
      var slug = item.getAttribute("data-lesson-state");
      var done = Boolean(completed[slug]);
      item.textContent = done ? "Completed" : "Not completed";
      item.classList.toggle("is-complete", done);
    });

    document.querySelectorAll("[data-path-block]").forEach(function (block) {
      var slugs = (block.getAttribute("data-path-lessons") || "").split(",").filter(Boolean);
      var count = slugs.filter(function (slug) { return Boolean(completed[slug]); }).length;
      var label = block.querySelector("[data-path-progress-label]");
      var fill = block.querySelector("[data-path-progress]");
      if (label) label.textContent = count + "/" + slugs.length + " completed";
      if (fill) fill.style.width = (slugs.length ? (count / slugs.length) * 100 : 0) + "%";
    });
  }

  document.querySelectorAll("[data-lesson-complete]").forEach(function (button) {
    button.addEventListener("click", function () {
      var slug = button.getAttribute("data-lesson-complete");
      if (completed[slug]) {
        delete completed[slug];
      } else {
        completed[slug] = new Date().toISOString();
      }
      save(completed);
      sync();
    });
  });

  sync();
})();