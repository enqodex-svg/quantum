#!/usr/bin/env python3
"""Build the static Enqodex Quantum prototype (Phase 1 + Phase 2)."""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path
from typing import Any
from urllib.parse import quote

from content_core import LESSONS, TERMS
from content_people import SCIENTISTS, RESEARCH
from content_phase2 import SIMULATIONS, QUIZZES, PATHS, MAP_NODES, MAP_EDGES
from content_phase4 import TUTOR_SUGGESTIONS, PROFILE_LEVELS, PHASE4_FEATURES, TUTOR_DISCLAIMER

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SITE_URL = "https://enqodex-svg.github.io/quantum"
SITE_NAME = "Enqodex Quantum"
YEAR = 2026
DATA_DIR = ROOT / "data"


def load_json(name: str, default: Any) -> Any:
    path = DATA_DIR / name
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return default


QUEUE_DATA = load_json("research_review_queue.json", {"items": []})
APPROVED_ITEMS = load_json("research_approved.json", [])
DIGEST = load_json("research_digest.json", {})
if not isinstance(APPROVED_ITEMS, list):
    APPROVED_ITEMS = []
if not isinstance(QUEUE_DATA.get("items", []), list):
    QUEUE_DATA["items"] = []
if not isinstance(DIGEST.get("items", []), list):
    DIGEST["items"] = []


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def badge(text: str, kind: str = "") -> str:
    return f'<span class="badge {kind}">{esc(text)}</span>'


def badge_row(items: list[tuple[str, str]]) -> str:
    return '<div class="badge-row">' + "".join(badge(t, k) for t, k in items) + "</div>"


def link_arrow(label: str, url: str, cls: str = "card-link") -> str:
    return f'<a class="{cls}" href="{esc(url)}">{esc(label)} <span class="arrow">→</span></a>'


def card_cta(label: str) -> str:
    """Non-linking CTA for cards whose entire surface is already an anchor."""
    return f'<span class="card-link">{esc(label)} <span class="arrow">→</span></a>'


def logo_mark() -> str:
    return """
<svg class="logo-mark" viewBox="0 0 40 40" fill="none" aria-hidden="true">
  <circle cx="20" cy="20" r="3.4" fill="currentColor"/>
  <ellipse cx="20" cy="20" rx="16" ry="7" stroke="currentColor" stroke-width="1.5"/>
  <ellipse cx="20" cy="20" rx="16" ry="7" stroke="currentColor" stroke-width="1.5" transform="rotate(60 20 20)"/>
  <ellipse cx="20" cy="20" rx="16" ry="7" stroke="currentColor" stroke-width="1.5" transform="rotate(120 20 20)"/>
</svg>
"""


def header(active: str = "") -> str:
    links = [
        ("learn.html", "Learn", "learn"),
        ("encyclopedia.html", "Encyclopedia", "encyclopedia"),
        ("scientists.html", "Scientists", "scientists"),
        ("research.html", "Research", "research"),
        ("tutor.html", "Tutor", "tutor"),
        ("research-digest.html", "Phase 3", "phase3"),
        ("simulations.html", "Simulations", "simulations"),
        ("quizzes.html", "Quizzes", "quizzes"),
        ("assessments.html", "Assessments", "assessments"),
        ("knowledge-map.html", "Map", "map"),
        ("search.html", "Search", "search"),
    ]
    nav = "".join(
        f'<a href="{href}" class={"active" if active == key else ""}>{label}</a>'
        for href, label, key in links
    )
    return f"""
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="logo" href="index.html" aria-label="Enqodex Quantum home">
      {logo_mark()}
      <span class="logo-text"><span class="logo-enq">Enq</span><span class="logo-odex">odex</span></span>
      <span class="logo-sub">Quantum</span>
    </a>
    <nav class="main-nav" aria-label="Main navigation">{nav}</nav>
    <div class="header-actions">
      <a class="icon-btn" href="dashboard.html" aria-label="My dashboard">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg>
      </a>
      <a class="icon-btn" href="search.html" aria-label="Search">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      </a>
      <button class="icon-btn menu-btn" type="button" aria-label="Open menu" aria-expanded="false">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </div>
</header>
"""


def footer() -> str:
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="logo" href="index.html" aria-label="Enqodex Quantum home">
          {logo_mark()}
          <span class="logo-text"><span class="logo-enq">Enq</span><span class="logo-odex">odex</span></span>
          <span class="logo-sub">Quantum</span>
        </a>
        <p>An interactive knowledge and research platform for learning, visualizing, and exploring quantum physics. Phase 1–4 prototype with a retrieval tutor and browser-local dashboard.</p>
        <p class="text-small" style="margin-top:1rem;">
          enqodex@gmail.com<br>
          +91 98993 64743<br>
          AF OF 167 Gaur World Smart Street, Greater Noida West
        </p>
      </div>
      <div class="footer-col">
        <h2>Learn</h2>
        <a href="learn.html">Learning hub</a>
        <a href="paths.html">Learning paths</a>
        <a href="quizzes.html">Quizzes</a>
        <a href="assessments.html">Assessments</a>
        <a href="tutor.html">AI tutor</a>
        <a href="learn-superposition.html">Superposition</a>
      </div>
      <div class="footer-col">
        <h2>Explore</h2>
        <a href="encyclopedia.html">Encyclopedia</a>
        <a href="scientists.html">Scientists</a>
        <a href="research.html">Research</a>
        <a href="research-digest.html">Daily digest</a>
        <a href="dashboard.html">My dashboard</a>
        <a href="applications.html">Applications</a>
      </div>
      <div class="footer-col">
        <h2>Interactive</h2>
        <a href="simulations.html">Simulations</a>
        <a href="knowledge-map.html">Knowledge map</a>
        <a href="search.html">Search</a>
        <a href="about.html">About</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>{YEAR}</span> Enqodex. All educational content is original and reviewed as a prototype.</span>
      <span class="status"><span class="dot"></span> Local prototype · Phase 1–4</span>
    </div>
    <div class="footer-bottom">
      <span>Educational content is not a substitute for professional advice or experimental validation.</span>
      <span><a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a> · <a href="contact.html">Contact</a></span>
    </div>
  </div>
</footer>
"""


def layout(
    title: str,
    description: str,
    body: str,
    active: str = "",
    schema_type: str = "WebPage",
    extra_head: str = "",
    scripts: str = "",
) -> str:
    full_title = f"{title} — {SITE_NAME}"
    schema = {
        "@context": "https://schema.org",
        "@type": schema_type,
        "name": title,
        "description": description,
        "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE_URL},
    }
    if schema_type == "Article":
        schema["author"] = {"@type": "Organization", "name": "Enqodex Quantum"}
    if schema_type == "Person":
        schema["jobTitle"] = "Quantum physicist"
    script_tags = scripts + f'<script src="assets/app.js?v=20261218b" defer></script>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(full_title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta property="og:title" content="{esc(full_title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/styles.css?v=20261218b">
  {extra_head}
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
  {header(active)}
  <main id="main" tabindex="-1">
{body}
  </main>
  {footer()}
  {script_tags}
</body>
</html>
"""


def write_page(filename: str, content: str) -> None:
    (DIST / filename).write_text(content, encoding="utf-8")


def hero_svg() -> str:
    fringes = []
    for i in range(18):
        opacity = 0.18 + 0.55 * abs((i - 8) / 9)
        fringes.append(
            f'<rect x="{566 + (i % 3) * 2}" y="{80 + i * 13}" width="2" height="{18 + (i % 5) * 5}" '
            f'fill="#6ee7ff" opacity="{opacity:.2f}"/>'
        )
    return f"""
<svg viewBox="0 0 640 380" role="img" aria-label="Double-slit interference pattern with an animated wave">
  <defs>
    <linearGradient id="heroWave" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#22d3ee"/>
      <stop offset="0.5" stop-color="#4f8cff"/>
      <stop offset="1" stop-color="#a855f7"/>
    </linearGradient>
    <pattern id="heroGrid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="rgba(130,175,255,0.08)" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="640" height="380" fill="#050d20"/>
  <rect width="640" height="380" fill="url(#heroGrid)"/>
  <text x="24" y="34" fill="#7388ad" font-size="12" font-family="monospace">source → barrier → screen</text>
  <rect x="76" y="66" width="16" height="248" rx="3" fill="#17315f"/>
  <rect x="76" y="145" width="16" height="22" fill="#050d20"/>
  <rect x="76" y="213" width="16" height="22" fill="#050d20"/>
  <path d="M96 156 q45 -46 90 0 t90 0 t90 0 t90 0 t90 0" fill="none" stroke="url(#heroWave)" stroke-width="2.5" opacity="0.9">
    <animate attributeName="opacity" values="0.45;1;0.45" dur="4s" repeatCount="indefinite"/>
  </path>
  <path d="M96 226 q45 46 90 0 t90 0 t90 0 t90 0 t90 0" fill="none" stroke="url(#heroWave)" stroke-width="2.5" opacity="0.75">
    <animate attributeName="opacity" values="0.35;0.95;0.35" dur="5s" repeatCount="indefinite"/>
  </path>
  <line x1="560" y1="55" x2="560" y2="325" stroke="rgba(130,175,255,0.5)" stroke-width="2"/>
  {"".join(fringes)}
  <text x="320" y="352" fill="#9fb3d9" font-size="13" text-anchor="middle">Interference builds from many detections</text>
</svg>
"""


def mini_map_svg() -> str:
    return """
<svg viewBox="0 0 620 320" role="img" aria-label="Curated knowledge map preview">
  <defs>
    <pattern id="miniGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="rgba(130,175,255,0.07)" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="620" height="320" fill="#050d20"/>
  <rect width="620" height="320" fill="url(#miniGrid)"/>
  <line x1="150" y1="110" x2="310" y2="110" stroke="rgba(34,211,238,0.45)" stroke-width="2"/>
  <line x1="310" y1="110" x2="470" y2="110" stroke="rgba(168,85,247,0.45)" stroke-width="2"/>
  <line x1="310" y1="110" x2="310" y2="230" stroke="rgba(79,140,255,0.45)" stroke-width="2"/>
  <line x1="310" y1="230" x2="470" y2="230" stroke="rgba(52,211,153,0.45)" stroke-width="2"/>
  <circle cx="150" cy="110" r="28" fill="#0b1d3d" stroke="#4f8cff" stroke-width="2"/>
  <text x="150" y="114" fill="#dbe7ff" font-size="12" text-anchor="middle">Superposition</text>
  <circle cx="470" cy="110" r="28" fill="#0b1d3d" stroke="#a855f7" stroke-width="2"/>
  <text x="470" y="114" fill="#dbe7ff" font-size="12" text-anchor="middle">Entanglement</text>
  <circle cx="310" cy="230" r="28" fill="#0b1d3d" stroke="#22d3ee" stroke-width="2"/>
  <text x="310" y="234" fill="#dbe7ff" font-size="12" text-anchor="middle">Qubit</text>
  <circle cx="470" cy="230" r="28" fill="#0b1d3d" stroke="#34d399" stroke-width="2"/>
  <text x="470" y="234" fill="#dbe7ff" font-size="12" text-anchor="middle">Application</text>
  <text x="310" y="300" fill="#9fb3d9" font-size="12" text-anchor="middle">Curated nodes and edges; full map in Phase 2</text>
</svg>
"""


