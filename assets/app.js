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

    // Skip link: move focus to the main landmark, not just the fragment.
    var skipLink = document.querySelector(".skip-link");
    if (skipLink) {
      skipLink.addEventListener("click", function (event) {
        event.preventDefault();
        var main = document.getElementById("main");
        if (main) main.focus();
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
      bookmarks = bookmarks.filter(Boolean).map(function (item) {
        return typeof item === "string" ? { title: item, url: item } : item;
      });

      function isActive() {
        return bookmarks.some(function (item) {
          return item.title === title || item.url === window.location.pathname;
        });
      }

      function sync() {
        var active = isActive();
        button.setAttribute("aria-pressed", active ? "true" : "false");
        button.innerHTML = active
          ? '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 3h12v18l-6-4-6 4V3Z"/></svg> Bookmarked'
          : '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 3h12v18l-6-4-6 4V3Z"/></svg> Bookmark';
      }

      button.addEventListener("click", function () {
        if (isActive()) {
          bookmarks = bookmarks.filter(function (item) {
            return !(item.title === title || item.url === window.location.pathname);
          });
        } else {
          bookmarks.push({ title: title, url: window.location.pathname });
        }
        try {
          localStorage.setItem(key, JSON.stringify(bookmarks));
        } catch (error) {
          // Storage can be unavailable; the bookmark still works for this click.
        }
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
          var nodeIds = Object.keys(nodes).filter(function (key) {
            return nodes[key] && nodes[key].kind;
          });

          var showNode = function (name) {
                      var node = nodes[name];
                      if (!node) return;
                      var badgeClass = node.tone || "blue";
                      mapInfo.innerHTML =
                        '<span class="badge ' + badgeClass + '">' + node.kind + '</span>' +
                        '<h2>' + node.name + '</h2>' +
                        '<p>' + node.description + '</p>' +
                        '<div class="badge-row">' +
                        (node.links || []).map(function (link) {
                          return '<a class="badge" href="' + link.url + '">' + link.label + '</a>';
                        }).join("") +
                        '</div>';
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
          });
          if (nodes.default) showNode(nodes.default);

          var filterButtons = document.querySelectorAll("[data-map-filter]");
          function applyFilter(kind) {
            filterButtons.forEach(function (button) {
              var active = button.getAttribute("data-map-filter") === kind;
              button.classList.toggle("is-active", active);
              button.setAttribute("aria-pressed", active ? "true" : "false");
            });

            document.querySelectorAll("[data-map-node]").forEach(function (nodeEl) {
              var node = nodes[nodeEl.getAttribute("data-map-node")];
              var visible = kind === "all" || (node && node.kind === kind);
              nodeEl.style.display = visible ? "" : "none";
            });

            document.querySelectorAll(".map-edge").forEach(function (edge) {
              var from = nodes[edge.getAttribute("data-from")];
              var to = nodes[edge.getAttribute("data-to")];
              var visible = kind === "all" || (from && from.kind === kind) || (to && to.kind === kind);
              edge.style.display = visible ? "" : "none";
            });

            document.querySelectorAll("#map-list .map-list-item").forEach(function (button) {
              var node = nodes[button.getAttribute("data-map-node")];
              button.style.display = kind === "all" || (node && node.kind === kind) ? "" : "none";
            });
          }

          filterButtons.forEach(function (button) {
            button.addEventListener("click", function () {
              applyFilter(button.getAttribute("data-map-filter"));
            });
          });
          applyFilter("all");

          var listToggle = document.querySelector("[data-map-list-toggle]");
          var mapList = document.getElementById("map-list");
          if (listToggle && mapList) {
            mapList.innerHTML = nodeIds.map(function (key) {
              var node = nodes[key];
              return '<button type="button" class="map-list-item" data-map-node="' + key + '">' +
                "<span>" + node.kind + "</span>" + node.name + "</button>";
            }).join("");

            var activeFilter = document.querySelector("[data-map-filter].is-active");
            applyFilter(activeFilter ? activeFilter.getAttribute("data-map-filter") : "all");

            mapList.addEventListener("click", function (event) {
              var button = event.target.closest("[data-map-node]");
              if (!button) return;
              showNode(button.getAttribute("data-map-node"));
              mapList.hidden = true;
              listToggle.setAttribute("aria-expanded", "false");
              listToggle.textContent = "List view";
            });

            listToggle.addEventListener("click", function () {
              var open = mapList.hidden;
              mapList.hidden = !open;
              listToggle.setAttribute("aria-expanded", open ? "true" : "false");
              listToggle.textContent = open ? "Hide list" : "List view";
            });
          }
        }
  });
})();