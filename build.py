#!/usr/bin/env python3
"""Render the index and the RSS feed from one list of entries.

Both outputs come from `ENTRIES`, so a new piece is added in one place and the
page and the feed cannot drift apart.

    python3 build.py
"""

from __future__ import annotations

import html
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = "https://evoclock.github.io/fieldnotes/"

# The familiar RSS mark: a dot with two arcs radiating from it.
RSS_ICON = (
    '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" '
    'fill="currentColor"><circle cx="6.18" cy="17.82" r="2.18"/>'
    '<path d="M4 4.44v2.83c7.03 0 12.73 5.7 12.73 12.73h2.83C19.56 11.1 12.9 4.44 4 4.44z"/>'
    '<path d="M4 10.1v2.83c3.9 0 7.07 3.17 7.07 7.07h2.83C13.9 14.2 9.8 10.1 4 10.1z"/>'
    '</svg>')
TITLE = "fieldnotes"
TAGLINE = ("Writing and evidence: agent systems, models, evaluation and "
           "computational biology.")

# theme keys, ISO date, meta line, title, blurb, path, thumbnail, alt text.
# An entry may carry several themes; it then appears under each of them.
ENTRIES = [
 (["models", "comp-bio"], "2026-12-02", "On the bitter lesson, scaling, and data quality in biology · 2 December 2026",
  "The right data beats more data (duh!)",
  "A short fieldnotes piece on why adding more data and more FLOPs is the wrong reflex for biology, and why the quality of the data matters more than the quantity.",
  "articles/the-right-data-beats-more-data.html", "articles/source_assets/extra-big-ass-taco.jpg",
  "Tom Cruise in Minority Report: Would you like to try our Extra Big-Ass Taco... now with more molecules?"),
 (["comp-bio", "evaluation"], "2026-10-23", "Circadian ChIP-seq · 23 October 2026",
  "60% of the time, it works every time",
  "Is published research data ready to train models? I revisit four circadian ChIP-seq studies and what their raw data can support under consistent reanalysis.",
  "articles/60-percent-of-the-time-it-works-every-time.html", "articles/source_assets/anchorman.jpg",
  "Anchorman meme: 60% of the time, it works every time"),
 (["models", "evaluation"], "2026-10-09", "GLM-5.3-Flash serving · 9 October 2026",
  "Is fast decoding the be all and end all?",
  "Four serving recipes for GLM-5.3-Flash on two DGX Sparks. The recipe that answers fastest is not the one that generates fastest, and none of the four escapes the constraints that matter for real agent work.",
  "articles/is-fast-decoding-the-be-all-and-end-all.html", "articles/source_assets/slow-is-smooth-jim-carrey.jpeg",
  "Jim Carrey meme: slow is smooth and smooth is fast is just something slow people say"),
 (["agent-systems"], "2026-09-05", "Agent automation · 5 September 2026",
  "Dispatching a Multi-Model Workforce from Anywhere",
  "How the Agentic Driver extension set uses Herdr and Pi to route tasks by role, model and machine—and keep persistent sessions within reach from a laptop, phone or remote terminal.",
  "articles/herdr-natural-language-agent-automation.html", "articles/source_assets/herdr-right-pane.png",
  "Pi spawning a named reviewer in a right-hand Herdr pane"),
 (["models", "agent-systems"], "2026-08-26", "Qwen serving · 26 August 2026",
  "Wrangling Qwen's Long Thinking Runs",
  "How I manage Qwen's tendency to go off on a long reasoning run, why completion limits are not enough, and where quantisation creates a second serving problem.",
  "articles/wrangling-qwens-long-thinking-runs.html", "articles/source_assets/qwen-model-landscape.png",
  "Open-weight and proprietary models in the Artificial Analysis model landscape"),
 (["agent-systems"], "2026-08-21", "Standards and prior art · 21 August 2026",
  "And the Simpsons Already Did It",
  "Why AI infrastructure keeps rediscovering established primitives, and how to distinguish useful standardisation from inflated novelty claims.",
  "articles/primitives-were-already-there.html", "articles/source_assets/simpsons-already-did-it.png",
  "South Park meme about familiar ideas returning under new names"),
 (["agent-systems"], "2026-07-30", "Multi-model systems · 30 July 2026",
  "Why I started building a local model workforce",
  "From finishing my PhD to keeping knowledge, model choice and authority in my own systems.",
  "articles/local-multi-model-workforce.html", "assets/thumbnails/local-multi-model-workforce.svg",
  "Why I started building a local model workforce"),
 (["models"], "2026-07-29", "LLM fine-tuning · 29 July 2026",
  "Teaching a 4B model how I work",
  "The project brief: a task-bound Implementer, what it learned, and what the coding tests showed.",
  "publications/project-brief.html", "assets/thumbnails/project-brief.svg",
  "Teaching a 4B model how I work"),
 (["models", "evaluation"], "2026-07-27", "Technical report · 27 July 2026",
  "Teaching a 4B model how I work: the technical report",
  "Two starting checkpoints, executable training evidence, and fifteen paired coding-retention runs.",
  "publications/technical-report.html", "assets/thumbnails/technical-report.svg",
  "Teaching a 4B model how I work: the technical report"),

 (["comp-bio", "evaluation"], "2026-08-09", "Reproducibility audit · 9 August 2026",
  "Circadian ChIP-seq reproducibility audit",
  "A method reconstruction, sensitivity analysis and local ENCODE-equivalent comparison for public mouse liver circadian factor ChIP-seq. No tested condition reproduced both the deposited peak counts and the peak sets.",
  "compbio/circadian-chipseq-audit.html", "compbio/figures/peak_comparison.png",
  "Peak counts and overlap across eleven analysis conditions"),
 (["evaluation"], "2026-08-09", "Note · evaluation methodology · 9 August 2026",
  "Which local model is right for the job?",
  "Choosing a model for a specific job, and deciding what to change when it fails.",
  "notes/seat-benchmarking.html", "assets/thumbnails/seat-benchmarking.svg",
  "Which local model is right for the job?"),
 (["agent-systems"], "2026-08-09", "Note · agent systems · 9 August 2026",
  "Where should an agent keep its memory?",
  "Model state, session history and external retrieval belong to different parts of the agent system.",
  "notes/memory-management.html", "assets/thumbnails/memory-management.svg",
  "Where should an agent keep its memory?"),
 (["evaluation"], "2026-08-09", "Note · running the hardware · 9 August 2026",
  "Is cooling part of the inference budget?",
  "A 6.6 W fan, a 35 W desk fan, and the cost of keeping a model running.",
  "notes/watts-per-token.html", "assets/thumbnails/watts-per-token.svg",
  "Fan ratings: desk fan 35 W, NF-A14 industrialPPC 6.6 W"),

 (["evaluation"], "2026-07-10", "Operating manual · run 5 · 10 July 2026",
  "Can a reasoning manual give your small models a capability uplift?",
  "Run 5: a small-model signal on a storage-budget trap, with a same-length sham control.",
  "evals/fable-run5-granite.html", "assets/thumbnails/fable-run5-granite.svg",
  "Control 8 of 24, sham 7 of 24, manual 16 of 24"),
 (["evaluation", "models"], "2026-07-10", "CRUXEval-O · A/B · 10 July 2026",
  "A better prompt is not a better model",
  "Seven local models, 184 output-prediction problems, and a prompt change that helped some and hurt others.",
  "evals/cruxeval-o-ab-184.html", "assets/thumbnails/cruxeval-o-ab-184.svg",
  "A better prompt is not a better model"),
 (["evaluation"], "2026-07-08", "Capability screen · run 4 · 8 July 2026",
  "Does the reasoning manual help Qwen catch mistakes?",
  "Run 4: Qwen created a little headroom during calibration, but all three arms passed the follow-up test.",
  "evals/screen_eval_run4.html", "assets/thumbnails/screen_eval_run4.svg",
  "Does the reasoning manual help Qwen catch mistakes?"),
 (["evaluation", "models"], "2026-07-08", "CRUXEval-O · reviewer seat · 8 July 2026",
  "Can local models work out what Python code returns?",
  "Seven models over 100 CRUXEval-O problems, with prompt, parser and infrastructure failures kept visible.",
  "evals/cruxeval-o-results.html", "assets/thumbnails/cruxeval-o-results.svg",
  "Can local models work out what Python code returns?"),
 (["evaluation"], "2026-07-07", "Capability screen · run 3 · 7 July 2026",
  "Does a reasoning manual improve how Anthropic's Sonnet tackles error detection?",
  "Sonnet 5, three prompt conditions, three difficulty levels and 27 responses: testing error detection separately from presentation.",
  "evals/screen_eval.html", "assets/thumbnails/screen_eval.svg", "Does a reasoning manual improve how Anthropic's Sonnet tackles error detection?"),
 (["evaluation"], "2026-07-07", "Trap battery · A/B · 7 July 2026",
  "The reasoning manual changed the explanation, not the outcome",
  "Run 2: holding the model constant separated presentation changes from trap detection.",
  "evals/trap_eval.html", "assets/thumbnails/trap_eval.svg", "The reasoning manual changed the explanation, not the outcome"),
]

