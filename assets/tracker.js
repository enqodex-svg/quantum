/* Enqodex Quantum — small activity tracker for quiz/assessment history. */
(function () {
  "use strict";

  var KEY = "enqodex-quantum-activity";
  var memory = [];

  function read() {
    try {
      var raw = localStorage.getItem(KEY);
      var data = raw ? JSON.parse(raw) : [];
      return Array.isArray(data) ? data : [];
    } catch (error) {
      return memory.slice();
    }
  }

  function write(value) {
    memory = value.slice();
    try {
      localStorage.setItem(KEY, JSON.stringify(value));
    } catch (error) {
      // The in-memory fallback keeps the current session usable.
    }
  }

  function record(type, payload) {
    var activity = read();
    activity.push(Object.assign({ type: type, date: new Date().toISOString() }, payload));
    if (activity.length > 200) activity = activity.slice(-200);
    write(activity);
    return activity;
  }

  window.EnqodexTracker = {
    record: record,
    read: read
  };
})();