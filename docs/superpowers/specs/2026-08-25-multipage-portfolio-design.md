# Multi-page portfolio with data-lifecycle journey spine

**Date:** 2026-08-25
**Repo:** felixxvo7.github.io (GitHub Pages, served from repo root)
**Status:** design approved, content interview pending

## Goal

Split the single-page portfolio into a hub plus one page per role, and add a brief
visual narrative showing progression across the data lifecycle over time
(Preprocess → Database → CRM → Data Science → BI).

The site targets Business Data Analyst, Business Insight Analyst, and AI Product
roles. Design language (dark forest/gold/beige, Fraunces + Instrument Sans +
JetBrains Mono) is fixed and must not change — this is a structural and content
change only.

## File layout

```
index.html                   hub page
styles.css                   all tokens + shared components, single source
og.png                       existing share card, unchanged
sanofi/index.html            → /sanofi/
viethope/index.html          → /viethope/
amazing-people/index.html    → /amazing-people/
research/index.html          → /research/
```

Folder-per-role gives clean URLs on GitHub Pages with no configuration.
CSS is extracted from the current inline `<style>` block into `styles.css` so the
design has one source of truth across five pages.

No build step, no JS templating. Nav and footer markup is duplicated across the
five pages (~30 lines each). Accepted tradeoff: any page can be edited directly
with no tooling.

## Home page (hub)

Sections in order:

1. **Hero** — unchanged from current implementation (status, h1, lede, seeking
   line, CTAs, particle canvas).
2. **Journey spine** — new. One compact horizontal band, deliberately brief.
   Lifecycle stages plotted along a time axis, each node labelled with the stage
   and the work that earned it. Nodes link to the owning role page.
3. **Role cards** — replaces the current timeline. Four cards: role, org, dates,
   one-line summary, lifecycle stages covered, link arrow.
4. **Stack** — unchanged.
5. **Credentials** — unchanged.
6. **Contact footer** — unchanged.

Per-role bullets and metric detail move OFF the home page onto the role pages.

### Journey spine content

Every role must appear at least once so the spine tells the whole story rather
than two-thirds of it. Each node links to its primary role; secondary roles are
named in the node's supporting text.

| Stage | Anchored by | Primary link | Also |
|---|---|---|---|
| Preprocess | Dedupe and standardisation; PHAC data prep | /viethope/ | research |
| Database | Azure SQL + ETL; SAP pipelines | /viethope/ | sanofi |
| CRM | 20+ sources → 5,000+ records, one truth | /viethope/ | — |
| Data Science | Forecasting; GATv2+GRU; RAG and multi-agent | /sanofi/ | research, amazing-people |
| BI | Power BI consolidation; Looker dashboards | /sanofi/ | viethope |

Stage-to-role anchoring is provisional and will be finalised from interview
answers. If the interviews show a role genuinely owns a stage more strongly than
the current primary, the link moves.

## Role pages

Identical structure across all four:

1. Masthead — role, org, location, dates, back-to-home link
2. Case study — written from interview answers. Sections: context, the problem,
   what I did, how, outcome.
3. Metrics table — reuses the existing `.dt` pattern from the earlier work
4. Lifecycle strip — which stages this role covered, visually consistent with the
   home spine
5. Prev/next role navigation
6. Shared footer

Each page gets its own `<title>`, meta description, and canonical URL. All four
share `og.png` until per-role cards are worth making.

## Content sourcing

Pages are written from a structured interview — roughly 5–6 questions per role,
asked one role at a time. No facts are invented. Nothing about a role ships until
its interview is complete.

Interview covers, per role: the before-state, who felt the pain, what was actually
built, key technical decisions and why, who consumed the output, what decision it
changed, and what the candidate would do differently.

Confidentiality: Sanofi and VietHope work may be commercially sensitive. Interview
answers will be reviewed for anything that should not be public before publishing.

## Carried-forward requirements

These were fixed in earlier work and must hold on every new page:

- Mobile navigation visible below 720px (never `display: none`)
- Anchor targets clear the fixed navbar (`scroll-margin-top`)
- Skip link, `:focus-visible` rings, `aria-label` on nav, `aria-hidden` on
  decorative canvas, `<main>` landmark
- Content readable if JavaScript never runs — reveal animations gated behind
  `html.js`
- Hero canvas pauses via IntersectionObserver when scrolled offscreen
- No horizontal overflow from 360px to 1440px
- Tap targets ≥ 44px

## Out of scope

- Repo/project links (user deferred: "hold on links")
- Resume PDF (LinkedIn is the CTA)
- Any change to colours, fonts, or the existing visual language
- Per-role OG images
- A build step or static site generator

## Open questions

None blocking. Stage-to-role anchoring in the journey spine is provisional
pending interview answers.