def home_page() -> str:
    lesson_cards = ""
    for slug, title, short in [
        ("learn-superposition.html", "What Is Quantum Superposition?", "Amplitudes, probabilities, and the meaning of a quantum state."),
        ("learn-double-slit.html", "The Double-Slit Experiment", "Interference, which-path information, and single-particle buildup."),
        ("learn-qubit.html", "The Qubit and Quantum Circuits", "Two-level states, gates, and the Bloch sphere."),
    ]:
        lesson_cards += f"""
        <a class="card" href="{slug}" style="display:block;">
          <div class="icon-badge cyan">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 8v8M8 12h8"/></svg>
          </div>
          <h3>{esc(title)}</h3>
          <p>{esc(short)}</p>
          {card_cta("Read lesson")}
        </a>
        """

    research_cards = ""
    for slug, title, meta in [
        ("research-aspect-1982.html", "Experimental Test of Bell's Inequalities", "Aspect, Dalibard & Roger · 1982 · Physical Review Letters"),
        ("research-teleportation-1997.html", "Experimental Quantum Teleportation", "Bouwmeester et al. · 1997 · Nature"),
        ("research-shor-1997.html", "Polynomial-Time Factoring on a Quantum Computer", "Shor · 1997 · SIAM Journal on Computing"),
    ]:
        research_cards += f"""
        <a class="card" href="{slug}" style="display:block;">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge("Peer-reviewed", "green")}{badge("Research seed", "blue")}</div>
          <h3>{esc(title)}</h3>
          <p>{esc(meta)}</p>
          {card_cta("Read summary")}
        </a>
        """

    scientist_cards = ""
    for slug, name, dates, field in [
        ("scientist-planck.html", "Max Planck", "1858–1947", "Quantum hypothesis"),
        ("scientist-einstein.html", "Albert Einstein", "1879–1955", "Photoelectric effect & relativity"),
        ("scientist-bohr.html", "Niels Bohr", "1885–1962", "Atomic model & complementarity"),
        ("scientist-bell.html", "John Bell", "1928–1990", "Bell's theorem"),
    ]:
        scientist_cards += f"""
        <a class="scientist-card" href="{slug}">
          <div class="portrait"><span>{esc(name.split()[-1][0] + name.split()[0][0])}</span></div>
          <h3>{esc(name)}</h3>
          <div class="dates">{esc(dates)} · {esc(field)}</div>
          <p>Profile, contributions, equations, and timeline.</p>
        </a>
        """

    pending_count = len(QUEUE_DATA.get("items", []))
    approved_count = len(APPROVED_ITEMS)
    phase3_section = f"""
<section class="section" style="background:linear-gradient(180deg, rgba(20,44,92,0.72), rgba(7,18,43,0.72));">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Phase 3 · live</span>
      <h2 class="section-title">Research pipeline with an editorial gate</h2>
      <p class="section-subtitle">The pipeline gathers recent arXiv and OpenAlex work, verifies metadata, removes duplicates, classifies topics, and prepares summaries. Nothing is published until a human approves it.</p>
    </div>
    <div class="page-hero-meta">
      {badge(f"{pending_count} pending review", "amber" if pending_count else "blue")}
      {badge(f"{approved_count} approved pipeline item{'s' if approved_count != 1 else ''}", "green" if approved_count else "amber")}
      {badge("Human approval required", "rose")}
    </div>
    <div class="grid three">
      <div class="card">
        <div class="badge-row">{badge("Sources", "cyan")}</div>
        <h3 class="mt-2">arXiv + OpenAlex</h3>
        <p class="text-small">Recent quantum-physics preprints and journal candidates are fetched, checked, and kept with their source, date, DOI/URL, and type.</p>
        {link_arrow("Open research", "research.html")}
      </div>
      <div class="card">
        <div class="badge-row">{badge("Verification", "green")}</div>
        <h3 class="mt-2">Verify and dedupe</h3>
        <p class="text-small">Abstracts, source links, and DOIs are checked before review. Duplicate records are removed by DOI or normalized title; preprints stay labeled.</p>
        {link_arrow("How it works", "research.html")}
      </div>
      <div class="card">
        <div class="badge-row">{badge("Editorial gate", "rose")}</div>
        <h3 class="mt-2">No auto-publish</h3>
        <p class="text-small">Pending items go to a review queue. Approval or rejection is a manual action with a note; only approved items can become public articles.</p>
        {link_arrow("Read the daily digest", "research-digest.html")}
      </div>
    </div>
    <div class="callout" style="margin-top:1.5rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M9 12h6M9 16h6M9 8h6"/><path d="m5 19-2-3 8-8 8 8-2 3H5Z"/></svg>
      <div><strong>Latest run:</strong> {pending_count} item(s) waiting and {approved_count} approved pipeline item(s). <a href="research-digest.html">Read the daily digest</a> · <a href="tutor.html">Ask the tutor</a>.</div>
    </div>
  </div>
</section>
"""

    latest_updates = sorted(APPROVED_ITEMS, key=lambda entry: str(entry.get("date", "")), reverse=True)[:3]
    update_cards = ""
    for item in latest_updates:
        update_cards += f"""
        <a class="card" href="research-{esc(item.get('slug', ''))}.html" style="display:block;">
          <div class="badge-row" style="margin-bottom:0.7rem;">{pipeline_type_badge(item)}{badge("Approved", "green")}</div>
          <h3>{esc(item.get('title', ''))}</h3>
          <p>{esc(clip(item.get('beginner_summary', ''), 220))}</p>
          {card_cta("Read approved summary")}
        </a>
        """
    if not update_cards:
        update_cards = '<div class="card"><h3>No approved research yet</h3><p class="text-small">Approved pipeline items will appear here as they are published.</p></div>'

    phase4_section = f"""
<section class="section" style="background:linear-gradient(180deg, rgba(20,44,92,0.72), rgba(7,18,43,0.72));">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Phase 4 · live</span>
      <h2 class="section-title">Assist and personalize the learning</h2>
      <p class="section-subtitle">A retrieval tutor, a browser-local dashboard, and automated links from approved research back into the lessons. Accounts are local profiles, not server logins; the tutor does not invent answers.</p>
    </div>
    <div class="grid four">
      <div class="card"><div class="badge-row">{badge("Tutor", "cyan")}</div><h3 class="mt-2">Ask and cite</h3><p class="text-small">Ask a question and get the closest indexed explanation from lessons, terms, scientists, simulations, quizzes, and approved research. Each answer links to its source.</p>{link_arrow("Open the tutor", "tutor.html")}</div>
      <div class="card"><div class="badge-row">{badge("Dashboard", "violet")}</div><h3 class="mt-2">Track locally</h3><p class="text-small">Save a display name and level, mark lessons complete, save quiz/assessment attempts, bookmark pages, and export a JSON backup. No server account or password.</p>{link_arrow("Open dashboard", "dashboard.html")}</div>
      <div class="card"><div class="badge-row">{badge("Automation", "green")}</div><h3 class="mt-2">Research links</h3><p class="text-small">Approved pipeline items are matched to lesson topics and surfaced as research updates. Lesson prose is not rewritten automatically.</p>{link_arrow("Research portal", "research.html")}</div>
      <div class="card"><div class="badge-row">{badge("Privacy", "rose")}</div><h3 class="mt-2">Your data stays put</h3><p class="text-small">Profiles, progress, activity, and bookmarks live in this browser's localStorage. They are not sent to a server and are not available on another device.</p>{link_arrow("Privacy details", "privacy.html")}</div>
    </div>
    <div class="callout" style="margin-top:1.5rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
      <div><strong>Prototype boundaries:</strong> the tutor is retrieval-only; local profiles are not authenticated accounts; automated research linking surfaces approved items but does not auto-edit lesson text. Production accounts would need an identity provider, server-side storage, and a privacy review.</div>
    </div>
    <div class="section-head" style="margin-top:2rem;">
      <span class="eyebrow">Latest approved research</span>
      <h2 class="section-title">Fresh from the editorial gate</h2>
      <p class="section-subtitle">The newest approved pipeline items, linked to their full public pages.</p>
    </div>
    <div class="grid three">{update_cards}</div>
  </div>
</section>
"""

    return f"""
<section class="hero">
  <div class="container">
    <div class="hero-grid">
      <div>
        <span class="hero-badge"><span class="dot"></span> Interactive quantum learning</span>
        <h1>Learn, visualize, and <span class="gradient-text">discover</span> quantum physics.</h1>
        <p class="hero-subtitle">A science-museum experience for concepts, simulations, researchers, and verified research — from first principles to advanced topics.</p>
        <div class="hero-actions">
          <a class="btn btn-primary btn-lg" href="learn.html">Start learning <span class="arrow">→</span></a>
          <a class="btn btn-secondary btn-lg" href="simulations.html">Explore simulations</a>
        </div>
        <div class="hero-note">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
          <span>Phase 1–4 prototype. The retrieval tutor answers from indexed content; the research pipeline prepares items for review; nothing is published without approval. Interactive simulations are educational models, not experimental predictions. <a href="tutor.html" style="color:#a9c7ff;">Ask the tutor →</a></span>
        </div>
        <div class="hero-stats">
          <div><span class="stat-strong">6</span><span class="stat-label">Core lessons</span></div>
          <div><span class="stat-strong">10</span><span class="stat-label">Encyclopedia terms</span></div>
          <div><span class="stat-strong">9</span><span class="stat-label">Physicists</span></div>
          <div><span class="stat-strong">{len(APPROVED_ITEMS)}</span><span class="stat-label">Approved pipeline items</span></div>
        </div>
      </div>
      <div class="hero-visual">
        <div class="hero-card">
          <div class="hero-card-bar">
            <span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>
            <span>enqodex / quantum / preview</span>
            <span class="live-pill"><span class="dot"></span> Interactive</span>
          </div>
          <div class="hero-simulation">
            <div class="sim-stage">{hero_svg()}</div>
            <div class="sim-caption">
              <span><strong>Double-slit preview</strong><span>Single detections + interference</span></span>
              <span>Phase 2 simulation</span>
            </div>
            <div class="sim-controls">
              <span class="sim-chip">λ <strong>550 nm</strong></span>
              <span class="sim-chip">d <strong>40 µm</strong></span>
              <span class="sim-chip">a <strong>20 µm</strong></span>
              <a class="btn btn-sm btn-secondary" href="sim-doubleslit.html">Open simulation</a>
            </div>
          </div>
          <div class="hero-footer">
            <span>Educational model</span>
            <span class="mono">I ∝ |ψ₁ + ψ₂|²</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section tight">
  <div class="container">
    <div class="grid three">
      <a class="card" href="paths.html" style="display:block;">
        <div class="icon-badge"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 19V5m0 14h16M4 12h5l3-4 3 8 3-6 3 3"/></svg></div>
        <h3>Learning paths</h3>
        <p>Structured beginner, intermediate, and advanced routes through the core ideas.</p>
        {card_cta("Choose a path")}
      </a>
      <a class="card" href="encyclopedia.html" style="display:block;">
        <div class="icon-badge violet"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 5h16v14H4zM8 9h8M8 13h5"/></svg></div>
        <h3>Encyclopedia</h3>
        <p>Ten key terms with definitions, equations, visuals, examples, and applications.</p>
        {card_cta("Browse A–Z")}
      </a>
      <a class="card" href="simulations.html" style="display:block;">
        <div class="icon-badge cyan"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h3M7 13h3M7 17h3M14 10h4M14 14h4"/></svg></div>
        <h3>Simulations</h3>
        <p>Adjust parameters and observe idealized models of double-slit, tunneling, uncertainty, qubits, entanglement, and decoherence.</p>
        {card_cta("Open simulations")}
      </a>
    </div>
  </div>
</section>

{phase3_section}

{phase4_section}

<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Start learning</span>
      <h2 class="section-title">Core lessons</h2>
      <p class="section-subtitle">Short, structured explanations with plain-language intuition, equations, examples, and common misconceptions.</p>
    </div>
    <div class="grid three">{lesson_cards}</div>
  </div>
</section>

<section class="section" style="background:rgba(10,24,54,0.35);">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Research seed</span>
      <h2 class="section-title">Foundational papers, clearly labeled</h2>
      <p class="section-subtitle">A curated set of real, peer-reviewed papers. The Phase 3 pipeline prepares live candidates with verification and editorial review; only approved items become public research.</p>
    </div>
    <div class="grid three">{research_cards}</div>
    <p class="text-small text-muted" style="margin-top:1rem;"><a href="research.html" style="color:#a9c7ff;">Browse the research portal →</a></p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="map-panel" style="margin-top:0;">
      <div class="map-info">
        <span class="eyebrow">Signature feature</span>
        <h2 class="section-title" style="margin:0.6rem 0 0.5rem;">The Quantum Knowledge Map</h2>
        <p class="section-subtitle">Scientists, discoveries, theories, experiments, and applications connected as a curated network. Follow a path from a principle to a technology, or from an experiment to the concept it tests.</p>
        <div class="badge-row" style="margin-top:1rem;">{badge("Nodes", "blue")}{badge("Edges", "cyan")}{badge("Human-curated", "green")}</div>
        <div style="margin-top:1.2rem;"><a class="btn btn-primary" href="knowledge-map.html">Open the knowledge map</a></div>
      </div>
      <div class="visual-frame" style="margin:0;">{mini_map_svg()}</div>
    </div>
  </div>
</section>

<section class="section" style="background:rgba(10,24,54,0.35);">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Great physicists</span>
      <h2 class="section-title">People who changed the picture</h2>
      <p class="section-subtitle">Profiles with contributions, equations, experiments, timelines, and historical significance.</p>
    </div>
    <div class="grid four">{scientist_cards}</div>
    <p class="text-small text-muted" style="margin-top:1rem;"><a href="scientists.html" style="color:#a9c7ff;">All scientist profiles →</a></p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Roadmap</span>
      <h2 class="section-title">Built in phases</h2>
      <p class="section-subtitle">Phases 1–4 are live in this prototype. Phase 4 adds the retrieval tutor, browser-local profiles and dashboard, personalization, and automated research-to-lesson links.</p>
    </div>
    <div class="grid four">
      <div class="card"><span class="badge blue">Phase 1</span><h3 class="mt-2">Learn & explore</h3><p>Learning hub, encyclopedia, scientists, research portal, search, applications, and a static knowledge-map preview.</p></div>
      <div class="card"><span class="badge cyan">Phase 2</span><h3 class="mt-2">Interact</h3><p>Interactive simulations, learning paths, quizzes, and the full knowledge graph.</p></div>
      <div class="card"><span class="badge violet">Phase 3 · live</span><h3 class="mt-2">Pipeline & review</h3><p>Scheduled arXiv/OpenAlex ingestion, verification, deduplication, daily digests, and an approval-gated review queue.</p></div>
      <div class="card"><span class="badge amber">Phase 4 · live</span><h3 class="mt-2">Assist & scale</h3><p>Retrieval tutor with cited excerpts, browser-local profiles and a personal dashboard, personalization, and automated research-to-lesson links.</p></div>
    </div>
  </div>
</section>
"""


def learn_page() -> str:
    cards = ""
    for lesson in LESSONS:
        cards += f"""
        <a class="card" href="learn-{lesson['slug']}.html" style="display:block;">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge(lesson['level'], "blue")}{badge(lesson['minutes'], "cyan")}</div>
          <h3>{esc(lesson['title'])}</h3>
          <p>{esc(lesson['short'])}</p>
          {card_cta("Read lesson")}
        </a>
        """

    paths_cards = ""
    for path in PATHS:
        lesson_links = "".join(
            f'<li><a href="learn-{slug}.html">{esc(next((l["title"] for l in LESSONS if l["slug"] == slug), slug))}</a></li>'
            for slug in path["lessons"]
        )
        paths_cards += f"""
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge(path["title"].split()[0], "green")}</div>
          <h3>{esc(path["title"])}</h3>
          <p>{esc(path["subtitle"])}</p>
          <ul style="margin:0.8rem 0 0 1.1rem;color:var(--muted);font-size:0.9rem;">
            {lesson_links}
          </ul>
          <p class="text-small" style="margin-top:0.8rem;"><strong>Outcome:</strong> {esc(path["outcome"])}</p>
        </div>
        """

    sim_cards = ""
    for sim in SIMULATIONS:
        sim_cards += f"""
        <a class="card" href="sim-{sim['slug']}.html" style="display:block;">
          <div class="icon-badge cyan"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h3M7 13h3M7 17h3M14 10h4M14 14h4"/></svg></div>
          <h3>{esc(sim['title'])}</h3>
          <p>{esc(sim['short'])}</p>
          {card_cta("Open simulation")}
        </a>
        """

    quiz_cards = ""
    for quiz in QUIZZES:
        quiz_cards += f"""
        <a class="quiz-card" href="quiz-{quiz['slug']}.html">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge(quiz["level"], "blue")}{badge(str(len(quiz["questions"])) + " questions", "cyan")}</div>
          <h3>{esc(quiz["title"])}</h3>
          <p>{esc(quiz["short"])}</p>
          <div class="quiz-meta"><span>Instant feedback</span><span>Self-check</span></div>
        </a>
        """

    return f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Learn</span></div>
    <span class="eyebrow">Learning hub</span>
    <h1>Quantum physics, structured for understanding.</h1>
    <p class="lead">Explore core lessons, learning paths, quizzes, and simulations. Each lesson pairs a plain-language explanation with a more technical view, so you can choose the depth that fits you. Mark lessons complete to track path progress in this browser.</p>
    <div class="page-hero-meta">
      {badge(str(len(LESSONS)) + " core lessons", "green")}
      {badge("3 learning paths", "blue")}
      {badge(str(len(QUIZZES)) + " self-check quizzes", "cyan")}
      {badge(str(len(SIMULATIONS)) + " interactive simulations", "violet")}
      {badge("Phase 4 · tutor + dashboard", "green")}
    </div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Lessons</span>
      <h2 class="section-title">Start with a core idea</h2>
      <p class="section-subtitle">Each lesson includes a plain-language section, a technical section, equations, an example, misconceptions, and a short self-check.</p>
    </div>
    <div class="grid three">{cards}</div>
  </div>
</section>

<section class="section" style="background:rgba(10,24,54,0.35);">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Paths</span>
      <h2 class="section-title">Choose a learning route</h2>
      <p class="section-subtitle">Paths are suggested sequences, not gates. Use them to build a coherent progression or jump to the topic you need.</p>
    </div>
    <div class="grid three">{paths_cards}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Interactive</span>
      <h2 class="section-title">See the ideas in motion</h2>
      <p class="section-subtitle">Simulations are idealized educational models. Adjust parameters, read the equations, and compare the behavior with the lesson explanations.</p>
    </div>
    <div class="grid three">{sim_cards}</div>
  </div>
</section>

