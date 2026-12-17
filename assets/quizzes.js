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
      }

      inputs.forEach(function (input) {
        input.addEventListener("change", update);
      });
      if (reset) reset.addEventListener("click", function () {
        inputs.forEach(function (input) { input.checked = false; });
        update();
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