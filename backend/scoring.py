import re, yaml, math, pathlib

RULES = yaml.safe_load(pathlib.Path("rules.yaml").read_text())

def w(value, weight): return (value or 0) * weight

def score_row(ld: dict):
    score, why = 0, []

    # Industry fit
    if ld.get("industry") in RULES["industry_icp"]:
        score += RULES["weights"]["industry_fit"]; why.append("Industry fit")

    # Size bands
    emp = ld.get("employees") or 0
    for band in RULES["size_bands"]:
        if band["min"] <= emp <= band["max"]:
            score += band["weight"]; why.append(band["label"]); break

    # Revenue
    rev = ld.get("revenue_est") or 0
    if rev >= RULES["rev_min"]: score += RULES["weights"]["rev_min"]; why.append("Revenue OK")

    # Geography
    if ld.get("state") in RULES["geo_focus_states"]:
        score += RULES["weights"]["geo_focus"]; why.append("Geo focus")

    # Activity freshness
    days = ld.get("linkedin_last_post_days")
    if days is not None and days <= RULES["activity_days_max"]:
        score += RULES["weights"]["recent_activity"]; why.append("Recent activity")

    # Email quality
    email = (ld.get("email") or "").lower()
    if email and not re.match(r"^(info|sales|support)@", email):
        score += RULES["weights"]["named_email"]; why.append("Named email")

    # Site alive
    if ld.get("website_alive"): score += RULES["weights"]["site_alive"]; why.append("Website alive")

    # Clamp, tier
    score = max(0, min(100, score))
    tier = "High" if score >= 70 else ("Medium" if score >= 45 else "Low")
    return score, tier, ", ".join(why)