<section class="section" style="background:rgba(10,24,54,0.35);">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Check yourself</span>
      <h2 class="section-title">Quizzes and self-checks</h2>
      <p class="section-subtitle">Short quizzes with immediate feedback. They are learning aids, not formal assessments.</p>
    </div>
    <div class="grid three">{quiz_cards}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Phase 4 · assist</span>
      <h2 class="section-title">Ask, track, and continue</h2>
      <p class="section-subtitle">Use the retrieval tutor for cited explanations, save a local profile to track your progress, and let approved research link back to the lessons that use it.</p>
    </div>
    <div class="grid three">
      <a class="card" href="tutor.html" style="display:block;">
        <div class="icon-badge cyan"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 15a4 4 0 0 1-4 4H8l-5 3V7a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4v8Z"/><path d="M8 11h8M8 15h5"/></svg></div>
        <h3>Ask the quantum tutor</h3>
        <p>Retrieval-based answers with cited excerpts and source links. No LLM endpoint required; no invented answers.</p>
        {card_cta("Ask a question")}
      </a>
      <a class="card" href="dashboard.html" style="display:block;">
        <div class="icon-badge violet"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg></div>
        <h3>My dashboard</h3>
        <p>Track completed lessons, saved quiz/assessment attempts, bookmarks, recommendations, and JSON backups in this browser.</p>
        {card_cta("Open dashboard")}
      </a>
      <a class="card" href="research.html" style="display:block;">
        <div class="icon-badge green"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3v18M3 12h18"/><circle cx="12" cy="12" r="9"/></svg></div>
        <h3>Research updates</h3>
        <p>Approved pipeline items are matched to lesson topics and surfaced as research updates. Lesson prose is not auto-edited.</p>
        {card_cta("Browse research")}
      </a>
    </div>
  </div>
</section>
"""


def lesson_page(lesson: dict) -> str:
    sim_slug = {
        "bloch": "qubit",
        "doubleslit": "doubleslit",
        "uncertainty": "uncertainty",
        "tunneling": "tunneling",
        "cat": "cat",
        "qubit": "qubit",
    }.get(lesson.get("preview", ""), "")
    sim_link = f"sim-{sim_slug}.html" if sim_slug else ""
    prev_lesson = next((l for l in LESSONS if l["slug"] == lesson["next"]), None)
    prev_url = f"learn-{prev_lesson['slug']}.html" if prev_lesson else "learn.html"
    next_lesson = next((l for l in LESSONS if l["slug"] == lesson["next"]), None)
    # `next` is the following lesson in the curated path; build a sensible pair.
    index = next((i for i, l in enumerate(LESSONS) if l["slug"] == lesson["slug"]), 0)
    prev_obj = LESSONS[index - 1] if index > 0 else None
    next_obj = LESSONS[index + 1] if index < len(LESSONS) - 1 else None

    misconceptions = "".join(
        f'<div class="misconception"><span class="mark">!</span><div><strong>{esc(title)}</strong><p>{esc(text)}</p></div></div>'
        for title, text in lesson["misconceptions"]
    )
    check = "".join(
        f'<details><summary>{esc(q)}</summary><div class="answer"><strong>A:</strong> {esc(a)}</div></details>'
        for q, a in lesson["check"]
    )
    equations = "".join(f'<div><span class="text-small mono" style="color:var(--muted-2);">{esc(label)}</span>{eq}</div>' for label, eq in lesson["equations"])
    sim_block = ""
    if sim_link:
        sim_block = f"""
        <div class="card mt-3">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Interactive simulation", "cyan")}{badge("Idealized model", "amber")}</div>
          <h3 class="mt-0">Try the interactive model</h3>
          <p>Adjust the parameters and observe how the idealized response changes. Then return to the lesson to connect the behavior to the physics.</p>
          {link_arrow("Open simulation", sim_link)}
        </div>
        """

    updates = research_updates_for(lesson.get("topics", []), 3)
    if updates:
        update_cards = ""
        for item in updates:
            slug = str(item.get("slug", ""))
            update_cards += (
                f'<a class="card" href="research-{esc(slug)}.html" style="display:block;">'
                f'<div class="badge-row" style="margin-bottom:0.5rem;">{pipeline_type_badge(item)}{badge("Approved", "green")}</div>'
                f'<h3 class="mt-0">{esc(item.get("title", ""))}</h3>'
                f'<p class="text-small">{esc(clip(item.get("beginner_summary", ""), 220))}</p>'
                f'{card_cta("Read approved summary")}'
                f'</a>'
            )
        research_update_block = f"""
        <div class="card mt-3">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Research update", "violet")}{badge("Auto-linked", "blue")}</div>
          <h3 class="mt-0">Related approved research</h3>
          <p class="text-small">These approved pipeline items match this lesson's topic or a related research area. They are linked for further reading; the lesson text was not automatically rewritten.</p>
          <div class="grid two">{update_cards}</div>
        </div>
        """
    else:
        research_update_block = '<div class="card mt-3"><div class="badge-row" style="margin-bottom:0.6rem;">' + badge("Research update", "violet") + '</div><h3 class="mt-0">No approved research link yet</h3><p class="text-small">No approved pipeline item currently shares a topic with this lesson. New approved items will be linked automatically when they match.</p></div>'
    ask_url = "tutor.html?q=" + quote(lesson["title"] + " " + " ".join(lesson.get("topics", [])))
    ask_card = f"""
        <div class="card mt-3">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Phase 4 · tutor", "cyan")}</div>
          <h3 class="mt-0">Have a question about this lesson?</h3>
          <p class="text-small">Ask the retrieval tutor for a cited explanation, then open the full lesson or a linked source.</p>
          {link_arrow("Ask the tutor", ask_url)}
        </div>
        """

    return layout(
        lesson["title"],
        lesson["short"],
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="learn.html">Learn</a><span>/</span><span>{esc(lesson['title'])}</span></div>
    <div class="badge-row" style="margin-bottom:0.8rem;">{badge(lesson['level'], "blue")}{badge(lesson['minutes'], "cyan")}{badge("Lesson", "violet")}</div>
    <h1>{esc(lesson['title'])}</h1>
    <p class="lead">{esc(lesson['short'])}</p>
    <div class="lesson-meta">
      <div class="meta-box"><span>Level</span><strong>{esc(lesson['level'])}</strong></div>
      <div class="meta-box"><span>Time</span><strong>{esc(lesson['minutes'])}</strong></div>
      <div class="meta-box"><span>Topics</span><strong>{esc(", ".join(lesson['topics']))}</strong></div>
      <div class="meta-box"><span>Format</span><strong>Reading + self-check</strong></div>
    </div>
    <div class="badge-row">{badge("Educational model", "amber")}{badge("Human-reviewed prototype", "green")}</div>
    <div class="progress-row">
      <button class="btn btn-secondary btn-sm" type="button" data-lesson-complete="{esc(lesson['slug'])}" aria-pressed="false">Mark lesson complete</button>
      <button class="btn btn-ghost btn-sm" type="button" data-bookmark="{esc(lesson['title'])}" aria-pressed="false">Bookmark lesson</button>
      <span class="text-small">Progress is saved in this browser.</span>
    </div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="learn-layout">
      <aside class="sidebar" aria-label="Lesson navigation">
        <h2>Lessons</h2>
        {"".join(f'<a href="learn-{l["slug"]}.html" class={"active" if l["slug"] == lesson["slug"] else ""}"><span class="dot"></span>{esc(l["title"])}</a>' for l in LESSONS)}
        <h2 style="margin-top:1.2rem;">Next</h2>
        <a href="simulations.html"><span class="dot" style="background:var(--cyan);"></span> Simulations</a>
        <a href="paths.html"><span class="dot" style="background:var(--violet);"></span> Learning paths</a>
        <a href="quizzes.html"><span class="dot" style="background:var(--green);"></span> Quizzes</a>
        <h2 style="margin-top:1.2rem;">Phase 3</h2>
        <a href="research.html"><span class="dot" style="background:var(--violet);"></span> Research pipeline</a>
        <a href="research-digest.html"><span class="dot" style="background:var(--amber);"></span> Daily digest</a>
        <h2 style="margin-top:1.2rem;">Phase 4</h2>
        <a href="tutor.html"><span class="dot" style="background:var(--cyan);"></span> Ask the tutor</a>
        <a href="dashboard.html"><span class="dot" style="background:var(--green);"></span> My dashboard</a>
      </aside>
      <div class="learn-content">
        <article class="prose">
          {lesson['plain']}
          <h2>What is really happening</h2>
          {lesson['what']}
          <h2>Equations</h2>
          {equations}
          <h2>A concrete example</h2>
          <p>{esc(lesson['example'])}</p>
          <h2>Common misconceptions</h2>
          <div class="misconceptions">{misconceptions}</div>
          <h2>Check your understanding</h2>
          <div class="quiz">{check}</div>
        </article>
        {sim_block}
        {ask_card}
        {research_update_block}
        <div class="lesson-nav">
          <a class="btn btn-secondary" href="{f'learn-{prev_obj["slug"]}.html' if prev_obj else 'learn.html'}">← Previous</a>
          <a class="btn btn-primary" href="{f'learn-{next_obj["slug"]}.html' if next_obj else 'simulations.html'}">Next lesson →</a>
        </div>
      </div>
    </div>
  </div>
</section>
""",
        active="learn",
        schema_type="LearningResource",
        extra_head='<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org",
            "@type": "LearningResource",
            "name": lesson["title"],
            "description": lesson["short"],
            "educationalLevel": lesson["level"],
            "teaches": lesson["topics"],
        }, ensure_ascii=False) + "</script>",
        scripts='<script src="assets/progress.js?v=20261218b" defer></script>',
    )


