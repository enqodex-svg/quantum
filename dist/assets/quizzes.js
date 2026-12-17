/* Enqodex Quantum — quiz scoring and feedback. */
(function () {
  "use strict";

  function init() {
    if (!window.QUIZ_DATA) return;

    document.querySelectorAll("[data-quiz-page]").forEach(function (container) {
      var slug = container.getAttribute("data-quiz-page");
      var quiz = window.QUIZ_DATA.find(function (item) { return item.slug === slug; });
      if (!quiz) return;

      var inputs = Array.prototype.slice.call(container.querySelectorAll('input[type="radio"]'));
      var scoreEl = container.querySelector("[data-score]");
      var reset = container.querySelector("[data-quiz-reset]");
      var save = container.querySelector("[data-quiz-save]");

      function currentScore() {
        var score = 0;
        quiz.questions.forEach(function (question, index) {
          var selected = container.querySelector('input[name="q' + index + '"]:checked');
          if (!selected) return;
          if (parseInt(selected.value, 10) === question.answer) score += 1;
        });
        return score;
      }

      function update() {
        var score = 0;
        quiz.questions.forEach(function (question, index) {
          var selected = container.querySelector('input[name="q' + index + '"]:checked');
          var feedback = container.querySelector('[data-feedback="' + index + '"]');
          if (!feedback) return;
          if (!selected) {
            feedback.textContent = "";
            feedback.style.color = "";
            return;
          }
          var chosen = parseInt(selected.value, 10);
          var correct = chosen === question.answer;
          if (correct) score += 1;
          feedback.innerHTML = (correct ? "<strong>Correct.</strong> " : "<strong>Not yet.</strong> ") + question.explanation;
          feedback.style.color = correct ? "#9ff7df" : "#ffe6a3";
        });
        if (scoreEl) scoreEl.textContent = score + "/" + quiz.questions.length;
        return score;
      }

      inputs.forEach(function (input) {
        input.addEventListener("change", update);
      });
      if (reset) reset.addEventListener("click", function () {
        inputs.forEach(function (input) { input.checked = false; });
        update();
        if (save) {
          save.disabled = false;
          save.textContent = "Save result";
        }
      });
      if (save) save.addEventListener("click", function () {
        var missing = [];
        quiz.questions.forEach(function (question, index) {
          if (!container.querySelector('input[name="q' + index + '"]:checked')) missing.push(index + 1);
        });
        if (missing.length) {
          if (scoreEl) scoreEl.textContent = "Answer all questions before saving. Missing: " + missing.join(", ") + ".";
          save.textContent = "Answer all first";
          return;
        }
        var score = update();
        var percent = Math.round((score / quiz.questions.length) * 100);
        if (window.EnqodexTracker) {
          window.EnqodexTracker.record("quiz", {
            id: quiz.slug,
            title: quiz.title,
            score: score,
            total: quiz.questions.length,
            percent: percent,
            level: quiz.level,
            url: window.location.pathname
          });
        }
        save.textContent = "Result saved";
        save.disabled = true;
      });
      update();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();