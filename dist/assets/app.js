/* Enqodex Quantum — interactions */
(function () {
  "use strict";

  function ready(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn);
    } else {
      fn();
    }
  }

  ready(function () {
    // Mobile navigation
    var menuBtn = document.querySelector(".menu-btn");
    var nav = document.querySelector(".main-nav");
    if (menuBtn && nav) {
      menuBtn.addEventListener("click", function () {
        var open = nav.classList.toggle("open");
        menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      });
      nav.addEventListener("click", function (event) {
        if (event.target.tagName === "A") {
          nav.classList.remove("open");
          menuBtn.setAttribute("aria-expanded", "false");
        }
      });
    }

    // Current year
    var year = document.querySelector("[data-year]");
    if (year) year.textContent = String(new Date().getFullYear());

    // Bookmark toggle (local only; no account backend in Phase 1)
    document.querySelectorAll("[data-bookmark]").forEach(function (button) {
      var title = button.getAttribute("data-bookmark") || document.title;
      var key = "enqodex-quantum-bookmarks";
      var bookmarks = [];
      try {
        bookmarks = JSON.parse(localStorage.getItem(key) || "[]");
      } catch (error) {
        bookmarks = [];
      }
      var ids = bookmarks.map(function (item) { return item.url || item.title; });

      function sync() {
        var active = ids.indexOf(title) !== -1;
        button.setAttribute("aria-pressed", active ? "true" : "false");
        button.innerHTML = active
          ? '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 3h12v18l-6-4-6 4V3Z"/></svg> Bookmarked'
          : '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 3h12v18l-6-4-6 4V3Z"/></svg> Bookmark';
      }

      button.addEventListener("click", function () {
        var index = ids.indexOf(title);
        if (index === -1) {
          bookmarks.push({ title: title, url: window.location.pathname });
        } else {
          bookmarks.splice(index, 1);
        }
        try {
          localStorage.setItem(key, JSON.stringify(bookmarks));
        } catch (error) {
          // Storage can be unavailable; the bookmark still works for this click.
        }
        ids = bookmarks.map(function (item) { return item.url || item.title; });
        sync();
      });

      sync();
    });

    // Search
    var searchInput = document.getElementById("search-input");
    var searchResults = document.getElementById("search-results");
    var searchCount = document.getElementById("search-count");
    if (searchInput && searchResults && window.__SEARCH__) {
      var items = window.__SEARCH__;
      var timer = null;

      function render(query) {
        var q = query.trim().toLowerCase();
        var hits = items.filter(function (item) {
          if (!q) return true;
          var haystack = [item.title, item.category, item.description, (item.keywords || []).join(" ")]
            .join(" ")
            .toLowerCase();
          return haystack.indexOf(q) !== -1;
        }).slice(0, 60);

        if (searchCount) {
          searchCount.textContent = q
            ? hits.length + " result" + (hits.length === 1 ? "" : "s") + " for “" + query.trim() + "”"
            : items.length + " pages in this prototype";
        }

        if (!hits.length) {
          searchResults.innerHTML = '<div class="empty-state">No matches yet. Try “superposition”, “entanglement”, “Bohr”, or “teleportation”.</div>';
          return;
        }

        searchResults.innerHTML = hits.map(function (item) {
          return '<a class="search-result" href="' + item.url + '">' +
            '<span class="category">' + item.category + "</span>" +
            "<h3>" + item.title + "</h3>" +
            "<p>" + item.description + "</p>" +
            "</a>";
        }).join("");
      }

      searchInput.addEventListener("input", function () {
        window.clearTimeout(timer);
        timer = window.setTimeout(function () { render(searchInput.value); }, 90);
      });

      render("");
    }

    // Knowledge map interactions
    var mapInfo = document.getElementById("map-info");
    if (mapInfo && window.MAP_DATA) {
      var nodes = window.MAP_DATA;
      var showNode = function (name) {
        var node = nodes[name];
        if (!node) return;
        mapInfo.innerHTML =
          "<span class=\"badge " + (node.tone || "blue") + "\">" + node.kind + "</span>" +
          "<h2>" + node.name + "</h2>" +
          "<p>" + node.description + "</p>" +
          '<div class="badge-row">' +
          (node.links || []).map(function (link) {
            return '<a class="badge" href="' + link.url + '">' + link.label + "</a>";
          }).join("") +
          "</div>";
      };

      document.querySelectorAll("[data-map-node]").forEach(function (nodeEl) {
        var name = nodeEl.getAttribute("data-map-node");
        nodeEl.addEventListener("click", function () { showNode(name); });
        nodeEl.addEventListener("keydown", function (event) {
          if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            showNode(name);
          }
        });
        if (name === nodes.default) showNode(name);
      });
    }
  });
})();