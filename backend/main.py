from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient

from routes.ingredients import router as ingredient_router
from routes.recipes import router as recipe_router
from routes.pantry import router as pantry_router
from routes.nutrition import router as nutrition_router
from routes.suggestions import router as suggestions_router
from routes.graph import router as graph_router
from routes.rag import router as rag_router


# --------------------------------------------------
# FastAPI app initialization
# --------------------------------------------------

app = FastAPI(
    title="DietraAI API",
    description="Intelligent Meal & Calories Planning & Grocery Assistant",
    version="0.1.0"
)

# --------------------------------------------------
# CORS (IMPORTANT POUR LE FRONTEND)
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # développement / projet académique
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# API Routes
# --------------------------------------------------

app.include_router(ingredient_router)
app.include_router(recipe_router)
app.include_router(pantry_router)
app.include_router(nutrition_router)
app.include_router(suggestions_router)
app.include_router(graph_router)
app.include_router(rag_router)

# --------------------------------------------------
# MongoDB connection
# --------------------------------------------------

MONGO_URI = "mongodb://localhost:27017"
client = MongoClient(MONGO_URI)

db = client["dietraai"]

# --------------------------------------------------
# Health check endpoints
# --------------------------------------------------

@app.get("/")
def root():
    return {
        "status": "OK",
        "message": "DietraAI backend is running"
    }

@app.get("/test-db")
def test_db_connection():
    collections = db.list_collection_names()
    return {
        "database": "dietraai",
        "collections": collections,
        "message": "MongoDB connection successful"
    }