def term_page(term: dict) -> str:
    examples = "".join(f"<li>{esc(x)}</li>" for x in term["examples"])
    applications = "".join(f"<li>{esc(x)}</li>" for x in term["applications"])
    related = "".join(f'<a href="{esc(url)}">{esc(label)}</a>' for label, url in term["related"])
    references = "".join(f"<li>{esc(x)}</li>" for x in term["references"])
    equations = "".join(f'<div><span class="text-small mono" style="color:var(--muted-2);">{esc(label)}</span>{eq}</div>' for label, eq in term["equations"])

    return layout(
        term["term"],
        term["definition"],
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="encyclopedia.html">Encyclopedia</a><span>/</span><span>{esc(term['term'])}</span></div>
    <div class="badge-row" style="margin-bottom:0.8rem;">{badge("Encyclopedia", "blue")}{badge("A–Z entry", "cyan")}</div>
    <h1>{esc(term['term'])}</h1>
    <p class="lead">{esc(term['definition'])}</p>
    <div class="page-hero-meta">{badge("Original educational entry", "green")}{badge("Prototype scope", "amber")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="term-page">
      <div class="term-main">
        <div class="definition-card"><p>{esc(term['definition'])}</p></div>
        <div class="term-section">
          <h2>Detailed explanation</h2>
          {term['detail']}
        </div>
        <div class="term-section">
          <h2>Equations</h2>
          {equations}
        </div>
        <div class="term-section">
          <h2>Visual explanation</h2>
          {term['visual']}
        </div>
        <div class="term-section">
          <h2>Real-world examples</h2>
          <ul>{examples}</ul>
        </div>
        <div class="term-section">
          <h2>Practical applications</h2>
          <ul>{applications}</ul>
        </div>
        <div class="term-section">
          <h2>Related concepts</h2>
          <div class="related-list">{related}</div>
        </div>
        <div class="term-section">
          <h2>References</h2>
          <ol class="ref-list">{references}</ol>
        </div>
      </div>
      <aside class="term-aside">
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Quick reference", "cyan")}</div>
          <h3 class="mt-0">At a glance</h3>
          <p class="text-small">{esc(term['definition'])}</p>
          <p class="text-small" style="margin-top:0.8rem;"><strong>Pronunciation:</strong> {esc(term['pronunciation'])}</p>
        </div>
        <div class="card mt-3">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Use it", "blue")}</div>
          <h3 class="mt-0">How to use this entry</h3>
          <p class="text-small">Start with the definition, then read the detailed explanation and equations. Use the visual and examples to connect the idea to concrete phenomena.</p>
        </div>
        <div class="card mt-3">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Phase 4", "cyan")}</div>
          <h3 class="mt-0">Ask and track</h3>
          <p class="text-small">Ask the retrieval tutor about this term, or open your local dashboard to track lessons, attempts, and bookmarks.</p>
          <div class="data-actions">
            <a class="btn btn-secondary btn-sm" href="tutor.html?q={esc(term['term'])}">Ask the tutor</a>
            <a class="btn btn-ghost btn-sm" href="dashboard.html">Dashboard</a>
          </div>
        </div>
        <div class="card mt-3">
          <button class="btn btn-secondary btn-sm" type="button" data-bookmark="{esc(term['term'])}" aria-pressed="false">Bookmark</button>
        </div>
      </aside>
    </div>
  </div>
</section>
""",
        active="encyclopedia",
        schema_type="DefinedTerm",
    )


def scientists_page() -> str:
    cards = ""
    for s in SCIENTISTS:
        initials = "".join(part[0] for part in s["name"].split()[:2])
        cards += f"""
        <a class="scientist-card" href="scientist-{s['slug']}.html">
          <div class="portrait"><span>{esc(initials)}</span></div>
          <h3>{esc(s['name'])}</h3>
          <div class="dates">{esc(s['dates'])}</div>
          <p>{esc(s['field'])}</p>
        </a>
        """
    return layout(
        "Great Quantum Physicists",
        "Profiles of influential physicists, including Planck, Einstein, Bohr, Heisenberg, Schrödinger, Feynman, Dirac, Bose, and Bell.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Scientists</span></div>
    <span class="eyebrow">People</span>
    <h1>Great quantum physicists</h1>
    <p class="lead">Profiles of scientists whose work shaped quantum theory, atomic physics, foundations, and quantum information. Each profile includes contributions, equations, experiments, significance, and a timeline.</p>
    <div class="page-hero-meta">{badge("9 profiles", "green")}{badge("Historical + foundational", "blue")}{badge("Prototype scope", "amber")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Index</span>
      <h2 class="section-title">Meet the people</h2>
      <p class="section-subtitle">Portraits are typographic placeholders; add licensed photographs when available.</p>
    </div>
    <div class="scientist-grid">{cards}</div>
  </div>
</section>
""",
        active="scientists",
    )


def scientist_page(s: dict) -> str:
    initials = "".join(part[0] for part in s["name"].split()[:2])
    timeline = "".join(
        f'<div class="timeline-item"><span>{esc(year)}</span><strong>{esc(title)}</strong><p>{esc(detail)}</p></div>'
        for year, title, detail in s["timeline"]
    ) if all(len(item) == 3 for item in s["timeline"]) else "".join(
        f'<div class="timeline-item"><span>{esc(item[0])}</span><strong>{esc(item[1])}</strong></div>'
        for item in s["timeline"]
    )
    equations = "".join(f'<div><span class="text-small mono" style="color:var(--muted-2);">{esc(label)}</span>{eq}</div>' for label, eq in s["equations"])
    contributions = "".join(f"<li>{esc(x)}</li>" for x in s["contributions"])
    experiments = "".join(f"<li>{esc(x)}</li>" for x in s["experiments"])
    related = "".join(f'<a href="{esc(url)}">{esc(label)}</a>' for label, url in s["related"])
    references = "".join(f"<li>{esc(x)}</li>" for x in s["references"])
    return layout(
        s["name"],
        f"{s['name']}: {s['lead']}",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="scientists.html">Scientists</a><span>/</span><span>{esc(s['name'])}</span></div>
    <div class="profile-hero">
      <div class="profile-portrait">
        <span>{esc(initials)}</span>
        <span class="portrait-note">Typographic portrait placeholder<br>Add a licensed photograph here.</span>
      </div>
      <div class="profile-head">
        <div class="badge-row">{badge("Physicist", "blue")}{badge("Profile", "cyan")}</div>
        <h1>{esc(s['name'])}</h1>
        <div class="dates">{esc(s['dates'])} · {esc(s['field'])}</div>
        <p class="lead">{esc(s['lead'])}</p>
        <div class="badge-row" style="margin-top:1rem;">{badge("Prototype profile", "amber")}{badge("Original educational text", "green")}</div>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="profile-layout">
      <div class="profile-main">
        <article class="prose">
          {s['bio']}
          <h2>Major contributions</h2>
          <ul>{contributions}</ul>
          <h2>Equations and ideas</h2>
          {equations}
          <h2>Important experiments / work</h2>
          <ul>{experiments}</ul>
          <h2>Historical significance</h2>
          <p>{esc(s['significance'])}</p>
          <h2>Timeline</h2>
          <div class="timeline">{timeline}</div>
          <h2>References</h2>
          <ol class="ref-list">{references}</ol>
        </article>
        <div class="lesson-nav">
          <a class="btn btn-secondary" href="scientists.html">← All scientists</a>
          <a class="btn btn-primary" href="research.html">Explore research →</a>
        </div>
      </div>
      <aside class="profile-aside">
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("At a glance", "cyan")}</div>
          <h3 class="mt-0">{esc(s['name'])}</h3>
          <p class="text-small">{esc(s['dates'])}</p>
          <p class="text-small">{esc(s['field'])}</p>
          <blockquote class="text-small" style="margin:1rem 0 0;color:var(--muted);border-left:2px solid var(--cyan);padding-left:0.8rem;">“{esc(s['quote'])}”</blockquote>
        </div>
        <div class="card mt-3">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Related", "blue")}</div>
          <div class="related-list">{related}</div>
        </div>
        <div class="card mt-3">
          <button class="btn btn-secondary btn-sm" type="button" data-bookmark="{esc(s['name'])}" aria-pressed="false">Bookmark profile</button>
        </div>
      </aside>
    </div>
  </div>
</section>
""",
        active="scientists",
        schema_type="Person",
    )


def clip(value: str, limit: int) -> str:
    value = str(value)
    return value if len(value) <= limit else value[: limit - 1].rsplit(" ", 1)[0] + "…"


def strip_html(value: Any) -> str:
    text = re.sub(r"<[^>]+>", " ", str(value))
    return html.unescape(re.sub(r"\s+", " ", text)).strip()


def tutor_entries() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []

    def add(title: str, url: str, kind: str, level: str, topics: list[str], text: str) -> None:
        entries.append({
            "title": str(title),
            "url": str(url),
            "type": str(kind),
            "level": str(level or "Intermediate"),
            "topics": [str(topic) for topic in topics],
            "text": strip_html(text)[:2600],
        })

    for lesson in LESSONS:
        add(
            lesson["title"],
            f"learn-{lesson['slug']}.html",
            "Lesson",
            lesson.get("level", "Intermediate"),
            lesson.get("topics", []),
            lesson.get("short", "") + " " + " ".join(lesson.get("topics", [])) + " " + strip_html(lesson.get("plain", "")),
        )
    for term in TERMS:
        add(
            term["term"],
            f"term-{term['slug']}.html",
            "Term",
            "Intermediate",
            [term["term"]],
            term.get("definition", "") + " " + term.get("detail", "") + " " + " ".join(term.get("examples", [])) + " " + " ".join(term.get("applications", [])),
        )
    for scientist in SCIENTISTS:
        add(
            scientist["name"],
            f"scientist-{scientist['slug']}.html",
            "Scientist",
            "Intermediate",
            [scientist.get("field", "")],
            scientist.get("lead", "") + " " + scientist.get("field", ""),
        )
    for paper in RESEARCH:
        add(
            paper["title"],
            f"research-{paper['slug']}.html",
            "Research seed",
            paper.get("level", "Intermediate"),
            [paper.get("type", "Research")],
            paper.get("short", "") + " " + paper.get("beginner", "") + " " + paper.get("why", ""),
        )
    for item in APPROVED_ITEMS:
        add(
            item.get("title", "Pipeline item"),
            f"research-{item.get('slug', 'item')}.html",
            "Approved pipeline item",
            item.get("level", "Intermediate"),
            item.get("topics", []),
            item.get("title", "") + " " + " ".join(item.get("topics", [])) + " " + item.get("beginner_summary", "") + " " + item.get("why_it_matters", ""),
        )
    for sim in SIMULATIONS:
        add(
            sim["title"],
            f"sim-{sim['slug']}.html",
            "Simulation",
            sim.get("level", "Intermediate"),
            [sim.get("formula", "")],
            sim.get("short", "") + " " + sim.get("formula", "") + " " + sim.get("note", ""),
        )
    for quiz in QUIZZES:
        prompts = " ".join(
            str(question.get("prompt", "")) + " " + " ".join(question.get("options", [])) + " " + str(question.get("explanation", ""))
            for question in quiz.get("questions", [])
        )
        add(
            quiz["title"],
            f"quiz-{quiz['slug']}.html",
            "Quiz",
            quiz.get("level", "Intermediate"),
            [quiz.get("level", "")],
            quiz.get("short", "") + " " + prompts,
        )
        add(
            quiz["title"] + " — Assessment",
            f"assessment-{quiz['slug']}.html",
            "Assessment",
            quiz.get("level", "Intermediate"),
            [quiz.get("level", "")],
            quiz.get("short", "") + " Formal assessment with review and a 70% pass mark. " + prompts,
        )
    return entries


BROAD_TOPIC_MAP = {
    "qubits": {"quantum information", "quantum computing"},
    "qubit": {"quantum information", "quantum computing"},
    "measurement": {"foundations", "quantum information"},
    "probability": {"foundations"},
    "wave": {"quantum optics", "foundations"},
    "wave mechanics": {"quantum optics", "foundations"},
    "wave packets": {"quantum optics", "foundations"},
    "particle": {"quantum optics", "foundations"},
    "uncertainty": {"foundations"},
    "tunneling": {"quantum optics", "foundations"},
    "barriers": {"quantum optics", "foundations"},
    "applications": {"foundations"},
    "decoherence": {"foundations"},
    "interpretations": {"foundations"},
    "gates": {"quantum computing", "quantum information"},
    "quantum information": {"quantum information"},
    "quantum computing": {"quantum computing"},
    "quantum optics": {"quantum optics"},
    "foundations": {"foundations"},
}


def research_updates_for(topics: list[str], limit: int = 3) -> list[dict[str, Any]]:
    wanted = {str(topic).lower() for topic in topics if topic}
    broad: set[str] = set()
    for topic in list(wanted):
        broad.update(BROAD_TOPIC_MAP.get(topic, set()))
    wanted.update(broad)
    matched = []
    for item in sorted(APPROVED_ITEMS, key=lambda entry: str(entry.get("date", "")), reverse=True):
        item_topics = {str(topic).lower() for topic in item.get("topics", [])}
        if wanted & item_topics:
            matched.append(item)
        if len(matched) >= limit:
            break
    return matched


def tutor_page() -> str:
    items = tutor_entries()
    suggestion_buttons = "".join(
        f'<button type="button" data-tutor-query="{esc(question)}">{esc(question)}</button>'
        for question in TUTOR_SUGGESTIONS
    )
    return layout(
        "Ask the Quantum Tutor",
        "A retrieval-based quantum physics tutor that returns cited excerpts from lessons, terms, scientists, simulations, quizzes, and approved research.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Tutor</span></div>
    <span class="eyebrow">Phase 4 · assistant</span>
    <h1>Ask the quantum tutor</h1>
    <p class="lead">Ask a question and the tutor returns the closest indexed explanations, with links to the full source. It is a retrieval prototype, not an LLM: it does not invent answers and it does not replace a teacher.</p>
    <div class="page-hero-meta">
      {badge(str(len(items)) + " indexed entries", "green")}
      {badge("Retrieval, not generation", "cyan")}
      {badge("No LLM endpoint required", "blue")}
    </div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="tutor-layout">
      <div class="tutor-panel card">
        <div class="tutor-head">
          <div>
            <span class="eyebrow">Ask</span>
            <h2>Quantum tutor</h2>
          </div>
          <div class="badge-row">{badge("Local retrieval", "green")}{badge("Cited excerpts", "cyan")}</div>
        </div>
        <form class="tutor-form" id="tutor-form">
          <label for="tutor-input">Question about quantum physics</label>
          <textarea id="tutor-input" class="tutor-input" rows="4" placeholder="e.g. What is quantum superposition?" autocomplete="off"></textarea>
          <div class="tutor-suggestions" aria-label="Suggested questions">{suggestion_buttons}</div>
          <div><button class="btn btn-primary" type="submit">Ask tutor <span class="arrow">→</span></button></div>
        </form>
        <div id="tutor-log" class="tutor-log" aria-live="polite">
          <div class="tutor-empty">Ask a question to see the closest indexed explanations. Try “superposition”, “entanglement”, “qubit”, or “Bell”.</div>
        </div>
      </div>
      <aside class="tutor-aside">
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("How it works", "cyan")}</div>
          <h3 class="mt-0">Retrieved, not guessed</h3>
          <p class="text-small">The tutor matches your question against titles, topics, and short texts from the site's lessons, encyclopedia entries, scientists, simulations, quizzes, and approved research items. It shows the best excerpts and links to the source.</p>
        </div>
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Limits", "amber")}</div>
          <h3 class="mt-0">What it can't do</h3>
          <p class="text-small">{esc(TUTOR_DISCLAIMER)} It cannot solve a problem for you, verify a new claim, or replace lab work. If it has no match, it says so instead of inventing an answer.</p>
        </div>
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Suggested", "green")}</div>
          <h3 class="mt-0">Good first questions</h3>
          <ul class="text-small" style="margin-left:1rem;color:var(--muted);">
            <li>What is the difference between a wave and a particle?</li>
            <li>Why does the double-slit pattern build up one dot at a time?</li>
            <li>What is entanglement, and why is it not signalling?</li>
            <li>How does a qubit differ from a bit?</li>
          </ul>
          <p class="text-small" style="margin-top:0.8rem;">{esc(TUTOR_DISCLAIMER)}</p>
        </div>
      </aside>
    </div>
  </div>
</section>
""",
        active="tutor",
        scripts='<script>window.__TUTOR__ = ' + json.dumps({"items": items}, ensure_ascii=False) + ';</script><script src="assets/phase4.js?v=20261218b" defer></script>',
    )


def dashboard_page() -> str:
    dashboard_data = {
        "lessons": [
            {
                "slug": lesson["slug"],
                "title": lesson["title"],
                "level": lesson.get("level", "Intermediate"),
                "url": f"learn-{lesson['slug']}.html",
                "topics": lesson.get("topics", []),
            }
            for lesson in LESSONS
        ],
        "quizzes": [
            {
                "slug": quiz["slug"],
                "title": quiz["title"],
                "level": quiz.get("level", "Intermediate"),
                "url": f"quiz-{quiz['slug']}.html",
            }
            for quiz in QUIZZES
        ],
        "paths": [{"slug": path["slug"], "title": path["title"], "url": "paths.html"} for path in PATHS],
    }
    return layout(
        "My Dashboard",
        "A browser-local dashboard for Enqodex Quantum: profile, lesson progress, quiz and assessment history, bookmarks, recommendations, and backups.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>My dashboard</span></div>
    <span class="eyebrow">Phase 4 · personal</span>
    <h1>My dashboard</h1>
    <p class="lead">Track your learning in this browser: a local profile, completed lessons, saved quiz and assessment attempts, bookmarks, and a recommended next step. There is no server login or cross-device sync.</p>
    <div class="page-hero-meta">
      {badge("Browser-local", "green")}
      {badge("No server account", "blue")}
      {badge("Export / import backup", "cyan")}
    </div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="dashboard-layout">
      <div class="dashboard-main">
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge("Profile", "violet")}{badge("Stored locally", "green")}</div>
          <div id="dashboard-identity"></div>
          <form id="profile-form" class="profile-form" style="margin-top:1rem;">
            <div class="field">
              <label for="profile-name">Display name</label>
              <input id="profile-name" name="name" type="text" minlength="2" maxlength="60" placeholder="How should the dashboard address you?" autocomplete="nickname">
            </div>
            <div class="field">
              <label for="profile-level">Level</label>
              <select id="profile-level" name="level">
                {''.join(f'<option value="{esc(level)}">{esc(level)}</option>' for level in PROFILE_LEVELS)}
              </select>
            </div>
            <div><button class="btn btn-primary btn-sm" type="submit">Save local profile</button></div>
          </form>
          <p id="profile-status" class="form-status" role="status" aria-live="polite"></p>
        </div>

        <div id="dashboard-stats" class="dashboard-stats" aria-live="polite"></div>

        <div class="card dashboard-section">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Recommended next", "cyan")}</div>
          <h2 class="mt-0">Keep moving</h2>
          <div id="dashboard-next"></div>
        </div>

        <div class="card dashboard-section">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Activity", "blue")}</div>
          <h2 class="mt-0">Recent attempts</h2>
          <div id="dashboard-activity" class="activity-list"></div>
        </div>

        <div class="card dashboard-section">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Lessons", "green")}</div>
          <h2 class="mt-0">Completed lessons</h2>
          <div id="dashboard-lessons" class="compact-list"></div>
        </div>

        <div class="card dashboard-section">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Bookmarks", "violet")}</div>
          <h2 class="mt-0">Bookmarks</h2>
          <div id="dashboard-bookmarks" class="compact-list"></div>
        </div>

        <div class="card dashboard-section">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Assessments", "amber")}</div>
          <h2 class="mt-0">Assessment results</h2>
          <div id="dashboard-assessments" class="activity-list"></div>
        </div>

        <div class="card dashboard-section">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Backup", "cyan")}</div>
          <h2 class="mt-0">Backup and reset</h2>
          <p class="text-small">Download a JSON backup of your profile, progress, activity, and bookmarks. Import a backup to restore it in this browser. Reset actions are local and cannot be undone.</p>
          <div class="data-actions">
            <button class="btn btn-secondary btn-sm" type="button" data-export>Download backup</button>
            <button class="btn btn-secondary btn-sm" type="button" data-import-open>Import backup</button>
            <input id="import-file" type="file" accept="application/json,.json" hidden>
            <button class="btn btn-ghost btn-sm" type="button" data-reset-profile>Remove profile</button>
            <button class="btn btn-ghost btn-sm" type="button" data-reset-activity>Clear activity</button>
            <button class="btn btn-ghost btn-sm" type="button" data-reset-all>Clear all data</button>
          </div>
          <p id="data-status" class="form-status" role="status" aria-live="polite"></p>
        </div>
      </div>

      <aside class="dashboard-aside">
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Privacy", "amber")}</div>
          <h3 class="mt-0">What stays in this browser</h3>
          <p class="text-small">Your profile, progress, quiz/assessment attempts, and bookmarks are stored in <code>localStorage</code> on this device. They are not sent to a server, and they are not available on another device or browser. Clear them at any time with the controls above or your browser's site data settings.</p>
        </div>
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Accounts", "blue")}</div>
          <h3 class="mt-0">Local profile, not a login</h3>
          <p class="text-small">This is a display-name preference, not an authenticated account. There is no password, identity verification, or server-side session. For a multi-user production site, use a proper identity provider and server-side storage.</p>
        </div>
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Levels", "green")}</div>
          <h3 class="mt-0">Choosing a level</h3>
          <p class="text-small"><strong>Foundational:</strong> start with plain-language lessons and self-check quizzes. <strong>Intermediate:</strong> use equations, examples, and assessments. <strong>Advanced:</strong> go into technical explanations, research summaries, and simulations. The level is a preference; it does not lock content.</p>
        </div>
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Phase 4", "cyan")}</div>
          <h3 class="mt-0">What's new</h3>
          <ul class="text-small" style="margin-left:1rem;color:var(--muted);">
            {"".join(f"<li><strong>{esc(title)}</strong> — {esc(text)}</li>" for title, text in PHASE4_FEATURES)}
          </ul>
        </div>
      </aside>
    </div>
  </div>
