from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Portfolio Dashboard API")

# 1. Add CORS middleware to allow requests from your Vue frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173", 
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Your data endpoint
@app.get("/api/data")
def get_sample_data():
    return {
        "status": "success",
        "data": [
            {"month": "January", "sales": 120, "visitors": 400},
            {"month": "February", "sales": 190, "visitors": 550},
            {"month": "March", "sales": 250, "visitors": 700}
        ]
    }