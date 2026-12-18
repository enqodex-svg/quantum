/* Enqodex Quantum — Phase 2 simulations (Canvas 2D, idealized models). */
(function () {
  "use strict";

  var canvas = document.getElementById("sim-canvas");
  if (!canvas) return;

  var ctx = canvas.getContext("2d");
  var key = canvas.getAttribute("data-sim") || "";
  var controls = Array.prototype.slice.call(document.querySelectorAll("[data-param]"));
  var defaults = controls.map(function (input) {
    return { id: input.getAttribute("data-param"), value: input.value };
  });
  var outputs = {};
  var readouts = {};
  var outputFormats = {};

  controls.forEach(function (input) {
    outputs[input.getAttribute("data-param")] = document.querySelector('[data-out="' + input.getAttribute("data-param") + '"]');
    var output = outputs[input.getAttribute("data-param")];
    if (output) {
      var match = output.textContent.match(/^([-+]?[0-9]*\.?[0-9]+)(.*)$/);
      outputFormats[input.getAttribute("data-param")] = match ? match[2] : "";
    }
  });
  Array.prototype.forEach.call(document.querySelectorAll("[data-readout]"), function (el) {
    readouts[el.getAttribute("data-readout")] = el;
  });

  function value(id) {
    var input = document.querySelector('[data-param="' + id + '"]');
    return input ? parseFloat(input.value) : 0;
  }

  function setOutput(id, text) {
    var el = outputs[id];
    if (el) el.textContent = text;
  }

  function syncOutputs() {
    controls.forEach(function (input) {
      var id = input.getAttribute("data-param");
      var el = outputs[id];
      if (!el) return;
      var value = parseFloat(input.value);
      if (!isFinite(value)) return;
      setOutput(id, (Number.isInteger(value) ? String(value) : String(value)) + (outputFormats[id] || ""));
    });
  }

  function setRead(id, text) {
    var el = readouts[id];
    if (el) el.textContent = text;
  }

  function resize() {
    var dpr = window.devicePixelRatio || 1;
    var rect = canvas.getBoundingClientRect();
    var cssW = Math.max(320, rect.width || 900);
    var cssH = Math.max(260, rect.height || 440);
    canvas.width = Math.round(cssW * dpr);
    canvas.height = Math.round(cssH * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { w: cssW, h: cssH };
  }

  function clear() {
    var size = resize();
    ctx.clearRect(0, 0, size.w, size.h);
    return size;
  }

  function text(x, y, str, color, size, align) {
    ctx.fillStyle = color || "#9fb3d9";
    ctx.font = (size || 12) + "px Inter, system-ui, sans-serif";
    ctx.textAlign = align || "left";
    ctx.fillText(str, x, y);
  }

  function frame(textValue) {
    return textValue;
  }

  function drawDoubleSlit() {
    var size = resize();
    var w = size.w, h = size.h;
    var lambda = value("lambda");
    var d = value("separation");
    var a = value("width");
    var L = 600; // µm, fixed idealized screen distance
    var screenX = w * 0.9;
    var centerY = h * 0.5;

    ctx.clearRect(0, 0, w, h);
    // Background
    var bg = ctx.createLinearGradient(0, 0, w, 0);
    bg.addColorStop(0, "rgba(79,140,255,0.08)");
    bg.addColorStop(0.6, "rgba(5,13,32,0)");
    bg.addColorStop(1, "rgba(34,211,238,0.06)");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    // Barrier
    var barrierX = w * 0.16;
    var barrierH = h * 0.66;
    var slitH = Math.max(10, Math.min(70, h * 0.16));
    ctx.fillStyle = "#17315f";
    ctx.fillRect(barrierX, h * 0.17, 12, barrierH);
    ctx.fillStyle = "#050d20";
    ctx.fillRect(barrierX, centerY - slitH / 2, 12, slitH);
    ctx.fillRect(barrierX, centerY + slitH / 2, 12, slitH);
    ctx.strokeStyle = "rgba(130,175,255,0.35)";
    ctx.lineWidth = 1;
    ctx.strokeRect(barrierX, h * 0.17, 12, barrierH);

    // Screen
    ctx.strokeStyle = "rgba(130,175,255,0.45)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(screenX, h * 0.12);
    ctx.lineTo(screenX, h * 0.88);
    ctx.stroke();

    // Interference pattern
    for (var px = 0; px < w; px += 2) {
      var theta = Math.atan((px - screenX) / L);
      var sinTheta = Math.sin(theta);
      var argA = Math.PI * a * sinTheta / lambda;
      var sinc = Math.abs(Math.sin(argA)) < 1e-9 ? 1 : Math.sin(argA) / argA;
      var interference = Math.pow(Math.cos(Math.PI * d * sinTheta / lambda), 2);
      var intensity = Math.max(0, Math.min(1, interference * sinc * sinc));
      var alpha = Math.pow(intensity, 0.7) * 0.9;
      ctx.fillStyle = "rgba(34,211,238," + alpha.toFixed(3) + ")";
      ctx.fillRect(px, h * 0.18, 1.5, h * 0.64);
    }

    // Labels
    text(barrierX - 8, h * 0.1, "barrier", "#9fb3d9", 12, "right");
    text(screenX + 8, h * 0.1, "screen", "#9fb3d9", 12);
    text(w / 2, h - 18, "Idealized double-slit pattern (normalized)", "#7388ad", 12, "center");

    var fringe = (lambda * L / d / 1000).toFixed(2);
    var envelope = (lambda * L / a / 1000).toFixed(2);
    setRead("fringe", fringe + " µm");
    setRead("envelope", envelope + " µm");
  }

  function drawTunneling() {
    var size = resize();
    var w = size.w, h = size.h;
    var V = value("height");
    var a = value("width");
    var E = value("energy");
    var m = 9.1093837015e-31;
    var hbar = 1.054571817e-34;
    var eV = 1.602176634e-19;
    var kappa = Math.sqrt(Math.max(0, 2 * m * (V - E) * eV) / (hbar * hbar));
    var above = E >= V;
    var T = above ? 0 : (16 * E * (V - E) / (V * V)) * Math.exp(-2 * kappa * a * 1e-9);

    ctx.clearRect(0, 0, w, h);
    var bg = ctx.createLinearGradient(0, 0, 0, h);
    bg.addColorStop(0, "rgba(79,140,255,0.06)");
    bg.addColorStop(0.5, "rgba(5,13,32,0)");
    bg.addColorStop(1, "rgba(168,85,247,0.06)");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    var centerY = h * 0.52;
    var barrierH = Math.max(80, Math.min(220, V * 55));
    var barrierW = Math.max(20, Math.min(260, a * 55));
    var x0 = w * 0.34;
    var x1 = x0 + barrierW;

    // Barrier
    ctx.fillStyle = "rgba(79,140,255,0.16)";
    ctx.strokeStyle = "rgba(130,175,255,0.55)";
    ctx.lineWidth = 2;
    ctx.fillRect(x0, centerY - barrierH / 2, barrierW, barrierH);
    ctx.strokeRect(x0, centerY - barrierH / 2, barrierW, barrierH);

    // Energy line
    ctx.strokeStyle = "#22d3ee";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(w * 0.08, centerY);
    ctx.lineTo(w * 0.92, centerY);
    ctx.stroke();
    text(w * 0.08, centerY - 12, "E = " + E.toFixed(1) + " eV", "#b9f5ff", 13);

    // Wavefunction: left oscillating packet, evanescent inside, small right packet
    function amplitude(x) {
      if (x < x0) {
        var left = Math.exp(-Math.pow((x - w * 0.18) / (w * 0.16), 2));
        return left * (0.8 + 0.2 * Math.sin(x * 0.08));
      }
      if (x < x1) {
        var inside = Math.exp(-kappa * (x - x0) * 1e-9);
        return inside * 0.55;
      }
      var right = Math.exp(-Math.pow((x - (x1 + w * 0.12)) / (w * 0.16), 2));
      return right * Math.sqrt(Math.max(0, T)) * (0.8 + 0.2 * Math.sin(x * 0.08));
    }

    ctx.strokeStyle = "#a855f7";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    for (var x = 0; x <= w; x += 2) {
      var y = centerY - amplitude(x) * 80;
      if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();

    // Barrier label
    text((x0 + x1) / 2, centerY - barrierH / 2 - 16, "Barrier V = " + V.toFixed(1) + " eV", "#9fb3d9", 13, "center");
    text(w * 0.08, h - 20, "Wavefunction (schematic); T approximate for E < V", "#7388ad", 12);

    setRead("kappa", kappa.toExponential(1) + " m⁻¹");
    setRead("transmission", above ? "E ≥ V" : T.toExponential(2));
  }

  function drawUncertainty() {
    var size = resize();
    var w = size.w, h = size.h;
    var sigma = value("width");
    var dx = sigma / 100;
    var dp = 100 / sigma;
    var product = dx * dp;

    ctx.clearRect(0, 0, w, h);
    var bg = ctx.createLinearGradient(0, 0, w, 0);
    bg.addColorStop(0, "rgba(34,211,238,0.08)");
    bg.addColorStop(0.5, "rgba(5,13,32,0)");
    bg.addColorStop(1, "rgba(168,85,247,0.08)");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    var cx = w / 2;
    var cy = h * 0.46;
    var sigmaPx = Math.max(18, Math.min(w * 0.4, sigma / 250));
    var k0 = 0.08;

    // Spatial wavepacket
    ctx.strokeStyle = "#22d3ee";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    for (var x = 0; x <= w; x += 2) {
      var g = Math.exp(-Math.pow((x - cx) / sigmaPx, 2));
      var y = cy - g * (70 + 40 * Math.cos(x * k0)) * Math.cos(x * k0);
      if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();

    // Envelope
    ctx.strokeStyle = "rgba(34,211,238,0.35)";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    for (x = 0; x <= w; x += 2) {
      var env = Math.exp(-Math.pow((x - cx) / sigmaPx, 2)) * 80;
      y = cy - env;
      if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();

    // Momentum distribution (inverse width)
    var baseX = w * 0.62;
    var baseY = h * 0.65;
    var scale = Math.max(0.05, Math.min(1, 120 / sigma));
    ctx.fillStyle = "rgba(168,85,247,0.55)";
    for (var px2 = 0; px2 < 80; px2++) {
      var p = (px2 / 80) * 1.4 - 0.7;
      var heightPx = Math.exp(-p * p * 2) * 60 * scale;
      ctx.fillRect(baseX + px2 * 4, baseY - heightPx, 3, heightPx);
    }

    text(w * 0.5, h - 22, "Spatial wavepacket and inverse-width momentum sketch", "#7388ad", 12, "center");

    setRead("dx", dx.toFixed(2));
    setRead("dp", dp.toFixed(2));
    setRead("product", product.toFixed(2));
  }

  function drawQubit() {
    var size = resize();
    var w = size.w, h = size.h;
    var theta = value("theta") * Math.PI / 180;
    var phi = value("phi") * Math.PI / 180;
    var p0 = Math.pow(Math.cos(theta / 2), 2);
    var p1 = Math.pow(Math.sin(theta / 2), 2);

    ctx.clearRect(0, 0, w, h);
    var cx = w * 0.42;
    var cy = h * 0.5;
    var R = Math.min(w, h) * 0.34;

    // Sphere
    ctx.strokeStyle = "rgba(130,175,255,0.3)";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.ellipse(cx, cy, R, R * 0.38, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.ellipse(cx, cy, R * 0.55, R, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.ellipse(cx, cy, R, R * 0.55, 0, 0, Math.PI * 2);
    ctx.stroke();

    // Axes
    ctx.strokeStyle = "rgba(130,175,255,0.25)";
    ctx.beginPath();
    ctx.moveTo(cx - R, cy);
    ctx.lineTo(cx + R, cy);
    ctx.moveTo(cx, cy - R);
    ctx.lineTo(cx, cy + R);
    ctx.stroke();

    // State vector
    var sinTheta = Math.sin(theta);
    var x = sinTheta * Math.cos(phi);
    var y = sinTheta * Math.sin(phi);
    var z = Math.cos(theta);
    var sx = cx + R * x;
    var sy = cy - R * z - R * y * 0.35;

    ctx.strokeStyle = "#a855f7";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(sx, sy);
    ctx.stroke();
    ctx.fillStyle = "#a855f7";
    ctx.beginPath();
    ctx.arc(sx, sy, 6, 0, Math.PI * 2);
    ctx.fill();

    text(cx, h - 24, "Bloch sphere (schematic); θ and φ control the state", "#7388ad", 12, "center");
    setRead("p0", (p0 * 100).toFixed(1) + "%");
    setRead("p1", (p1 * 100).toFixed(1) + "%");
  }

  function drawEntanglement() {
    var size = resize();
    var w = size.w, h = size.h;
    var ab = value("ab") * Math.PI / 180;
    var abp = value("abp") * Math.PI / 180;
    var apb = value("apb") * Math.PI / 180;
    var apbp = value("apbp") * Math.PI / 180;
    function E(delta) { return -Math.cos(2 * delta); }
    var S = E(ab) - E(abp) + E(apb) + E(apbp);

    ctx.clearRect(0, 0, w, h);
    // Plot
    var ox = w * 0.12;
    var oy = h * 0.78;
    var pw = w * 0.78;
    var ph = h * 0.5;
    ctx.strokeStyle = "rgba(130,175,255,0.25)";
    ctx.lineWidth = 1;
    ctx.strokeRect(ox, oy - ph / 2, pw, ph);
    ctx.strokeStyle = "rgba(130,175,255,0.35)";
    ctx.beginPath();
    ctx.moveTo(ox, oy);
    ctx.lineTo(ox + pw, oy);
    ctx.stroke();

    // E curve
    ctx.strokeStyle = "#22d3ee";
    ctx.lineWidth = 2;
    ctx.beginPath();
    for (var px = 0; px <= 180; px += 2) {
      var delta = px * Math.PI / 180;
      var val = E(delta);
      var x = ox + (px / 180) * pw;
      var y = oy - val * ph / 4;
      if (px === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();

    // Bounds
    ctx.strokeStyle = "rgba(251,191,36,0.5)";
    ctx.setLineDash([4, 4]);
    ctx.beginPath();
    ctx.moveTo(ox, oy - 0.5 * ph / 2);
    ctx.lineTo(ox + pw, oy - 0.5 * ph / 2);
    ctx.moveTo(ox, oy + 0.5 * ph / 2);
    ctx.lineTo(ox + pw, oy + 0.5 * ph / 2);
    ctx.stroke();
    ctx.setLineDash([]);

    // S marker
    var markerY = oy - Math.max(-1, Math.min(1, S / 2)) * ph / 2;
    ctx.fillStyle = S > 2 ? "#34d399" : "#fbbf24";
    ctx.beginPath();
    ctx.arc(ox + pw * 0.85, markerY, 6, 0, Math.PI * 2);
    ctx.fill();

    text(ox, oy - ph / 2 - 14, "E(Δ) = −cos(2Δ)", "#b9f5ff", 13);
    text(ox, h - 20, "CHSH: |S| ≤ 2 local; ≤ 2√2 quantum (ideal Bell state)", "#7388ad", 12);

    setRead("s", S.toFixed(3));
    setRead("bound", "2 (classical)");
  }

  function drawCat() {
    var size = resize();
    var w = size.w, h = size.h;
    var coupling = value("coupling") / 100;
    var visibility = 1 - coupling;

    ctx.clearRect(0, 0, w, h);
    var cx = w * 0.42;
    var cy = h * 0.48;

    // Two branch blobs
    ctx.globalAlpha = 0.25 + 0.65 * visibility;
    ctx.fillStyle = "#4f8cff";
    ctx.beginPath();
    ctx.arc(cx - 55, cy - 35, 42, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#a855f7";
    ctx.beginPath();
    ctx.arc(cx - 55, cy + 35, 42, 0, Math.PI * 2);
    ctx.fill();
    ctx.globalAlpha = 1;

    text(cx - 55, cy - 105, "Alive branch", "#9fb3d9", 12, "center");
    text(cx - 55, cy + 155, "Dead branch", "#9fb3d9", 12, "center");

    // Interference fringe strip
    var stripX = w * 0.72;
    var stripY = h * 0.24;
    var stripW = w * 0.22;
    var stripH = h * 0.42;
    ctx.strokeStyle = "rgba(130,175,255,0.3)";
    ctx.strokeRect(stripX, stripY, stripW, stripH);
    for (var x = 0; x < stripW; x += 2) {
      var alpha = Math.pow(visibility, 1.2) * (0.15 + 0.5 * Math.abs(Math.sin(x * 0.18)));
      ctx.fillStyle = "rgba(34,211,238," + alpha.toFixed(3) + ")";
      ctx.fillRect(stripX + x, stripY, 2, stripH);
    }
    text(stripX + stripW / 2, stripY - 14, "Interference visibility", "#b9f5ff", 12, "center");

    text(w / 2, h - 20, "Conceptual decoherence visualization; not a quantitative master equation", "#7388ad", 12, "center");

    setRead("visibility", (visibility * 100).toFixed(1) + "%");
    setRead("branches", coupling > 0.8 ? "Suppressed" : "Separated");
  }

  function drawWaveParticle() {
    var size = resize();
    var w = size.w, h = size.h;
    var coupling = value("path") / 100;
    var visibility = 1 - 0.95 * coupling;
    var lambda = 550;
    var d = 40;
    var a = 20;
    var L = 600;
    var screenX = w * 0.9;
    var centerY = h * 0.5;

    ctx.clearRect(0, 0, w, h);
    var bg = ctx.createLinearGradient(0, 0, w, 0);
    bg.addColorStop(0, "rgba(34,211,238,0.08)");
    bg.addColorStop(0.55, "rgba(5,13,32,0)");
    bg.addColorStop(1, "rgba(168,85,247,0.08)");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    // Barrier with two slits
    var barrierX = w * 0.16;
    var barrierH = h * 0.66;
    var slitH = Math.max(18, Math.min(80, h * 0.14));
    ctx.fillStyle = "#17315f";
    ctx.fillRect(barrierX, h * 0.17, 12, barrierH);
    ctx.fillStyle = "#050d20";
    ctx.fillRect(barrierX, centerY - slitH / 2, 12, slitH);
    ctx.fillRect(barrierX, centerY + slitH / 2, 12, slitH);
    ctx.strokeStyle = "rgba(130,175,255,0.35)";
    ctx.lineWidth = 1;
    ctx.strokeRect(barrierX, h * 0.17, 12, barrierH);

    // Screen
    ctx.strokeStyle = "rgba(130,175,255,0.45)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(screenX, h * 0.12);
    ctx.lineTo(screenX, h * 0.88);
    ctx.stroke();

    // Pattern: fringes fade as which-path information rises; a two-band envelope remains
    for (var px = 0; px < w; px += 2) {
      var theta = Math.atan((px - screenX) / L);
      var sinTheta = Math.sin(theta);
      var argA = Math.PI * a * sinTheta / lambda;
      var sinc = Math.abs(Math.sin(argA)) < 1e-9 ? 1 : Math.sin(argA) / argA;
      var interference = Math.pow(Math.cos(Math.PI * d * sinTheta / lambda), 2) * sinc * sinc;
      var floor = 0.10 + 0.18 * coupling;
      var alpha = Math.min(0.9, Math.pow(interference, 0.75) * 0.85 * visibility + floor * coupling);
      ctx.fillStyle = "rgba(34,211,238," + alpha.toFixed(3) + ")";
      ctx.fillRect(px, h * 0.18, 1.5, h * 0.64);
    }

    text(barrierX - 8, h * 0.1, "barrier", "#9fb3d9", 12, "right");
    text(screenX + 8, h * 0.1, "screen", "#9fb3d9", 12);
    text(w / 2, 28, "Which-path information: " + Math.round(coupling * 100) + "%", "#b9f5ff", 13, "center");
    text(w / 2, h - 18, "Idealized two-path model; single detections remain localized", "#7388ad", 12, "center");

    setRead("visibility", (visibility * 100).toFixed(1) + "%");
    setRead("pattern", coupling > 0.75 ? "Two-band envelope" : "Interference fringes");
  }

  function drawCircuits() {
    var size = resize();
    var w = size.w, h = size.h;
    var hStrength = value("hadamard") / 100;
    var cxStrength = value("cx") / 100;
    var beta = hStrength * 0.70710678;
    var alpha = 1 - hStrength * 0.29289322;
    var p00 = alpha * alpha;
    var p01 = 0;
    var p10 = (1 - cxStrength) * beta * beta;
    var p11 = cxStrength * beta * beta;

    ctx.clearRect(0, 0, w, h);
    var bg = ctx.createLinearGradient(0, 0, w, 0);
    bg.addColorStop(0, "rgba(168,85,247,0.08)");
    bg.addColorStop(0.55, "rgba(5,13,32,0)");
    bg.addColorStop(1, "rgba(34,211,238,0.08)");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    var y1 = h * 0.3;
    var y2 = h * 0.7;
    var x0 = w * 0.12;
    var x1 = w * 0.78;

    text(w * 0.06, y1 - 24, "q0", "#b9f5ff", 13);
    text(w * 0.06, y2 - 24, "q1", "#d8c7ff", 13);

    // Qubit wires
    ctx.strokeStyle = "rgba(180,205,255,0.65)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(x0, y1);
    ctx.lineTo(x1, y1);
    ctx.moveTo(x0, y2);
    ctx.lineTo(x1, y2);
    ctx.stroke();

    // Hadamard gate
    var hx = w * 0.24;
    ctx.fillStyle = "rgba(168,85,247,0.18)";
    ctx.strokeStyle = "#a855f7";
    ctx.lineWidth = 2;
    ctx.fillRect(hx, y1 - 17, 42, 34);
    ctx.strokeRect(hx, y1 - 17, 42, 34);
    text(hx + 21, y1 + 5, "H", "#e9d5ff", 16, "center");

    // CNOT gate
    var cx = w * 0.55;
    ctx.strokeStyle = "#22d3ee";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(cx, y1);
    ctx.lineTo(cx, y2);
    ctx.stroke();
    ctx.fillStyle = "#050d20";
    ctx.strokeStyle = "#22d3ee";
    ctx.beginPath();
    ctx.arc(cx, y1, 6, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#22d3ee";
    ctx.fillRect(cx - 14, y2 - 2, 28, 4);
    ctx.fillRect(cx - 2, y2 - 16, 4, 28);
    text(cx + 34, y2 - 4, "CNOT", "#b9f5ff", 13);

    // Probability panel
    var px = w * 0.83;
    var py = h * 0.2;
    var barW = Math.max(18, w * 0.075);
    var maxH = h * 0.3;
    var bars = [
      ["00", p00, "#22d3ee"],
      ["01", p01, "#64748b"],
      ["10", p10, "#a855f7"],
      ["11", p11, "#34d399"],
    ];
    text(px - 10, py - 18, "Measurement probabilities", "#b9f5ff", 13);
    bars.forEach(function (bar, index) {
      var by = py + index * 62;
      var bh = Math.max(2, bar[1] * maxH);
      ctx.fillStyle = "rgba(148,163,184,0.12)";
      ctx.fillRect(px, by, barW + 58, 42);
      ctx.fillStyle = bar[2];
      ctx.fillRect(px, by + 42 - bh, barW, bh);
      text(px + barW + 12, by + 27, bar[0] + ": " + Math.round(bar[1] * 100) + "%", "#dbe7ff", 12);
    });

    text(w / 2, h - 22, "Idealized two-qubit circuit; H on q0 and CNOT(q0, q1)", "#7388ad", 12, "center");

    setRead("p00", (p00 * 100).toFixed(1) + "%");
    setRead("p11", (p11 * 100).toFixed(1) + "%");
    setRead("entanglement", beta > 0.02 && cxStrength > 0.02 ? "Yes" : "No");
  }

  var drawers = {
    doubleslit: drawDoubleSlit,
    tunneling: drawTunneling,
    uncertainty: drawUncertainty,
    qubit: drawQubit,
    entanglement: drawEntanglement,
    cat: drawCat,
    "wave-particle": drawWaveParticle,
    circuits: drawCircuits
  };

  var drawer = drawers[key] || drawDoubleSlit;

  function redraw() {
    syncOutputs();
    drawer();
  }

  controls.forEach(function (input) {
    input.addEventListener("input", redraw);
  });

  var reset = document.querySelector("[data-sim-reset]");
  if (reset) {
    reset.addEventListener("click", function () {
      defaults.forEach(function (item) {
        var input = document.querySelector('[data-param="' + item.id + '"]');
        if (input) {
          input.value = item.value;
          input.dispatchEvent(new Event("input", { bubbles: true }));
        }
      });
      redraw();
    });
  }

  window.addEventListener("resize", redraw);
  redraw();
})();