</section>

<noscript><div class="container"><div class="callout warn">This dashboard uses JavaScript for local storage. Enable JavaScript to save and view your learning data.</div></div></noscript>
""",
        active="dashboard",
        scripts='<script>window.__DASHBOARD_DATA__ = ' + json.dumps(dashboard_data, ensure_ascii=False) + ';</script><script src="assets/phase4.js?v=20261218b" defer></script>',
    )


def pipeline_type_badge(item: dict) -> str:
    if item.get("peer_reviewed"):
        return badge("Peer-reviewed article", "green")
    if item.get("type") == "Preprint":
        return badge("Preprint", "amber")
    return badge(item.get("type", "Research item"), "blue")


def pipeline_card(item: dict) -> str:
    url = f"research-{esc(item['slug'])}.html"
    return f"""
        <a class="research-card" href="{url}">
          <div class="badge-row" style="margin-bottom:0.6rem;">{pipeline_type_badge(item)}{badge("Approved pipeline", "violet")}{badge("Human-approved", "green")}</div>
          <div class="date">{esc(item.get('date', ''))} · {esc(item.get('venue', ''))}</div>
          <h3>{esc(item.get('title', ''))}</h3>
          <p>{esc(clip(item.get('beginner_summary', ''), 240))}</p>
          <div class="badge-row" style="margin-top:auto;padding-top:1rem;">{badge(str(item.get('level', 'Intermediate')), "violet")}{card_cta("Read approved summary")}</div>
        </a>
        """


def research_pipeline_page(item: dict) -> str:
    refs = "".join(f"<li>{esc(x)}</li>" for x in item.get("references", []))
    doi = item.get("doi") or "—"
    doi_html = f'<a href="https://doi.org/{esc(doi)}" rel="noopener">{esc(doi)}</a>' if item.get("doi") else "—"
    source_url = item.get("source_url") or "#"
    return layout(
        item.get("title", "Pipeline item"),
        item.get("beginner_summary", "")[:300],
        f"""
<section class="article-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="research.html">Research</a><span>/</span><span>Pipeline item</span></div>
    <div class="badge-row" style="margin-bottom:0.8rem;">{pipeline_type_badge(item)}{badge("Approved pipeline", "violet")}{badge("Human-approved", "green")}{badge(str(item.get("level", "Intermediate")), "blue")}</div>
    <h1>{esc(item.get('title', ''))}</h1>
    <div class="article-meta">
      <span>{esc(item.get('authors', 'Unknown authors'))}</span>
      <span class="sep">·</span>
      <span>{esc(item.get('date', ''))}</span>
      <span class="sep">·</span>
      <span>{esc(item.get('venue', item.get('source', '')))}</span>
      <span class="sep">·</span>
      <span>{doi_html}</span>
    </div>
    <div style="margin-top:1rem;"><a class="btn btn-secondary btn-sm" href="research.html">← All research</a></div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="article-layout">
      <div class="article-main">
        <div class="callout" style="margin-bottom:1.5rem;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
          <div><strong>Approved pipeline item:</strong> this summary was prepared by the research pipeline and approved through the editorial review workflow. Summary method: {esc(item.get('summary_method', 'extractive_fallback'))}. Reviewed by {esc(item.get('reviewed_by', 'Nikhil Gupta'))} on {esc(item.get('reviewed_at', ''))[:10]}.</div>
        </div>
        <article class="prose">
          <h2>Beginner-friendly summary</h2>
          <p>{esc(item.get('beginner_summary', ''))}</p>
          <h2>Technical explanation</h2>
          <p>{esc(item.get('technical_summary', ''))}</p>
          <h2>Why it matters</h2>
          <p>{esc(item.get('why_it_matters', ''))}</p>
          <h2>Key results</h2>
          <p>{esc(item.get('key_results', ''))}</p>
          <h2>Potential applications</h2>
          <p>{esc(item.get('applications', ''))}</p>
          <h2>Source</h2>
          <p><a href="{esc(source_url)}" rel="noopener">{esc(item.get('source', 'Source'))}</a></p>
          <h2>References</h2>
          <ol class="ref-list">{refs}</ol>
        </article>
        <div class="lesson-nav">
          <a class="btn btn-secondary" href="research.html">← Research portal</a>
          <a class="btn btn-primary" href="simulations.html">Explore simulations →</a>
        </div>
      </div>
      <aside class="article-aside">
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Citation", "cyan")}</div>
          <h3 class="mt-0">Paper details</h3>
          <p class="text-small"><strong>Authors:</strong> {esc(item.get('authors', 'Unknown authors'))}</p>
          <p class="text-small"><strong>Published:</strong> {esc(item.get('date', ''))}</p>
          <p class="text-small"><strong>Venue:</strong> {esc(item.get('venue', item.get('source', '')))}</p>
          <p class="text-small"><strong>DOI:</strong> <span class="mono">{esc(doi)}</span></p>
          <p class="text-small"><strong>Topics:</strong> {esc(", ".join(item.get('topics', [])))}</p>
        </div>
        <div class="card mt-3">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Review status", "green")}</div>
          <h3 class="mt-0">Editorial status</h3>
          <p class="text-small">Approved by {esc(item.get('reviewed_by', 'Nikhil Gupta'))} on {esc(item.get('reviewed_at', ''))[:10]}.</p>
          <p class="text-small"><strong>Verification:</strong> {esc(item.get('verification', ''))}</p>
          <p class="text-small"><strong>Summary method:</strong> {esc(item.get('summary_method', ''))}</p>
          {f'<p class="text-small"><strong>Note:</strong> {esc(item.get("review_note", ""))}</p>' if item.get("review_note") else ''}
        </div>
        <div class="card mt-3">
          <button class="btn btn-secondary btn-sm" type="button" data-bookmark="{esc(item.get('title', ''))}" aria-pressed="false">Bookmark paper</button>
        </div>
      </aside>
    </div>
  </div>
</section>
""",
        active="research",
        schema_type="Article",
    )


def research_page() -> str:
    cards = ""
    for r in RESEARCH:
        cards += f"""
        <a class="research-card" href="research-{r['slug']}.html">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Peer-reviewed", "green")}{badge("Seed entry", "blue")}</div>
          <div class="date">{esc(r['date'])} · {esc(r['venue'])}</div>
          <h3>{esc(r['title'])}</h3>
          <p>{esc(r['short'])}</p>
          <div class="badge-row" style="margin-top:auto;padding-top:1rem;">{badge(r['level'], "violet")}{card_cta("Read summary")}</div>
        </a>
        """
    pending_count = len(QUEUE_DATA.get("items", []))
    approved_count = len(APPROVED_ITEMS)
    approved_cards = "".join(pipeline_card(item) for item in APPROVED_ITEMS)
    pipeline_section = f"""
<section class="section" style="background:rgba(10,24,54,0.35);">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Phase 3 pipeline</span>
      <h2 class="section-title">Daily research pipeline and editorial review</h2>
      <p class="section-subtitle">The pipeline gathers recent quantum-physics work, verifies source metadata, removes duplicates, classifies topics, and prepares summaries for review. Nothing is published until a human approves it.</p>
    </div>
    <div class="page-hero-meta">
      {badge(f"{approved_count} approved pipeline item{'s' if approved_count != 1 else ''}", "green" if approved_count else "amber")}
      {badge(f"{pending_count} pending review", "amber" if pending_count else "blue")}
      {badge("Human approval required", "rose")}
    </div>
    <div class="grid three">
      <div class="card"><div class="badge-row">{badge("Sources", "cyan")}</div><h3 class="mt-2">arXiv + OpenAlex</h3><p class="text-small">arXiv for quantum-physics preprints; OpenAlex for journal articles. Each record keeps its source, URL, DOI where available, and publication date.</p></div>
      <div class="card"><div class="badge-row">{badge("Verification", "green")}</div><h3 class="mt-2">Verify and dedupe</h3><p class="text-small">The pipeline checks abstracts, source links, and DOIs, then deduplicates by DOI or normalized title. Preprints are explicitly labeled.</p></div>
      <div class="card"><div class="badge-row">{badge("Editorial gate", "rose")}</div><h3 class="mt-2">No auto-publish</h3><p class="text-small">Generated items go to a review queue. Approval or rejection is a manual action with a note; only approved items can appear as public research.</p></div>
    </div>
    <div style="margin-top:1.5rem;">{approved_cards or '<div class="card"><h3>No approved pipeline items yet</h3><p class="text-small">Run <span class="mono">python3 research_pipeline.py</span>, then review the queue with <span class="mono">python3 review.py list</span>. Approved items will appear here.</p></div>'}</div>
    <div class="callout" style="margin-top:1.5rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M9 12h6M9 16h6M9 8h6"/><path d="m5 19-2-3 8-8 8 8-2 3H5Z"/></svg>
      <div><strong>Today:</strong> {pending_count} item(s) waiting in the internal review queue and {approved_count} approved pipeline item(s) published. <a href="research-digest.html">Read the daily digest</a> · <a href="tutor.html">Ask about a paper</a>.</div>
    </div>
  </div>
</section>
"""
    return layout(
            "Latest Quantum Research & Discoveries",
            "A curated research portal with peer-reviewed seed papers, a Phase 3 pipeline, verified source metadata, and an editorial review gate.",
            f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Research</span></div>
        <span class="eyebrow">Research portal</span>
        <h1>Latest quantum research & discoveries</h1>
        <p class="lead">A research hub for discoveries, papers, and developments. The Phase 3 pipeline monitors arXiv and OpenAlex, verifies metadata, deduplicates, classifies, and prepares summaries. Approved items become public research; pending items remain in the internal review queue.</p>
        <div class="page-hero-meta">
          {badge("6 seed papers", "green")}
          {badge(f"{approved_count} approved pipeline item{'s' if approved_count != 1 else ''}", "violet" if approved_count else "amber")}
          {badge("Human approval required", "rose")}
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:1rem;">
      <div class="container">
        <div class="callout warn" style="margin-bottom:1.8rem;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
          <div><strong>Editorial gate:</strong> the six seed entries are real, peer-reviewed prototype content. Approved pipeline items are published with their review metadata; pending items remain in the internal queue and are not linked from this public page. Preprints and unverified claims are labeled, never presented as peer-reviewed findings.</div>
        </div>
        <div class="research-grid">{cards}</div>
      </div>
    </section>

    {pipeline_section}

<section class="section" style="background:rgba(10,24,54,0.35);">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Standards</span>
      <h2 class="section-title">How research is labeled</h2>
      <p class="section-subtitle">Clear distinctions are essential. A preprint is not a peer-reviewed result, and an institutional news claim is not a validated discovery.</p>
    </div>
    <div class="grid three">
      <div class="card"><div class="badge-row">{badge("Peer-reviewed", "green")}</div><h3 class="mt-2">Journal article</h3><p class="text-small">Published in a peer-reviewed venue, with metadata and DOI where available. The seed entries use this label.</p></div>
      <div class="card"><div class="badge-row">{badge("Preprint", "amber")}</div><h3 class="mt-2">Not peer-reviewed</h3><p class="text-small">A preprint may be valuable, but it has not completed peer review. It must be labeled and reviewed before publication.</p></div>
      <div class="card"><div class="badge-row">{badge("Unverified", "rose")}</div><h3 class="mt-2">Claim not yet checked</h3><p class="text-small">Claims without a reliable source or verification should not be presented as findings. Escalate for review instead.</p></div>
    </div>
  </div>
</section>
""",
        active="research",
    )


def research_page_article(r: dict) -> str:
    refs = "".join(f"<li>{esc(x)}</li>" for x in r["references"])
    return layout(
        r["title"],
        r["short"],
        f"""
<section class="article-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="research.html">Research</a><span>/</span><span>Seed entry</span></div>
    <div class="badge-row" style="margin-bottom:0.8rem;">{badge("Peer-reviewed", "green")}{badge("Research seed", "blue")}{badge(r['level'], "violet")}</div>
    <h1>{esc(r['title'])}</h1>
    <div class="article-meta">
      <span>{esc(r['authors'])}</span>
      <span class="sep">·</span>
      <span>{esc(r['date'])}</span>
      <span class="sep">·</span>
      <span>{esc(r['venue'])}</span>
      <span class="sep">·</span>
      <span>{esc(r['type'])}</span>
    </div>
    <div style="margin-top:1rem;"><a class="btn btn-secondary btn-sm" href="research.html">← All research</a></div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="article-layout">
      <div class="article-main">
        <div class="callout warn" style="margin-bottom:1.5rem;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
          <div><strong>Seed entry:</strong> this is a real, peer-reviewed paper used as a curated prototype. The Phase 3 pipeline adds live sources, verifies metadata, prepares summaries, and requires editorial review before publication.</div>
        </div>
        <article class="prose">
          <h2>Beginner-friendly summary</h2>
          {r['beginner']}
          <h2>Technical explanation</h2>
          {r['technical']}
          <h2>Why it matters</h2>
          <p>{esc(r['why'])}</p>
          <h2>Key results</h2>
          <p>{esc(r['key_results'])}</p>
          <h2>Potential applications</h2>
          <p>{esc(r['applications'])}</p>
          <h2>Reference</h2>
          <ol class="ref-list">{refs}</ol>
          <p class="doi">DOI: <a href="https://doi.org/{esc(r['doi'])}" rel="noopener">{esc(r['doi'])}</a></p>
        </article>
        <div class="lesson-nav">
          <a class="btn btn-secondary" href="research.html">← Research portal</a>
          <a class="btn btn-primary" href="simulations.html">Explore simulations →</a>
        </div>
      </div>
      <aside class="article-aside">
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Citation", "cyan")}</div>
          <h3 class="mt-0">Paper details</h3>
          <p class="text-small"><strong>Authors:</strong> {esc(r['authors'])}</p>
          <p class="text-small"><strong>Published:</strong> {esc(r['date'])}</p>
          <p class="text-small"><strong>Venue:</strong> {esc(r['venue'])}</p>
          <p class="text-small"><strong>DOI:</strong> <span class="mono">{esc(r['doi'])}</span></p>
        </div>
        <div class="card mt-3">
          <div class="badge-row" style="margin-bottom:0.6rem;">{badge("Review status", "green")}</div>
          <h3 class="mt-0">Editorial status</h3>
          <p class="text-small">Seed entry. Human-reviewed prototype content. The Phase 3 pipeline requires approval for any automated or AI-generated content.</p>
        </div>
        <div class="card mt-3">
          <button class="btn btn-secondary btn-sm" type="button" data-bookmark="{esc(r['title'])}" aria-pressed="false">Bookmark paper</button>
        </div>
      </aside>
    </div>
  </div>
</section>
""",
        active="research",
        schema_type="Article",
    )


