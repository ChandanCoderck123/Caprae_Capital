import streamlit as st, pandas as pd, requests

st.title("SaaSquatch Priority Scoring")
file = st.file_uploader("Upload leads CSV", type=["csv"])
credit_guard = st.slider("Credit threshold (only enrich above score)", 0, 100, 60)

if file:
    df = pd.read_csv(file)
    items = df.to_dict(orient="records")
    r = requests.post("http://localhost:8000/score", json=items, timeout=30)
    out = pd.DataFrame(r.json()["items"]).sort_values("score", ascending=False)
    st.dataframe(out, use_container_width=True)
    st.download_button("Download scored CSV", out.to_csv(index=False), "scored_leads.csv", "text/csv")
    st.write(f"Enrich { (out['score']>=credit_guard).sum() } / {len(out)} leads (Credit Guard)")
