from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from snowflake_client import fetch_data


app = FastAPI()

# Configure CORS middleware to allow requests from the frontend
# origins = [
#     "http://localhost:3000",  # React app URL
#     "https://your-production-url.com",  # Production URL
# ]
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/api/metrics")
def get_metrics():
    return fetch_data()