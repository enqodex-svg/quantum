/* Enqodex Quantum — Phase 4 retrieval tutor and local dashboard. */
(function () {
  "use strict";

  var PROFILE_KEY = "enqodex-quantum-profile";
  var ACTIVITY_KEY = "enqodex-quantum-activity";
  var PROGRESS_KEY = "enqodex-quantum-progress";
  var BOOKMARKS_KEY = "enqodex-quantum-bookmarks";
  var STOP = new Set(("a an and are as at be by for from has have how i if in is it its of on or that the to was were what when where who will with you".split(" ")));

  function ready(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn);
    } else {
      fn();
    }
  }

  function read(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (error) {
      return fallback;
    }
  }

  function write(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
      return true;
    } catch (error) {
      return false;
    }
  }

  function remove(key) {
    try {
      localStorage.removeItem(key);
    } catch (error) {
      // Storage can be unavailable; the UI still works for the session.
    }
  }

  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function dateText(value) {
    if (!value) return "Unknown date";
    var date = new Date(value);
    if (isNaN(date.getTime())) return String(value);
    return date.toLocaleDateString(undefined, { year: "numeric", month: "short", day: "numeric" });
  }

  function initials(name) {
    var parts = String(name || "").trim().split(/\s+/).filter(Boolean);
    if (!parts.length) return "?";
    if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
    return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
  }

  function getProfile() {
    var profile = read(PROFILE_KEY, null);
    return profile && profile.name ? profile : null;
  }

  function getActivity() {
    var activity = read(ACTIVITY_KEY, []);
    return Array.isArray(activity) ? activity : [];
  }

  function getProgress() {
    var progress = read(PROGRESS_KEY, { lessons: {} });
    return progress && progress.lessons && typeof progress.lessons === "object" ? progress : { lessons: {} };
  }

  function getBookmarks() {
    var bookmarks = read(BOOKMARKS_KEY, []);
    return Array.isArray(bookmarks) ? bookmarks : [];
  }

  function isPlainObject(value) {
    return Boolean(value) && typeof value === "object" && !Array.isArray(value);
  }

  function safeUrl(value) {
    if (typeof value !== "string") return null;
    try {
      var url = new URL(value, document.baseURI);
      return url.protocol === "http:" || url.protocol === "https:" ? url.href : null;
    } catch (error) {
      return null;
    }
  }

  function validProfile(profile) {
    return !profile || (isPlainObject(profile) && typeof profile.name === "string");
  }

  function validProgress(progress) {
    if (!progress) return true;
    if (!isPlainObject(progress)) return false;
    if (!progress.lessons) return true;
    return isPlainObject(progress.lessons);
  }

  function validActivity(activity) {
    if (!activity) return true;
    if (!Array.isArray(activity)) return false;
    return activity.every(function (item) { return Boolean(item) && isPlainObject(item); });
  }

  function validBookmarks(bookmarks) {
    if (!bookmarks) return true;
    if (!Array.isArray(bookmarks)) return false;
    return bookmarks.every(function (item) { return typeof item === "string" || isPlainObject(item); });
  }

  function recordActivity(type, payload) {
    var activity = getActivity();
    activity.push(Object.assign({ type: type, date: new Date().toISOString() }, payload));
    if (activity.length > 200) activity = activity.slice(-200);
    write(ACTIVITY_KEY, activity);
    return activity;
  }

  /* ------------------------------------------------------------------ */
  /* Retrieval tutor                                                     */
  /* ------------------------------------------------------------------ */

  function tutorTokens(query) {
    return String(query || "").toLowerCase().match(/[a-z0-9]+/g) || [];
  }

  function scoreTutorEntry(entry, query, tokens) {
    var title = String(entry.title || "").toLowerCase();
    var text = String(entry.text || "").toLowerCase();
    var topics = String((entry.topics || []).join(" ")).toLowerCase();
    var q = String(query || "").toLowerCase().trim();
    var score = 0;

    if (q && title === q) score += 30;
    else if (q && title.indexOf(q) !== -1) score += 12;
    if (q && text.indexOf(q) !== -1) score += 8;

    tokens.forEach(function (token) {
      if (token.length < 2) return;
      if (title.indexOf(token) !== -1) score += 4;
      if (topics.indexOf(token) !== -1) score += 3;
      if (text.indexOf(token) !== -1) score += 1.5;
    });

    if (tokens.length > 1 && tokens.every(function (token) { return text.indexOf(token) !== -1; })) {
      score += 8;
    }
    if (tokens.length > 1 && tokens.every(function (token) { return title.indexOf(token) !== -1; })) {
      score += 6;
    }
    return score;
  }

  function tutorExcerpt(entry, tokens) {
    var text = String(entry.text || "");
    var lower = text.toLowerCase();
    var at = -1;
    tokens.forEach(function (token) {
      if (token.length < 2) return;
      var found = lower.indexOf(token);
      if (found !== -1 && (at === -1 || found < at)) at = found;
    });
    if (at === -1) at = 0;
    var start = Math.max(0, at - 90);
    var end = Math.min(text.length, at + 420);
    return (start > 0 ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
  }

  function tutorCard(entry) {
    return '' +
      '<article class="tutor-answer">' +
        '<div class="badge-row"><span class="badge blue">' + esc(entry.type) + '</span>' +
        (entry.level ? '<span class="badge violet">' + esc(entry.level) + '</span>' : '') +
        '<span class="badge green">Indexed source</span></div>' +
        '<h3><a href="' + esc(entry.url) + '">' + esc(entry.title) + '</a></h3>' +
        '<p>' + esc(tutorExcerpt(entry, entry.tokens || [])) + '</p>' +
        '<a class="card-link" href="' + esc(entry.url) + '">Open source <span class="arrow">→</span></a>' +
      '</article>';
  }

  function initTutor() {
    var form = document.getElementById("tutor-form");
    var input = document.getElementById("tutor-input");
    var log = document.getElementById("tutor-log");
    if (!form || !input || !log || !window.__TUTOR__) return;

    var items = window.__TUTOR__.items || [];
    if (!items.length) {
      log.innerHTML = '<div class="tutor-empty">The tutor index is empty. Rebuild the site with <span class="mono">python3 build.py</span>.</div>';
      return;
    }

    function ask(query) {
      query = String(query || "").trim();
      if (!query) return;
      var tokens = tutorTokens(query).filter(function (token) { return !STOP.has(token); });
      if (!tokens.length) tokens = tutorTokens(query);

      var scored = items.map(function (entry) {
        return { entry: entry, score: scoreTutorEntry(entry, query, tokens) };
      }).filter(function (item) { return item.score > 0; });
      scored.sort(function (a, b) { return b.score - a.score; });

      var best = scored.slice(0, 3);
      var turn = document.createElement("div");
      turn.className = "tutor-turn";
      turn.innerHTML = '<div class="tutor-q">You</div><div class="tutor-a"><strong>Retrieved answer</strong></div>';

      if (!best.length) {
        var fallback = document.createElement("div");
        fallback.className = "tutor-fallback";
        fallback.innerHTML = '<strong>No reliable match.</strong> The tutor only returns excerpts from indexed site content. Try a narrower term such as “superposition”, “entanglement”, “qubit”, or “Bell”.';
        turn.appendChild(fallback);
      } else {
        var answers = document.createElement("div");
        answers.style.display = "grid";
        answers.style.gap = "0.75rem";
        best.forEach(function (item, index) {
          var entry = item.entry;
          var clone = JSON.parse(JSON.stringify(entry));
          clone.tokens = tokens;
          var wrapper = document.createElement("div");
          wrapper.innerHTML = tutorCard(clone);
          if (index > 0) {
            var label = document.createElement("div");
            label.style.marginTop = "0.45rem";
            label.innerHTML = '<span class="text-small mono" style="color:var(--muted-2);">Also relevant</span>';
            wrapper.insertBefore(label, wrapper.firstChild);
          }
          answers.appendChild(wrapper);
        });
        turn.appendChild(answers);
        var note = document.createElement("p");
        note.className = "text-small";
        note.style.color = "var(--muted-2)";
        note.textContent = "These are excerpts from indexed pages. Open the source for the full explanation and context.";
        turn.appendChild(note);
      }
      log.appendChild(turn);
      log.scrollTop = log.scrollHeight;
      input.value = "";
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      ask(input.value);
    });

    Array.prototype.forEach.call(document.querySelectorAll("[data-tutor-query]"), function (button) {
      button.addEventListener("click", function () {
        input.value = button.getAttribute("data-tutor-query") || "";
        ask(input.value);
      });
    });

    var params = new URLSearchParams(window.location.search);
    var initial = params.get("q");
    if (initial) {
      input.value = initial;
      ask(initial);
    }
  }

  /* ------------------------------------------------------------------ */
  /* Local dashboard                                                     */
  /* ------------------------------------------------------------------ */

  function initDashboard() {
    var form = document.getElementById("profile-form");
    if (!form) return;

    var data = window.__DASHBOARD_DATA__ || { lessons: [], quizzes: [], paths: [] };
    var status = document.getElementById("profile-status");
    var dataStatus = document.getElementById("data-status");

    function setStatus(message, ok) {
      if (status) {
        status.textContent = message;
        status.className = "form-status" + (ok ? " is-ok" : message ? " is-warn" : "");
      }
      if (dataStatus) {
        dataStatus.textContent = message;
        dataStatus.className = "form-status" + (ok ? " is-ok" : message ? " is-warn" : "");
      }
    }

    function renderIdentity() {
      var host = document.getElementById("dashboard-identity");
      if (!host) return;
      var profile = getProfile();
      if (!profile) {
        host.innerHTML = '' +
          '<div class="dashboard-avatar" aria-hidden="true">?</div>' +
          '<div><h2>No local profile yet</h2><p>Create a profile below to save a display name and level. Lessons and quiz history remain in this browser.</p></div>' +
          '<div class="badge-row"><span class="badge amber">Browser-local</span></div>';
        return;
      }
      host.innerHTML = '' +
        '<div class="dashboard-avatar" aria-hidden="true">' + esc(initials(profile.name)) + '</div>' +
        '<div><h2>' + esc(profile.name) + '</h2><p>' + esc(profile.level || "Intermediate") + ' · local profile</p></div>' +
        '<div class="badge-row"><span class="badge green">Saved in this browser</span><span class="badge blue">No server login</span></div>';
    }

    function renderStats() {
      var host = document.getElementById("dashboard-stats");
      if (!host) return;
      var progress = getProgress();
      var completed = Object.keys(progress.lessons || {});
      var activity = getActivity();
      var bookmarks = getBookmarks();
      var quizCount = activity.filter(function (item) { return item.type === "quiz"; }).length;
      var assessmentCount = activity.filter(function (item) { return item.type === "assessment"; }).length;
      host.innerHTML = '' +
        '<div class="stat-card"><strong>' + completed.length + '</strong><span>Lessons completed</span></div>' +
        '<div class="stat-card"><strong>' + quizCount + '</strong><span>Quiz attempts saved</span></div>' +
        '<div class="stat-card"><strong>' + assessmentCount + '</strong><span>Assessment attempts</span></div>' +
        '<div class="stat-card"><strong>' + bookmarks.length + '</strong><span>Bookmarks</span></div>';
    }

    function renderNext() {
      var host = document.getElementById("dashboard-next");
      if (!host) return;
      var progress = getProgress();
      var completed = Object.keys(progress.lessons || {});
      var activity = getActivity();
      var quizSlugs = activity.filter(function (item) { return item.type === "quiz"; }).map(function (item) { return item.id; });
      var nextLesson = (data.lessons || []).find(function (lesson) { return completed.indexOf(lesson.slug) === -1; });
      if (nextLesson) {
        host.innerHTML = '<p style="color:var(--muted);margin:0 0 0.8rem;">Continue with the next core lesson. Your progress is saved in this browser.</p>' +
          '<a class="btn btn-primary btn-sm" href="' + esc(nextLesson.url) + '">' + esc(nextLesson.title) + ' <span class="arrow">→</span></a>';
        return;
      }
      var nextQuiz = (data.quizzes || []).find(function (quiz) { return quizSlugs.indexOf(quiz.slug) === -1; });
      if (nextQuiz) {
        host.innerHTML = '<p style="color:var(--muted);margin:0 0 0.8rem;">You have completed the core lessons. Try a self-check quiz.</p>' +
          '<a class="btn btn-primary btn-sm" href="' + esc(nextQuiz.url) + '">' + esc(nextQuiz.title) + ' <span class="arrow">→</span></a>';
        return;
      }
      host.innerHTML = '<p style="color:var(--muted);margin:0 0 0.8rem;">You have completed the core lessons and quizzes. Explore a learning path or the knowledge map.</p>' +
        '<a class="btn btn-primary btn-sm" href="paths.html">Open learning paths <span class="arrow">→</span></a>';
    }

    function renderActivity() {
      var host = document.getElementById("dashboard-activity");
      if (!host) return;
      var activity = getActivity().slice().sort(function (a, b) { return String(b.date || "").localeCompare(String(a.date || "")); }).slice(0, 8);
      if (!activity.length) {
        host.innerHTML = '<div class="empty-state">No quiz or assessment attempts saved yet. Complete a quiz or assessment and choose “Save result” / submit to record it.</div>';
        return;
      }
      host.innerHTML = activity.map(function (item) {
        var label = item.type === "quiz" ? "Quiz" : "Assessment";
        var tone = item.type === "quiz" ? "cyan" : "violet";
        var score = (item.score !== undefined && item.total !== undefined) ? (item.score + "/" + item.total + (item.percent !== undefined ? " · " + item.percent + "%" : "")) : "";
        var url = safeUrl(item.url);
        return '' +
          '<div class="activity-item"><div><strong>' + esc(item.title || label) + '</strong><p>' + esc(label) + ' · ' + esc(score || "Attempt saved") + ' · ' + esc(dateText(item.date)) + '</p></div>' +
          (url ? '<a class="btn btn-secondary btn-sm" href="' + esc(url) + '">Open</a>' : '') + '</div>';
      }).join("");
    }

    function renderLessons() {
      var host = document.getElementById("dashboard-lessons");
      if (!host) return;
      var progress = getProgress();
      var completed = Object.keys(progress.lessons || {});
      var bySlug = {};
      (data.lessons || []).forEach(function (lesson) { bySlug[lesson.slug] = lesson; });
      if (!completed.length) {
        host.innerHTML = '<div class="empty-state">No lessons completed yet. Open a lesson and mark it complete.</div>';
        return;
      }
      host.innerHTML = completed.map(function (slug) {
        var lesson = bySlug[slug];
        return '<a href="' + esc(lesson ? lesson.url : "learn.html") + '"><span>' + esc(lesson ? lesson.title : "Lesson " + slug) + '</span><span>Completed</span></a>';
      }).join("");
    }

    function renderBookmarks() {
      var host = document.getElementById("dashboard-bookmarks");
      if (!host) return;
      var bookmarks = getBookmarks();
      if (!bookmarks.length) {
        host.innerHTML = '<div class="empty-state">No bookmarks yet. Use the bookmark button on a lesson, term, research page, or simulation.</div>';
        return;
      }
      host.innerHTML = bookmarks.map(function (item) {
        var title = typeof item === "string" ? item : (item.title || "Bookmarked item");
        var url = safeUrl(typeof item === "string" ? item : (item && item.url)) || "index.html";
        return '<a href="' + esc(url) + '"><span>' + esc(title) + '</span><span>Open</span></a>';
      }).join("");
    }

    function renderAssessments() {
      var host = document.getElementById("dashboard-assessments");
      if (!host) return;
      var activity = getActivity().filter(function (item) { return item.type === "assessment"; })
        .slice().sort(function (a, b) { return String(b.date || "").localeCompare(String(a.date || "")); });
      if (!activity.length) {
        host.innerHTML = '<div class="empty-state">No assessment results saved yet. Submit an assessment to record the score and pass/fail state.</div>';
        return;
      }
      host.innerHTML = activity.map(function (item) {
        var state = item.passed ? '<span class="badge green">Passed</span>' : '<span class="badge amber">Not yet</span>';
        var url = safeUrl(item.url);
        return '<div class="activity-item"><div><strong>' + esc(item.title || "Assessment") + '</strong><p>' + esc((item.score !== undefined && item.total !== undefined ? item.score + "/" + item.total + " · " : "") + (item.percent !== undefined ? item.percent + "%" : "") + " · " + esc(dateText(item.date))) + '</p></div>' +
          '<div class="badge-row">' + state + (url ? ' <a class="btn btn-secondary btn-sm" href="' + esc(url) + '">Review</a>' : '') + '</div></div>';
      }).join("");
    }

    function renderAll() {
      renderIdentity();
      renderStats();
      renderNext();
      renderActivity();
      renderLessons();
      renderBookmarks();
      renderAssessments();
      var profile = getProfile();
      var name = document.getElementById("profile-name");
      var level = document.getElementById("profile-level");
      if (name) name.value = profile ? profile.name : "";
      if (level) level.value = profile ? (profile.level || "Intermediate") : "Intermediate";
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var name = document.getElementById("profile-name");
      var level = document.getElementById("profile-level");
      var clean = String(name ? name.value : "").trim();
      if (clean.length < 2) {
        setStatus("Enter a display name of at least 2 characters.", false);
        if (name) name.focus();
        return;
      }
      var saved = write(PROFILE_KEY, {
        name: clean.slice(0, 60),
        level: level ? level.value : "Intermediate",
        updated: new Date().toISOString()
      });
      if (!saved) {
        setStatus("This browser blocked local storage, so the profile was not saved.", false);
        return;
      }
      setStatus("Local profile saved in this browser.", true);
      renderAll();
    });

    var exportButton = document.querySelector("[data-export]");
    if (exportButton) {
      exportButton.addEventListener("click", function () {
        var payload = {
          exportedAt: new Date().toISOString(),
          profile: getProfile(),
          progress: getProgress(),
          activity: getActivity(),
          bookmarks: getBookmarks()
        };
        var blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
        var url = URL.createObjectURL(blob);
        var link = document.createElement("a");
        link.href = url;
        link.download = "enqodex-backup-" + new Date().toISOString().slice(0, 10) + ".json";
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        URL.revokeObjectURL(url);
        setStatus("Backup download started.", true);
      });
    }

    var importInput = document.getElementById("import-file");
    var importOpen = document.querySelector("[data-import-open]");
    if (importOpen && importInput) {
      importOpen.addEventListener("click", function () { importInput.click(); });
    }
    if (importInput) {
      importInput.addEventListener("change", function () {
        var file = importInput.files && importInput.files[0];
        if (!file) return;
        var reader = new FileReader();
        reader.onload = function () {
          try {
            var data = JSON.parse(String(reader.result));
            if (!data || typeof data !== "object" || Array.isArray(data)) throw new Error("bad backup");
            if (data.profile && !validProfile(data.profile)) throw new Error("bad profile");
            if (data.progress && !validProgress(data.progress)) throw new Error("bad progress");
            if (data.activity && !validActivity(data.activity)) throw new Error("bad activity");
            if (data.bookmarks && !validBookmarks(data.bookmarks)) throw new Error("bad bookmarks");
            if (data.profile) write(PROFILE_KEY, data.profile);
            if (data.progress) write(PROGRESS_KEY, data.progress);
            if (data.activity) write(ACTIVITY_KEY, data.activity);
            if (data.bookmarks) write(BOOKMARKS_KEY, data.bookmarks);
            setStatus("Backup imported into this browser.", true);
            renderAll();
          } catch (error) {
            setStatus("That file is not a valid Enqodex backup.", false);
          }
        };
        reader.readAsText(file);
        importInput.value = "";
      });
    }

    Array.prototype.forEach.call(document.querySelectorAll("[data-reset-profile]"), function (button) {
      button.addEventListener("click", function () {
        if (!window.confirm("Remove the local profile? Progress and activity will stay.")) return;
        remove(PROFILE_KEY);
        setStatus("Local profile removed. Progress and activity remain.", true);
        renderAll();
      });
    });

    Array.prototype.forEach.call(document.querySelectorAll("[data-reset-activity]"), function (button) {
      button.addEventListener("click", function () {
        if (!window.confirm("Remove saved quiz, assessment, and completion activity? This cannot be undone.")) return;
        remove(ACTIVITY_KEY);
        setStatus("Saved activity cleared.", true);
        renderAll();
      });
    });

    Array.prototype.forEach.call(document.querySelectorAll("[data-reset-all]"), function (button) {
      button.addEventListener("click", function () {
        if (!window.confirm("Remove the profile, activity, progress, and bookmarks in this browser? This cannot be undone.")) return;
        remove(PROFILE_KEY);
        remove(ACTIVITY_KEY);
        remove(PROGRESS_KEY);
        remove(BOOKMARKS_KEY);
        setStatus("All local Enqodex data cleared.", true);
        renderAll();
      });
    });

    renderAll();
  }

  ready(function () {
    initTutor();
    initDashboard();
  });
})();