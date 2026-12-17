/* Enqodex Quantum — formal assessment submit/review flow. */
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
    if (!window.QUIZ_DATA) return;

    document.querySelectorAll("[data-assessment-page]").forEach(function (container) {
      var slug = container.getAttribute("data-assessment-page");
      var quiz = window.QUIZ_DATA.find(function (item) { return item.slug === slug; });
      if (!quiz) return;

      var inputs = Array.prototype.slice.call(container.querySelectorAll('input[type="radio"]'));
      var scoreEl = container.querySelector("[data-assessment-score]");
      var resultEl = container.querySelector("[data-assessment-result]");
      var reviewEl = container.querySelector("[data-assessment-review]");
      var submit = container.querySelector("[data-assessment-submit]");
      var reset = container.querySelector("[data-assessment-reset]");
      var locked = false;

      function clearResult() {
        if (resultEl) {
          resultEl.textContent = "";
          resultEl.style.color = "";
        }
        if (reviewEl) reviewEl.innerHTML = "";
      }

      function setLocked(value) {
        locked = value;
        inputs.forEach(function (input) { input.disabled = value; });
        if (submit) submit.hidden = value;
        if (reset) reset.hidden = !value;
      }

      if (submit) {
        submit.addEventListener("click", function () {
          if (locked) return;

          var missing = [];
          quiz.questions.forEach(function (question, index) {
            if (!container.querySelector('input[name="q' + index + '"]:checked')) {
              missing.push(index + 1);
            }
          });

          if (missing.length) {
            resultEl.textContent = "Answer all questions before submitting. Missing question(s): " + missing.join(", ") + ".";
            resultEl.style.color = "#ffe6a3";
            return;
          }

          var score = 0;
          var review = "";
          quiz.questions.forEach(function (question, index) {
            var selected = container.querySelector('input[name="q' + index + '"]:checked');
            var chosen = parseInt(selected.value, 10);
            var correct = chosen === question.answer;
            if (correct) score += 1;

            review += '<div class="review-item">' +
              '<div class="review-head"><strong>Question ' + (index + 1) + '</strong>' +
              '<span class="' + (correct ? "correct" : "incorrect") + '">' + (correct ? "Correct" : "Not correct") + "</span></div>" +
              "<p>" + question.prompt + "</p>" +
              "<p>Your answer: " + question.options[chosen] + "</p>" +
              "<p>Correct answer: " + question.options[question.answer] + "</p>" +
              '<p class="review-expl">' + question.explanation + "</p>" +
              "</div>";
          });

          var percent = Math.round((score / quiz.questions.length) * 100);
          var passed = percent >= 70;
          if (scoreEl) scoreEl.textContent = score + "/" + quiz.questions.length + " (" + percent + "%)";
          if (resultEl) {
            resultEl.innerHTML = (passed ? "<strong>Passed.</strong> " : "<strong>Not yet passed.</strong> ") +
              percent + "% — pass mark is 70%. Reset the attempt to try again.";
            resultEl.style.color = passed ? "#9ff7df" : "#ffe6a3";
          }
          reviewEl.innerHTML = review;
          if (window.EnqodexTracker) {
            window.EnqodexTracker.record("assessment", {
              id: quiz.slug,
              title: quiz.title,
              score: score,
              total: quiz.questions.length,
              percent: percent,
              passed: passed,
              url: window.location.pathname
            });
          }
          setLocked(true);
        });
      }

      if (reset) {
        reset.addEventListener("click", function () {
          inputs.forEach(function (input) { input.checked = false; input.disabled = false; });
          clearResult();
          if (scoreEl) scoreEl.textContent = "Not submitted";
          setLocked(false);
        });
      }

      clearResult();
    });
  });
})();