def research_digest_page() -> str:
    items = DIGEST.get("items", [])
    count = DIGEST.get("count", len(items))
    approved_count = sum(1 for item in items if item.get("status") == "approved")
    pending_count = count - approved_count
    generated = str(DIGEST.get("generated_at", ""))[:10] or "—"
    cards = ""
    for item in items:
        approved = item.get("status") == "approved"
        url = f"research-{esc(item['slug'])}.html" if approved else "#"
        status_badge = badge("Approved", "green") if approved else badge("Pending — not published", "amber")
        action = "Read approved summary" if approved else "Not published"
        if approved:
            card_open = f'<a class="research-card" href="{url}">'
            card_close = "</a>"
        else:
            card_open = '<div class="research-card">'
            card_close = "</div>"
        action_html = card_cta(action) if approved else '<span class="text-small">Not published</span>'
        cards += f"""
        {card_open}
          <div class="badge-row" style="margin-bottom:0.6rem;">{pipeline_type_badge(item)}{status_badge}{badge(esc(item.get("summary_method", "extractive_fallback")), "blue")}</div>
          <div class="date">{esc(item.get('date', ''))} · {esc(item.get('source', ''))} · {esc(item.get('venue', ''))}</div>
          <h3>{esc(item.get('title', ''))}</h3>
          <p>{esc(clip(item.get('beginner_summary', ''), 360))}</p>
          <div class="badge-row" style="margin-top:auto;padding-top:1rem;">{badge(str(item.get('level', 'Intermediate')), "violet")}{action_html}</div>
        {card_close}
        """
    if not cards:
        cards = '<div class="card"><h3>No new items in the latest run</h3><p class="text-small">Run <span class="mono">python3 research_pipeline.py</span> to fetch new quantum-physics work. The review queue retains pending items until they are approved or rejected.</p></div>'
    review_cta = '<a class="btn btn-primary" href="research.html">Back to research →</a>'
    review_note = (
        '<strong>Review required:</strong> this digest contains items awaiting editorial review. They are not published. '
        if pending_count
        else '<strong>Published digest:</strong> every item in this latest run has been approved through the editorial review workflow. Preprints remain labeled as preprints.'
    )
    return layout(
        "Daily Research Digest",
        "A daily digest of Phase 3 pipeline items with source, verification, summary-method, and editorial approval status; approved items are public, while pending items stay internal.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="research.html">Research</a><span>/</span><span>Daily digest</span></div>
    <span class="eyebrow">Phase 3 · daily digest</span>
    <h1>Today's quantum research digest</h1>
    <p class="lead">The latest pipeline run prepared {count} item(s): {approved_count} approved for publication and {pending_count} pending review. Each item includes metadata, an abstract, and a summary.</p>
    <div class="page-hero-meta">
      {badge(f"{approved_count} approved", "green" if approved_count else "amber")}
      {badge(f"{pending_count} pending review", "amber" if pending_count else "green")}
      {badge("Run " + esc(str(DIGEST.get('run_id', '—'))[:19]), "blue")}
      {badge("Generated " + esc(generated), "cyan")}
      {badge("Not for publication" if pending_count else "Approved for publication", "rose" if pending_count else "green")}
    </div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="callout warn" style="margin-bottom:1.8rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
      <div>{review_note} {('Pending items are not linked from this public digest.' if pending_count else '')}</div>
    </div>
    <div class="research-grid">{cards}</div>
    <div style="margin-top:1.5rem;">{review_cta}</div>
  </div>
</section>
""",
        active="phase3",
    )


def research_review_page() -> str:
    items = QUEUE_DATA.get("items", [])
    pending_count = len(items)
    last_run = str(QUEUE_DATA.get("generated_at", ""))[:10] or "—"
    cards = ""
    for item in items:
        cards += f"""
        <div class="card review-card">
          <div class="badge-row" style="margin-bottom:0.6rem;">{pipeline_type_badge(item)}{badge("Pending review", "amber")}{badge("ID: " + esc(item.get('id', '')), "blue")}</div>
          <h3>{esc(item.get('title', ''))}</h3>
          <div class="date">{esc(item.get('date', ''))} · {esc(item.get('source', ''))} · {esc(item.get('venue', ''))}</div>
          <p>{esc(clip(item.get('abstract', ''), 700))}</p>
          <p class="text-small"><strong>Verification:</strong> {esc(item.get('verification', ''))}<br>
          <strong>Summary method:</strong> {esc(item.get('summary_method', ''))} · <strong>Topics:</strong> {esc(", ".join(item.get('topics', [])))}</p>
          <pre class="code-block">python3 review.py approve {esc(item.get('id', ''))} --note "reviewed"</pre>
          <pre class="code-block">python3 review.py reject {esc(item.get('id', ''))} --note "not suitable"</pre>
        </div>
        """
    if not cards:
        cards = '<div class="card"><h3>Queue is empty</h3><p class="text-small">No pending items. Approved items are public; a new pipeline run will add items here for review.</p></div>'
    return layout(
        "Editorial Review Queue",
        "Internal editorial review queue for Phase 3 research pipeline items. Not for publication.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="research.html">Research</a><span>/</span><span>Review queue</span></div>
    <span class="eyebrow">Editorial control</span>
    <h1>Review queue</h1>
    <p class="lead">Pipeline output is prepared but unpublished. Review each item, then approve or reject it with a note. Only approved items can be included in public research pages.</p>
    <div class="page-hero-meta">
      {badge(f"{pending_count} pending", "amber" if pending_count else "green")}
      {badge("Last run " + esc(last_run), "blue")}
      {badge("Not for publication", "rose")}
    </div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="callout warn" style="margin-bottom:1.8rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9 2.4 18a2 2 0 0 0 1.7 3h15.8a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/></svg>
      <div><strong>Internal prototype page:</strong> this queue is part of the review workflow. It is not indexed and must not be treated as a publication. Use the local CLI commands shown on each card; the static site cannot approve items by itself.</div>
    </div>
    <div class="research-grid">{cards}</div>
    <div style="margin-top:1.5rem;"><a class="btn btn-secondary" href="research-digest.html">← Back to daily digest</a></div>
  </div>
</section>
""",
        active="phase3",
        extra_head='<meta name="robots" content="noindex">',
    )


