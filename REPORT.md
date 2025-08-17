### One-Page Report ###

## Title: SaaSquatch Priority Scoring & Credit Guard ##

# Problem #
Lead gen fails where it matters most: deciding who to contact first and which leads deserve enrichment spend. Without prioritization, teams burn credits and time on low-fit targets.

# Approach #
I implemented an explainable scoring service and a minimal UI to rank leads by revenue/size/industry/geography/activity/email quality/website health. The UI displays score, tier (High/Med/Low), and “why,” then lets users export a scored CSV and set a Credit Guard threshold to enrich only high-value rows.

# Tech & Design Choices#

- FastAPI (Python) for a tiny, fast /score endpoint.

- Rules in YAML for quick tuning by ops without code changes.

- Streamlit UI for upload → rank → filter → export in minutes.

- Validation & dedup to improve data quality before enrichment.

- Explainability (“why” string) so SDRs trust the ranking.

# Data & Models #
No heavy ML in v1 (time-boxed); transparent heuristics outperform fragile models under 5 hours. The rules mirror common B2B heuristics (ICP industry, 10–250 employees, $1M+ revenue, recent public activity, non-role email, live site). A follow-up could train a logistic model using reply/meeting labels to refine weights.

# Impact #

- Faster time-to-meeting by focusing the top 10–20%.

- Lower CAC via reduced wasted credits (“enrich above X score only”).

- Clear, minimal UX that snaps into today’s SaaSquatch flow.

# Next Steps #

- Add email verification and domain risk signals;

- Warm-up presets per Caprae ICP;

- “Compose outreach” button for High-tier using your AI messaging tooling.