
cd saasquatch-priority-scoring
python -m venv venv 
& .\venv\Scripts\Activate.ps1
pip install fastapi uvicorn pyyaml # for backend
pip install streamlit pandas requests # for frontend

# Backend
& .\venv\Scripts\Activate.ps1
cd backend
uvicorn app:app --reload --port 8000

# Frontend
& .\venv\Scripts\Activate.ps1
cd frontend
streamlit run app.py

1. Upload CSV → 2) See ranked leads + “why” → 3) Filter by tier → 4) Show “Credit Guard” count → 5) Export CSV.