def knowledge_map_page() -> str:
    positions = {
        "superposition": (110, 110),
        "doubleslit": (300, 80),
        "uncertainty": (300, 160),
        "bell": (490, 120),
        "qubit": (110, 240),
        "measurement": (300, 250),
        "entanglement": (490, 250),
        "decoherence": (300, 370),
        "cat": (110, 370),
        "teleportation": (500, 380),
        "tunneling": (600, 140),
        "qkd": (600, 250),
        "sensing": (600, 360),
        "errorcorrection": (600, 460),
    }
    tones = {
        "blue": "#4f8cff",
        "cyan": "#22d3ee",
        "violet": "#a855f7",
        "green": "#34d399",
        "amber": "#fbbf24",
        "rose": "#fb7185",
        "technology": "#f472b6",
    }
    edges = []
    for a, b in MAP_EDGES:
        if a in positions and b in positions:
            x1, y1 = positions[a]
            x2, y2 = positions[b]
            edges.append(f'<line class="map-edge" data-from="{esc(a)}" data-to="{esc(b)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    nodes = []
    for key, node in MAP_NODES.items():
        if key not in positions:
            continue
        x, y = positions[key]
        color = tones.get(node.get("tone", "blue"), "#4f8cff")
        nodes.append(
            f'<g class="map-node" data-map-node="{esc(key)}" data-kind="{esc(str(node.get("kind", "")))}" tabindex="0" role="button" aria-label="{esc(str(node["name"]))}">'
            f'<circle cx="{x}" cy="{y}" r="30" fill="#08162e" stroke="{color}" stroke-width="2"/>'
            f'<text x="{x}" y="{y + 4}" text-anchor="middle" fill="#dbe7ff" font-size="11" font-weight="600">{esc(str(node["name"]))}</text>'
            f"</g>"
        )
    map_data = json.dumps(MAP_NODES, ensure_ascii=False)
    return layout(
        "Quantum Knowledge Map",
        "An interactive, curated map connecting scientists, discoveries, theories, experiments, and applications.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Knowledge map</span></div>
    <span class="eyebrow">Knowledge map</span>
    <h1>Connect the ideas</h1>
    <p class="lead">A curated network of concepts, experiments, applications, and historical ideas. Click a node to see what it is and where it leads. Use the kind filters or the accessible list view to explore the graph.</p>
    <div class="page-hero-meta">{badge("Curated", "green")}{badge("14 nodes", "blue")}{badge("Phase 2 interactive", "cyan")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="map-shell">
      <div class="map-toolbar">
        <div class="map-legend" aria-label="Map legend">
          <span><i style="background:#4f8cff;"></i> Concept</span>
          <span><i style="background:#22d3ee;"></i> Experiment</span>
          <span><i style="background:#a855f7;"></i> Process</span>
          <span><i style="background:#34d399;"></i> Application</span>
          <span><i style="background:#fbbf24;"></i> Principle</span>
          <span><i style="background:#fb7185;"></i> Thought experiment</span>
          <span><i style="background:#f472b6;"></i> Technology</span>
        </div>
        <div class="map-controls">
          <div class="map-filters" role="group" aria-label="Filter map by kind">
            <button type="button" class="map-filter is-active" data-map-filter="all" aria-pressed="true">All</button>
            <button type="button" class="map-filter" data-map-filter="Concept" aria-pressed="false">Concept</button>
            <button type="button" class="map-filter" data-map-filter="Experiment" aria-pressed="false">Experiment</button>
            <button type="button" class="map-filter" data-map-filter="Process" aria-pressed="false">Process</button>
            <button type="button" class="map-filter" data-map-filter="Application" aria-pressed="false">Application</button>
            <button type="button" class="map-filter" data-map-filter="Principle" aria-pressed="false">Principle</button>
            <button type="button" class="map-filter" data-map-filter="Thought Experiment" aria-pressed="false">Thought experiment</button>
            <button type="button" class="map-filter" data-map-filter="Technology" aria-pressed="false">Technology</button>
          </div>
          <button type="button" class="btn btn-secondary btn-sm" data-map-list-toggle aria-expanded="false">List view</button>
        </div>
      </div>
      <div class="map-stage">
        <svg viewBox="0 0 700 540" role="group" aria-label="Curated quantum knowledge map">
          <defs>
            <pattern id="mapGrid" width="40" height="40" patternUnits="userSpaceOnUse">
              <path d="M40 0H0V40" fill="none" stroke="rgba(130,175,255,0.06)" stroke-width="1"/>
            </pattern>
          </defs>
          <rect width="700" height="540" fill="#050d20"/>
          <rect width="700" height="540" fill="url(#mapGrid)"/>
          {"".join(edges)}
          {"".join(nodes)}
        </svg>
      </div>
      <div class="map-list" id="map-list" hidden></div>
    </div>
    <div class="map-panel">
      <div class="map-info" id="map-info"></div>
      <div class="map-side">
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.5rem;">{badge("How to use", "cyan")}</div>
          <h3>Follow a thread</h3>
          <p>Select a node to see its description and related pages. Use the links to jump into a lesson, term, simulation, or paper.</p>
        </div>
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.5rem;">{badge("Curation", "green")}</div>
          <h3>Human-curated edges</h3>
          <p>Edges represent curated relationships with context. The prototype is a preview; a full graph will include source/confidence metadata and editorial approval.</p>
        </div>
        <div class="card">
          <div class="badge-row" style="margin-bottom:0.5rem;">{badge("Roadmap", "violet")}</div>
          <h3>Filters + list view</h3>
          <p>The prototype includes kind filters and a keyboard-friendly list index. A full graph will add field/era/level filters, source and confidence metadata, and editorial approval.</p>
        </div>
      </div>
    </div>
  </div>
</section>
""",
        active="map",
        extra_head="<script>window.MAP_DATA = " + map_data + "; window.MAP_DATA.default = 'superposition';</script>",
    )


def simulations_page() -> str:
    cards = ""
    for sim in SIMULATIONS:
        cards += f"""
        <a class="card" href="sim-{sim['slug']}.html" style="display:block;">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge(sim["level"], "blue")}{badge("Interactive", "cyan")}</div>
          <h3>{esc(sim["title"])}</h3>
          <p>{esc(sim["short"])}</p>
          <p class="mono text-small" style="color:var(--muted-2);margin-top:0.7rem;white-space:normal;">{esc(sim["formula"])}</p>
          {card_cta("Open simulation")}
        </a>
        """
    return layout(
        "Interactive Quantum Simulations",
        "Interactive models of double-slit interference, tunneling, uncertainty, qubits, entanglement, decoherence, wave–particle duality, and a Bell-state circuit.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Simulations</span></div>
    <span class="eyebrow">Interactive visualizations</span>
    <h1>Quantum simulations</h1>
    <p class="lead">Adjust parameters and observe idealized models. These are educational tools, not experimental predictions; each page states the model limits and the main assumptions.</p>
    <div class="page-hero-meta">{badge(str(len(SIMULATIONS)) + " simulations", "green")}{badge("Canvas 2D", "blue")}{badge("Phase 2", "cyan")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Simulations</span>
      <h2 class="section-title">Explore a model</h2>
      <p class="section-subtitle">Use the controls to change the idealized parameters. Compare the readout and the visual with the lesson explanation.</p>
    </div>
    <div class="grid three">{cards}</div>
    <div class="callout" style="margin-top:1.5rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
      <div><strong>Model limits:</strong> the simulations use simplified physics and normalized units. They are designed for intuition, not precision metrology or experimental design.</div>
    </div>
  </div>
</section>
""",
        active="simulations",
    )


def simulation_page(sim: dict) -> str:
    controls = ""
    for c in sim["controls"]:
        controls += f"""
        <div class="control">
          <label for="sim-{esc(c['id'])}">{esc(c['label'])} <strong data-out="{esc(c['id'])}">{esc(str(c['value']))} {esc(c.get('unit', ''))}</strong></label>
          <input id="sim-{esc(c['id'])}" type="range" min="{esc(c['min'])}" max="{esc(c['max'])}" step="{esc(c['step'])}" value="{esc(c['value'])}" data-param="{esc(c['id'])}">
        </div>
        """
    readouts = ""
    for r in sim["readouts"]:
        readouts += f'<div><span>{esc(r["label"])}</span><strong data-readout="{esc(r["id"])}">—</strong></div>'
    other = [s for s in SIMULATIONS if s["slug"] != sim["slug"]]
    related = "".join(f'<a href="sim-{s["slug"]}.html">{esc(s["title"])}</a>' for s in other[:3])
    return layout(
        sim["title"],
        sim["short"],
        f"""
<section class="sim-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="simulations.html">Simulations</a><span>/</span><span>{esc(sim['title'])}</span></div>
    <div class="badge-row" style="margin-bottom:0.8rem;">{badge(sim["level"], "blue")}{badge("Interactive", "cyan")}{badge("Idealized model", "amber")}</div>
    <h1>{esc(sim['title'])}</h1>
    <p class="lead">{esc(sim['short'])}</p>
    <div class="eq" style="max-width:1000px;">{esc(sim['formula'])}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="sim-shell">
      <div>
        <div class="sim-stage-large">
          <canvas id="sim-canvas" data-sim="{esc(sim['slug'])}" aria-label="{esc(sim['title'])} interactive simulation"></canvas>
        </div>
        <div class="sim-note">{esc(sim['note'])}</div>
        <div class="sim-related">{related}</div>
      </div>
      <aside class="sim-controls" aria-label="Simulation controls">
        <h2>Controls</h2>
        <p>Adjust the idealized parameters.</p>
        {controls}
        <div class="readout">{readouts}</div>
        <div class="sim-actions">
          <button class="btn btn-secondary btn-sm" type="button" data-sim-reset>Reset</button>
          <a class="btn btn-primary btn-sm" href="simulations.html">All simulations</a>
        </div>
      </aside>
    </div>
  </div>
</section>
""",
        active="simulations",
        extra_head=f'<script>window.SIM_KEY = "{esc(sim["slug"])}";</script>',
        scripts='<script src="assets/simulations.js" defer></script>',
    )


def quizzes_page() -> str:
    cards = ""
    for quiz in QUIZZES:
        cards += f"""
        <a class="quiz-card" href="quiz-{quiz['slug']}.html">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge(quiz["level"], "blue")}{badge(str(len(quiz["questions"])) + " questions", "cyan")}</div>
          <h3>{esc(quiz["title"])}</h3>
          <p>{esc(quiz["short"])}</p>
          <div class="quiz-meta"><span>Instant feedback</span><span>Self-check</span></div>
        </a>
        """
    return layout(
        "Quantum Quizzes",
        "Short self-check quizzes on superposition, the double slit, tunneling, qubits, wave–particle duality, and decoherence.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Quizzes</span></div>
    <span class="eyebrow">Self-assessment</span>
    <h1>Quizzes</h1>
    <p class="lead">Short quizzes with immediate feedback. They are learning aids, not formal assessments; read the explanations and revisit the related lessons when needed.</p>
    <div class="page-hero-meta">{badge(str(len(QUIZZES)) + " quizzes", "green")}{badge("3–4 questions", "blue")}{badge("Instant feedback", "cyan")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Choose a quiz</span>
      <h2 class="section-title">Test your understanding</h2>
      <p class="section-subtitle">Each quiz focuses on one core idea and includes a short explanation after each answer.</p>
    </div>
    <div class="quiz-grid">{cards}</div>
  </div>
</section>
""",
        active="quizzes",
    )


def quiz_page(q: dict) -> str:
    prompts = ""
    for i, item in enumerate(q["questions"]):
        options = ""
        for j, option in enumerate(item["options"]):
            options += f"""
            <label class="quiz-option">
              <input type="radio" name="q{i}" value="{j}">
              <span>{esc(option)}</span>
            </label>
            """
        prompts += f"""
        <div class="quiz-prompt">
          <h2>{i + 1}. {esc(item['prompt'])}</h2>
          <div class="quiz-options">{options}</div>
          <div class="quiz-feedback" data-feedback="{i}"></div>
        </div>
        """
    data = json.dumps(QUIZZES, ensure_ascii=False)
    return layout(
        q["title"],
        q["short"],
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="quizzes.html">Quizzes</a><span>/</span><span>{esc(q['title'])}</span></div>
    <div class="badge-row" style="margin-bottom:0.8rem;">{badge(q["level"], "blue")}{badge(str(len(q["questions"])) + " questions", "cyan")}{badge("Instant feedback", "green")}</div>
    <h1>{esc(q['title'])}</h1>
    <p class="lead">{esc(q['short'])}</p>
    <div style="margin-top:1rem;"><a class="btn btn-secondary btn-sm" href="quizzes.html">← All quizzes</a></div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container quiz-page">
    <div data-quiz-page="{esc(q['slug'])}">
      {prompts}
      <div class="quiz-score">
        <div>Score: <strong data-score>0/{len(q["questions"])}</strong></div>
        <div class="quiz-actions">
          <button class="btn btn-primary btn-sm" type="button" data-quiz-save>Save result</button>
          <button class="btn btn-secondary btn-sm" type="button" data-quiz-reset>Reset quiz</button>
          <a class="btn btn-primary btn-sm" href="assessment-{q['slug']}.html">Formal assessment</a>
          <a class="btn btn-primary btn-sm" href="learn-{q.get('lesson', q['slug'])}.html">Related lesson</a>
        </div>
      </div>
    </div>
  </div>
</section>
""",
        active="quizzes",
        extra_head="<script>window.QUIZ_DATA = " + data + ";</script>",
        scripts='<script src="assets/tracker.js?v=20261218b" defer></script><script src="assets/quizzes.js?v=20261218b" defer></script>',
    )


def assessments_page() -> str:
    cards = ""
    for quiz in QUIZZES:
        cards += f"""
        <a class="quiz-card" href="assessment-{quiz['slug']}.html">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge(str(quiz["level"]), "blue")}{badge(str(len(quiz["questions"])) + " questions", "cyan")}</div>
          <h3>{esc(quiz["title"])} — Assessment</h3>
          <p>{esc(str(quiz["short"]))}</p>
          <div class="quiz-meta"><span>Single attempt</span><span>Pass mark: 70%</span></div>
        </a>
        """
    return layout(
        "Formal Assessments",
        "Self-assessment quizzes with submit, scoring, review, and a 70% pass mark.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Assessments</span></div>
    <span class="eyebrow">Self-assessment</span>
    <h1>Formal assessments</h1>
    <p class="lead">Answer every question, submit the assessment, then review each result. These are single-attempt self-checks with a 70% pass mark, not graded exams.</p>
    <div class="page-hero-meta">{badge(str(len(QUIZZES)) + " assessments", "green")}{badge("Single attempt", "amber")}{badge("70% pass mark", "blue")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="quiz-grid">{cards}</div>
    <div class="callout" style="margin-top:1.5rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
      <div><strong>How this works:</strong> the assessment locks after submission and shows every answer. Reset the attempt if you want a fresh self-check. Read the related lesson and revisit the simulation when needed.</div>
    </div>
  </div>
</section>
""",
        active="assessments",
    )


def assessment_page(q: dict) -> str:
    prompts = ""
    for i, item in enumerate(q["questions"]):
        options = ""
        for j, option in enumerate(item["options"]):
            options += f"""
            <label class="quiz-option">
              <input type="radio" name="q{i}" value="{j}">
              <span>{esc(option)}</span>
            </label>
            """
        prompts += f"""
        <div class="quiz-prompt">
          <h2>{i + 1}. {esc(item['prompt'])}</h2>
          <div class="quiz-options">{options}</div>
        </div>
        """
    data = json.dumps(QUIZZES, ensure_ascii=False)
    return layout(
        q["title"] + " — Assessment",
        q["short"] + " Formal self-assessment with submit, review, and a 70% pass mark.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><a href="assessments.html">Assessments</a><span>/</span><span>{esc(q['title'])}</span></div>
    <div class="badge-row" style="margin-bottom:0.8rem;">{badge(q["level"], "blue")}{badge("Formal assessment", "violet")}{badge("Single attempt", "amber")}{badge("Pass mark: 70%", "green")}</div>
    <h1>{esc(q['title'])} — Assessment</h1>
    <p class="lead">{esc(q['short'])} Answer every question, submit, then review the result and each explanation.</p>
    <div style="margin-top:1rem;"><a class="btn btn-secondary btn-sm" href="assessments.html">← All assessments</a></div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container quiz-page">
    <div data-assessment-page="{esc(q['slug'])}">
      {prompts}
      <div class="quiz-score">
        <div>Score: <strong data-assessment-score>Not submitted</strong></div>
        <div class="quiz-actions">
          <button class="btn btn-primary btn-sm" type="button" data-assessment-submit>Submit assessment</button>
          <button class="btn btn-secondary btn-sm" type="button" data-assessment-reset hidden>Reset attempt</button>
        </div>
      </div>
      <div class="assessment-result" data-assessment-result role="status" aria-live="polite"></div>
      <div class="assessment-review" data-assessment-review></div>
    </div>
  </div>
</section>
""",
        active="assessments",
        extra_head="<script>window.QUIZ_DATA = " + data + ";</script>",
        scripts='<script src="assets/tracker.js?v=20261218b" defer></script><script src="assets/assessments.js?v=20261218b" defer></script>',
    )


def paths_page() -> str:
    cards = ""
    for path in PATHS:
        path_slug = str(path["slug"])
        lesson_slugs = [str(slug) for slug in path["lessons"]]
        links = ""
        for slug in lesson_slugs:
            lesson = next((l for l in LESSONS if l["slug"] == slug), None)
            if lesson:
                links += f'<li><a href="learn-{slug}.html">{esc(lesson["title"])}</a> <span class="lesson-state" data-lesson-state="{esc(slug)}">Not completed</span></li>'
        cards += f"""
        <div class="card" data-path-block="{esc(path_slug)}" data-path-lessons="{esc(",".join(lesson_slugs))}">
          <div class="badge-row" style="margin-bottom:0.7rem;">{badge(path["title"].split()[0], "green")}</div>
          <h3>{esc(path["title"])}</h3>
          <p>{esc(path["subtitle"])}</p>
          <ul style="margin:0.8rem 0 0 1.1rem;color:var(--muted);font-size:0.92rem;">{links}</ul>
          <p class="text-small" style="margin-top:0.8rem;"><strong>Outcome:</strong> {esc(path["outcome"])}</p>
          <div class="path-progress">
            <div class="path-progress-head"><span>Path progress</span><strong data-path-progress-label="{esc(path_slug)}">0/{len(lesson_slugs)} completed</strong></div>
            <div class="path-progress-track"><div class="path-progress-fill" data-path-progress="{esc(path_slug)}"></div></div>
          </div>
        </div>
        """
    return layout(
        "Quantum Learning Paths",
        "Beginner, intermediate, and advanced learning paths through core quantum physics lessons.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Learning paths</span></div>
    <span class="eyebrow">Learning paths</span>
    <h1>Choose a route through quantum physics</h1>
    <p class="lead">Paths are suggested sequences, not gates. Use them to build a coherent progression or jump to the topic you need. Each path links to core lessons; quizzes and simulations support the same ideas.</p>
    <div class="page-hero-meta">{badge("3 paths", "green")}{badge("6 lessons", "blue")}{badge("Flexible order", "cyan")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="grid three">{cards}</div>
    <div class="callout" style="margin-top:1.5rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
      <div><strong>How to use these paths:</strong> start with the beginner path, then use the intermediate path for wave mechanics and tunneling, and the advanced path for measurement, decoherence, and qubits. You can move between paths as your interests change. Progress is saved in this browser.</div>
    </div>
  </div>
</section>
""",
        active="learn",
        scripts='<script src="assets/progress.js?v=20261218b" defer></script>',
    )


def applications_page() -> str:
    apps = [
        ("Quantum computing", "Early / experimental", "Qubits and algorithms are promising for specific problems; practical advantage depends on error correction, hardware, and workload.", "early"),
        ("Quantum communication", "Growing", "Quantum key distribution and entanglement-based protocols are being developed and deployed in some research/specialized settings; broad adoption remains limited.", "growing"),
        ("Quantum sensing & metrology", "Growing", "Quantum sensors and interferometers can improve sensitivity in measurement, with applications in navigation, imaging, and fundamental tests.", "growing"),
        ("Quantum chemistry & materials", "Early / experimental", "Quantum simulation may help model molecules and materials, but practical advantage for real-world chemistry is still an open question.", "early"),
    ]
    cards = ""
    for title, maturity, text, tone in apps:
        cards += f"""
        <div class="app-card">
          <div class="badge-row">{badge(title, "blue")}</div>
          <h3>{esc(title)}</h3>
          <p>{esc(text)}</p>
          <div class="maturity {tone}"><span class="dot"></span>Maturity: {esc(maturity)}</div>
        </div>
        """
    return layout(
        "Quantum Technology Applications",
        "An overview of quantum computing, communication, sensing, and chemistry/materials applications, with maturity labels.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Applications</span></div>
    <span class="eyebrow">Applications</span>
    <h1>Quantum technology applications</h1>
    <p class="lead">Quantum technologies are not one uniform story. Different platforms and applications have different maturity levels, constraints, and near-term opportunities. This overview separates promising directions from overhyped claims.</p>
    <div class="page-hero-meta">{badge("4 application areas", "blue")}{badge("Maturity labels", "cyan")}{badge("Educational overview", "green")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="app-grid">{cards}</div>
    <div class="callout" style="margin-top:1.5rem;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
      <div><strong>Caution:</strong> “quantum” is sometimes used as a marketing label. Look for specific claims about problem size, error rates, hardware, and evidence. This page is an educational overview, not an investment or procurement recommendation.</div>
    </div>
  </div>
</section>
""",
        active="applications",
    )


def search_page() -> str:
    return layout(
        "Search Enqodex Quantum",
        "Search lessons, encyclopedia terms, scientists, research papers, simulations, quizzes, and learning paths.",
        f"""
<section class="search-page">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Search</span></div>
    <span class="eyebrow">Universal search</span>
    <h1 style="font-size:clamp(2.2rem,4.6vw,3.8rem);margin:0.6rem 0 0.4rem;">Search the platform</h1>
    <p class="lead">Find a concept, person, paper, simulation, or quiz. This prototype searches a local index; a production site can use a dedicated search engine as the catalog grows.</p>
    <div class="search-box">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <label class="skip-link" for="search-input" style="position:static;">Search</label>
      <input id="search-input" type="search" placeholder="Try “superposition”, “Bohr”, “teleportation”, or “Bell”..." autocomplete="off">
    </div>
    <div class="search-count" id="search-count" aria-live="polite"></div>
    <div class="search-results" id="search-results"></div>
  </div>
</section>
""",
        active="search",
        scripts='<script src="search.js" defer></script>',
    )


def static_page(title: str, description: str, body: str, active: str = "") -> str:
    return layout(title, description, f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>{esc(title)}</span></div>
    <span class="eyebrow">About</span>
    <h1>{esc(title)}</h1>
    <div class="prose mt-3">{body}</div>
  </div>
</section>
""", active=active)


def about_page() -> str:
    return static_page(
        "About Enqodex Quantum",
        "About Enqodex Quantum: an interactive physics learning and research platform, its editorial approach, and its phased roadmap.",
        """
<p><strong>Enqodex Quantum</strong> is an interactive knowledge and research platform for quantum physics. The goal is to make the subject approachable without hiding the science: plain-language explanations, structured learning paths, interactive models, curated encyclopedia entries, scientist profiles, and clearly labeled research.</p>
<h2>Editorial approach</h2>
<ul>
  <li><strong>Accuracy first:</strong> explain the physics, include assumptions and model limits, and avoid pop-science claims that outrun the evidence.</li>
  <li><strong>Clear labels:</strong> distinguish peer-reviewed articles, preprints, reviews, news, and unverified claims. AI-generated summaries require editorial approval before publication.</li>
  <li><strong>Original prototype content:</strong> the educational text in this build is original; research entries are real, peer-reviewed papers with DOIs.</li>
  <li><strong>Accessibility:</strong> semantic HTML, keyboard access, focus states, reduced-motion support, and readable math descriptions where possible.</li>
</ul>
<h2>What is in this prototype</h2>
<ul>
  <li>Phase 1: learning hub, core lessons, encyclopedia, scientist profiles, research seed portal, search, applications, and static pages.</li>
  <li>Phase 2: interactive simulations, learning paths, quizzes, and an interactive knowledge-map preview.</li>
  <li>Phase 3: arXiv/OpenAlex pipeline, verification, deduplication, daily digest, editorial review queue, and approval-gated public research.</li>
  <li>Phase 4: retrieval tutor with cited excerpts, browser-local profile/dashboard, lesson progress and quiz/assessment history, bookmarks, backups, and automated research-to-lesson links.</li>
</ul>
<h2>Scope and limitations</h2>
<p>This is a static prototype. It is not a substitute for professional advice, experimental validation, or a complete textbook. Simulations are idealized models. Research seed entries are real papers; the pipeline is active but requires human approval before publication. The tutor is retrieval-only and does not use an LLM; local profiles are not authenticated accounts and do not sync between devices.</p>
<h2>Contact</h2>
<p>Email <a href="mailto:enqodex@gmail.com">enqodex@gmail.com</a> or visit the <a href="contact.html">contact</a> page.</p>
""",
    )


def contact_page() -> str:
    return static_page(
        "Contact Enqodex Quantum",
        "Contact Enqodex Quantum for questions, corrections, collaboration, or feedback.",
        """
<p>Use the details below for questions, corrections, collaboration, or feedback. For a correction to a scientific claim, include the page, the claim, and a reliable source if available.</p>
<div class="grid two" style="margin-top:1.5rem;">
  <div class="card">
    <div class="badge-row">{badge("Email", "cyan")}</div>
    <h3 class="mt-2">Email</h3>
    <p><a href="mailto:enqodex@gmail.com" style="color:#a9c7ff;">enqodex@gmail.com</a></p>
  </div>
  <div class="card">
    <div class="badge-row">{badge("Phone", "blue")}</div>
    <h3 class="mt-2">Phone</h3>
    <p>+91 98993 64743</p>
  </div>
  <div class="card">
    <div class="badge-row">{badge("Address", "violet")}</div>
    <h3 class="mt-2">Address</h3>
    <p>AF OF 167 Gaur World Smart Street<br>Greater Noida West</p>
  </div>
  <div class="card">
    <div class="badge-row">{badge("Prototype", "amber")}</div>
    <h3 class="mt-2">Response expectation</h3>
    <p class="text-small">This is a prototype; response times are not guaranteed. For urgent corrections, email with “Correction” in the subject line.</p>
  </div>
</div>
<div class="callout" style="margin-top:1.5rem;">
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
  <div><strong>No backend form in this prototype:</strong> use the email link for direct communication. A production contact form would need spam protection, privacy review, and a delivery/retention policy.</div>
</div>
""",
    )


def privacy_page() -> str:
    return static_page(
        "Privacy",
        "Privacy information for the Enqodex Quantum prototype.",
        """
<p>This is a static prototype. It does not include server-side analytics, advertising, or account accounts.</p>
<h2>Local storage</h2>
<p>Bookmark buttons, the optional local dashboard profile, lesson completion, quiz/assessment attempts, and the dashboard's backup data use your browser's <code>localStorage</code> so they stay on your own device. The data is not sent to a server in this prototype. You can clear it through your browser settings or the dashboard's reset controls.</p>
<h2>AI tutor and queries</h2>
<p>The tutor runs in your browser and searches content already included in the page. Questions are not sent to a server or language model. The site loads optional fonts from Google Fonts; that service may process request metadata according to its own privacy policy.</p>
<h2>No cookies or tracking</h2>
<p>The prototype does not set cookies or use third-party tracking scripts. It does use Google Fonts for typography; see the AI tutor section for that request.</p>
<h2>Your information</h2>
<p>Do not submit sensitive personal information through a prototype contact email unless you intend to share it. A production site would need a privacy notice, data-retention policy, and a lawful basis for any data collection.</p>
<h2>Contact</h2>
<p>Questions: <a href="mailto:enqodex@gmail.com">enqodex@gmail.com</a>.</p>
""",
    )


def terms_page() -> str:
    return static_page(
        "Terms of Use",
        "Terms for using the Enqodex Quantum prototype.",
        """
<p><strong>Educational use.</strong> The content on this site is provided for educational and informational purposes. It is not a substitute for professional advice, experimental validation, or a complete textbook.</p>
<h2>Accuracy and updates</h2>
<p>The prototype is a work in progress. Scientific explanations and simulations are simplified models. Research seed entries are real, peer-reviewed papers; the Phase 3 pipeline is active but requires human approval before publication. The Phase 4 tutor is retrieval-only and does not use an LLM. Local dashboard profiles are browser-local preferences, not authenticated accounts. Errors may exist; report corrections through the contact page.</p>
<h2>Intellectual property</h2>
<p>Original educational text and site code in this prototype are provided for demonstration and learning. Research citations remain the property of their respective authors and publishers. Do not treat third-party material as license-free without checking its terms.</p>
<h2>Limitations</h2>
<p>The site is provided “as is” without warranties of any kind. Use simulations and content at your own risk. The site is not liable for decisions made based on its content.</p>
<h2>Changes</h2>
<p>These terms may be updated as the prototype evolves. Continued use after changes indicates acceptance of the current terms.</p>
""",
    )


def not_found_page() -> str:
    return layout(
        "Page not found",
        "The page you requested could not be found.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>404</span></div>
    <span class="eyebrow">404</span>
    <h1>Page not found</h1>
    <p class="lead">The page you requested is not in this prototype. Try the search or return to the home page.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="index.html">Go home</a>
      <a class="btn btn-secondary" href="search.html">Search</a>
    </div>
  </div>
</section>
""",
    )


def encyclopedia_page() -> str:
    ordered_terms = sorted(TERMS, key=lambda t: t["term"].lower())
    letters = []
    for t in ordered_terms:
        initial = t["term"][0].upper()
        if initial not in letters:
            letters.append(initial)

    def term_card(t: dict) -> str:
        initial = t["term"][0].upper()
        return f"""
        <a class="term-card" href="term-{t['slug']}.html">
          <span class="letter">{initial}</span>
          <h3>{esc(t['term'])}</h3>
          <p>{esc(t['definition'])}</p>
        </a>
        """

    groups = ""
    for initial in letters:
        group_terms = [t for t in ordered_terms if t["term"][0].upper() == initial]
        cards = "\n".join(term_card(t).strip() for t in group_terms)
        groups += f'<div class="letter-group" id="letter-{initial}"><h2 class="letter-heading">{initial}</h2><div class="term-grid">{cards}</div></div>'

    alphabet = "".join(f'<a href="#letter-{ch}">{ch}</a>' for ch in letters)
    return layout(
        "Quantum Physics Encyclopedia",
        "A searchable A–Z encyclopedia of quantum physics terms with definitions, equations, visuals, examples, and applications.",
        f"""
<section class="page-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>Encyclopedia</span></div>
    <span class="eyebrow">Encyclopedia</span>
    <h1>Quantum physics encyclopedia</h1>
    <p class="lead">A curated A–Z collection of terms. Each entry includes a simple definition, a detailed explanation, equations, a visual explanation, examples, applications, related concepts, and references.</p>
    <div class="page-hero-meta">{badge("10 terms", "green")}{badge("A–Z", "blue")}{badge("Educational prototype", "amber")}</div>
  </div>
</section>

<section class="section" style="padding-top:1rem;">
  <div class="container">
    <div class="encyclopedia-top">
      <div class="alphabet" aria-label="Alphabetical index">{alphabet}</div>
      <a class="btn btn-secondary btn-sm" href="search.html">Search all pages</a>
    </div>
    <div class="term-groups">{groups}</div>
  </div>
</section>
""",
        active="encyclopedia",
    )


def quizzes_hub_page() -> str:
    return quizzes_page()


def build_search_index() -> None:
    items = [
        ("Home", "index.html", "Home", "Quantum learning, simulations, research, and the knowledge map.", "quantum, learning, home"),
        ("Learning hub", "learn.html", "Learning", "Core lessons, paths, quizzes, and simulations.", "learn, lessons, hub"),
        ("Learning paths", "paths.html", "Learning", "Beginner, intermediate, and advanced paths.", "paths, beginner, intermediate, advanced"),
        ("Encyclopedia", "encyclopedia.html", "Encyclopedia", "A–Z quantum terms.", "encyclopedia, terms, A-Z"),
        ("Scientists", "scientists.html", "Scientists", "Profiles of influential physicists.", "scientists, physicists, history"),
        ("Research", "research.html", "Research", "Curated peer-reviewed seed papers, approved pipeline items, and the Phase 3 editorial gate.", "research, papers, peer-reviewed, pipeline"),
        ("Daily digest", "research-digest.html", "Digest", "Latest pipeline items with approval status; approved items are public.", "research, digest, pipeline, approval"),
        ("AI tutor", "tutor.html", "Assistant", "Retrieval tutor with cited excerpts from lessons, terms, scientists, simulations, quizzes, and approved research.", "tutor, ai, ask, question, retrieval"),
        ("My dashboard", "dashboard.html", "Personal", "Browser-local profile, lesson progress, quiz/assessment history, bookmarks, recommendations, and backups.", "dashboard, profile, progress, bookmarks, local"),
        ("Simulations", "simulations.html", "Simulations", "Interactive quantum simulations.", "simulations, interactive, models"),
        ("Quizzes", "quizzes.html", "Quizzes", "Self-check quizzes.", "quizzes, quiz, self-check"),
        ("Assessments", "assessments.html", "Assessments", "Formal self-assessments with review and a 70% pass mark.", "assessments, assessment, self-assessment, pass mark"),
        ("Knowledge map", "knowledge-map.html", "Knowledge map", "Curated network of concepts, experiments, and applications.", "knowledge map, graph, network"),
        ("Applications", "applications.html", "Applications", "Quantum technology applications and maturity.", "applications, quantum computing, sensing"),
        ("Search", "search.html", "Search", "Search the prototype.", "search"),
    ]
    for lesson in LESSONS:
        items.append((
            lesson["title"], f"learn-{lesson['slug']}.html", "Lesson", lesson["short"],
            " ".join(lesson["topics"]) + " " + lesson["title"]
        ))
    for t in TERMS:
        items.append((t["term"], f"term-{t['slug']}.html", "Term", t["definition"], t["term"]))
    for s in SCIENTISTS:
        items.append((s["name"], f"scientist-{s['slug']}.html", "Scientist", s["lead"], s["name"] + " " + s["field"]))
    for r in RESEARCH:
        items.append((r["title"], f"research-{r['slug']}.html", "Research", r["short"], r["title"] + " " + r["authors"]))
    for item in APPROVED_ITEMS:
        items.append((
            item.get("title", "Pipeline item"),
            f"research-{item.get('slug', 'item')}.html",
            "Pipeline item",
            item.get("beginner_summary", "")[:220],
            (item.get("title", "") + " " + item.get("topics", [""])[0] + " " + item.get("source", "")).strip(),
        ))
    for sim in SIMULATIONS:
        items.append((sim["title"], f"sim-{sim['slug']}.html", "Simulation", sim["short"], sim["title"] + " " + sim["formula"]))
    for q in QUIZZES:
        items.append((q["title"], f"quiz-{q['slug']}.html", "Quiz", q["short"], q["title"] + " " + q["short"]))
    for q in QUIZZES:
        items.append((str(q["title"]) + " — Assessment", f"assessment-{q['slug']}.html", "Assessment", str(q["short"]) + " Formal assessment with review and a 70% pass mark.", str(q["title"]) + " assessment"))
    payload = json.dumps([
        {"title": t, "url": u, "category": c, "description": d, "keywords": [x.strip() for x in k.split(",")]}
        for t, u, c, d, k in items
    ], ensure_ascii=False)
    (DIST / "search.js").write_text("window.__SEARCH__ = " + payload + ";\n", encoding="utf-8")


def build() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    shutil.copytree(ROOT / "assets", DIST / "assets")
    shutil.copyfile(ROOT / "favicon.svg", DIST / "favicon.svg")

    write_page("index.html", layout(
        "Quantum Physics Learning & Research",
        "Learn, visualize, and discover quantum physics with interactive lessons, simulations, encyclopedia entries, scientist profiles, and curated research.",
        home_page(),
        active="",
    ))
    write_page("learn.html", layout(
        "Learn Quantum Physics",
        "Core quantum physics lessons, learning paths, quizzes, and simulations for beginners through advanced learners.",
        learn_page(),
        active="learn",
    ))
    for lesson in LESSONS:
        write_page(f"learn-{lesson['slug']}.html", lesson_page(lesson))
    write_page("encyclopedia.html", encyclopedia_page())
    for term in TERMS:
        write_page(f"term-{term['slug']}.html", term_page(term))
    write_page("scientists.html", scientists_page())
    for s in SCIENTISTS:
        write_page(f"scientist-{s['slug']}.html", scientist_page(s))
    write_page("research.html", research_page())
    for r in RESEARCH:
        write_page(f"research-{r['slug']}.html", research_page_article(r))
    for item in APPROVED_ITEMS:
        write_page(f"research-{item['slug']}.html", research_pipeline_page(item))
    write_page("research-digest.html", research_digest_page())
    write_page("research-review.html", research_review_page())
    write_page("tutor.html", tutor_page())
    write_page("dashboard.html", dashboard_page())
    write_page("knowledge-map.html", knowledge_map_page())
    write_page("simulations.html", simulations_page())
    for sim in SIMULATIONS:
        write_page(f"sim-{sim['slug']}.html", simulation_page(sim))
    write_page("paths.html", paths_page())
    write_page("quizzes.html", quizzes_page())
    for q in QUIZZES:
        write_page(f"quiz-{q['slug']}.html", quiz_page(q))
    write_page("assessments.html", assessments_page())
    for q in QUIZZES:
        write_page(f"assessment-{q['slug']}.html", assessment_page(q))
    write_page("applications.html", applications_page())
    write_page("search.html", search_page())
    write_page("about.html", about_page())
    write_page("contact.html", contact_page())
    write_page("privacy.html", privacy_page())
    write_page("terms.html", terms_page())
    write_page("404.html", not_found_page())

    build_search_index()

    urls = ["index.html", "learn.html", "encyclopedia.html", "scientists.html", "research.html",
            "research-digest.html", "tutor.html", "dashboard.html",
            "simulations.html", "quizzes.html", "assessments.html", "knowledge-map.html", "paths.html", "applications.html",
            "search.html", "about.html", "contact.html", "privacy.html", "terms.html"]
    for lesson in LESSONS:
        urls.append(f"learn-{lesson['slug']}.html")
    for term in TERMS:
        urls.append(f"term-{term['slug']}.html")
    for s in SCIENTISTS:
        urls.append(f"scientist-{s['slug']}.html")
    for r in RESEARCH:
        urls.append(f"research-{r['slug']}.html")
    for item in APPROVED_ITEMS:
        urls.append(f"research-{item.get('slug', 'item')}.html")
    for sim in SIMULATIONS:
        urls.append(f"sim-{sim['slug']}.html")
    for q in QUIZZES:
        urls.append(f"quiz-{q['slug']}.html")
    for q in QUIZZES:
        urls.append(f"assessment-{q['slug']}.html")
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        sitemap += f"  <url><loc>{SITE_URL}/{u}</loc></url>\n"
    sitemap += "</urlset>\n"
    (DIST / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (DIST / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /research-review.html\nSitemap: " + SITE_URL + "/sitemap.xml\n",
        encoding="utf-8",
    )

    print(f"Built {len(list(DIST.glob('*.html')))} HTML pages into {DIST}")
    print(f"Lessons: {len(LESSONS)}; terms: {len(TERMS)}; scientists: {len(SCIENTISTS)}; research: {len(RESEARCH)}")
    print(f"Simulations: {len(SIMULATIONS)}; quizzes: {len(QUIZZES)}; paths: {len(PATHS)}")


if __name__ == "__main__":
    build()