THEMES = [
 ("agent-systems", "Agent systems",
  "Harnesses, gates, sandboxes, orchestration, and the products built on them."),
 ("models", "Models", "Adapting models to a job, and serving them on hardware I own."),
 ("evaluation", "Evaluation",
  "Designing a study, running it, and reporting what it did and did not show."),
 ("comp-bio", "Computational biology",
  "Circadian genomics, phenome classification, and disease modelling."),
]


def card(entry) -> str:
    _, date, meta, title, blurb, href, thumb, alt = entry
    return f"""<article class="card" data-date="{date}">
  <a class="art" href="{href}"><img src="{thumb}" alt="{html.escape(alt)}" loading="lazy"></a>
  <div class="card-body">
    <p class="meta">{meta}</p>
    <h2><a href="{href}">{html.escape(title)}</a></h2>
    <p>{html.escape(blurb)}</p>
    <p><a class="read" href="{href}">Read this piece &rarr;</a></p>
  </div>
</article>"""


def rfc822(iso: str) -> str:
    return datetime.strptime(iso, "%Y-%m-%d").replace(
        tzinfo=timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")


def build_feed() -> str:
    items = []
    for e in sorted(ENTRIES, key=lambda x: x[1], reverse=True):
        themes, date, _, title, blurb, href, _, _ = e
        url = SITE + href
        cats = "".join(f"\n      <category>{t}</category>" for t in themes)
        items.append(f"""    <item>
      <title>{html.escape(title)}</title>
      <link>{url}</link>
      <guid isPermaLink="true">{url}</guid>
      <pubDate>{rfc822(date)}</pubDate>
      <description>{html.escape(blurb)}</description>{cats}
    </item>""")
    newest = max(e[1] for e in ENTRIES)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/xsl" href="feed.xsl"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{TITLE}</title>
    <link>{SITE}</link>
    <description>{TAGLINE}</description>
    <language>en-GB</language>
    <lastBuildDate>{rfc822(newest)}</lastBuildDate>
    <atom:link href="{SITE}feed.xml" rel="self" type="application/rss+xml"/>
{chr(10).join(items)}
  </channel>
</rss>
"""


def build_index(style: str) -> str:
    sections = []
    for key, name, blurb in THEMES:
        items = sorted([e for e in ENTRIES if key in e[0]], key=lambda x: x[1], reverse=True)
        if not items:
            sections.append(f"""<details class="theme">
  <summary>{name}<span class="count">nothing published yet</span>
    <span class="blurb">{blurb}</span>
  </summary>
  <div class="grid"><p class="empty">Write-ups for this theme are in progress.</p></div>
</details>""")
            continue
        n = len(items)
        sections.append(f"""<details class="theme">
  <summary>{name}<span class="count">{n} {'piece' if n == 1 else 'pieces'}</span>
    <span class="blurb">{blurb}</span>
  </summary>
  <div class="grid">
{chr(10).join(card(e) for e in items)}
  </div>
</details>""")

    latest = "\n".join(card(e) for e in sorted(ENTRIES, key=lambda x: x[1], reverse=True))

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{TAGLINE}">
<title>{TITLE} | Writing and evidence</title>
<link rel="alternate" type="application/rss+xml" title="{TITLE}" href="feed.xml">
{style}
</head>
<body>
<main>
  <header>
    <div class="brand">
      <img src="assets/logo.png" alt="Origami hummingbird in sentoku" width="92" height="92">
      <div>
        <p class="eyebrow">Agent systems &middot; models &middot; evaluation</p>
        <h1>{TITLE}</h1>
      </div>
    </div>
    <p class="intro">{TAGLINE}</p>
  </header>

  <div class="toolbar">
    <span>View</span>
    <button type="button" id="view-theme" aria-pressed="true">By theme</button>
    <button type="button" id="view-date" aria-pressed="false">Latest first</button>
    <a class="subscribe" href="subscribe.html" title="Subscribe with a feed reader">
      {RSS_ICON}<span>Subscribe</span></a>
  </div>

{chr(10).join(sections)}

  <section class="grid" id="latest" aria-label="All pieces, most recent first">
{latest}
  </section>

  <footer>
    <p>Built and maintained by
    <a href="https://github.com/evoclock">Julen Gamboa</a>.
    Source is in the <a href="https://github.com/evoclock/fieldnotes">public
    repository</a>. New pieces appear in the
    <a href="subscribe.html">RSS feed</a>.</p>
  </footer>
</main>
<script>
(function () {{
  var byTheme = document.getElementById("view-theme");
  var byDate = document.getElementById("view-date");
  function show(dateFirst) {{
    document.body.classList.toggle("by-date", dateFirst);
    byTheme.setAttribute("aria-pressed", String(!dateFirst));
    byDate.setAttribute("aria-pressed", String(dateFirst));
    try {{ localStorage.setItem("fn-view", dateFirst ? "date" : "theme"); }} catch (e) {{}}
  }}
  byTheme.addEventListener("click", function () {{ show(false); }});
  byDate.addEventListener("click", function () {{ show(true); }});
  try {{ if (localStorage.getItem("fn-view") === "date") show(true); }} catch (e) {{}}
}})();
</script>
</body>
</html>
"""


def main() -> None:
    style = re.search(r"<style>.*?</style>", (HERE / "index.html").read_text(), re.S).group(0)
    (HERE / "index.html").write_text(build_index(style), encoding="utf-8")
    (HERE / "feed.xml").write_text(build_feed(), encoding="utf-8")
    print(f"  index.html  {len(ENTRIES)} entries")
    print(f"  feed.xml    {len(ENTRIES)} items")


if __name__ == "__main__":
    main()
