from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any, List, Optional
import uvicorn
from src.tekathon_ml_apis.services.circularity_prediction import predict_lca_outcomes
from src.tekathon_ml_apis.services.optimize import generate_optimization_recommendations


app = FastAPI(
    title="Tekathon ML APIs",
    description="APIs for Tekathon ML models",
    version="1.0.0",
)


# circularity detection model
class CircularityDetectionRequestModel(BaseModel):
    data: List[List[Any]]  # list of rows, each row is list of feature values


@app.post("/circularity", tags=["Circularity Detection"])
async def circularity_detection(request: CircularityDetectionRequestModel):
    predictions = predict_lca_outcomes(request.data)
    return {"predictions": predictions}


# ai optimization model
# Define the Component model
class Component(BaseModel):
    name: Optional[str] = None
    materialType: Optional[str] = None
    materialGrade: Optional[str] = None
    requiredQuantity: Optional[int] = 10
    unit: Optional[str] = "kg"


# Define the Bill of Materials (BOM) model
class BOM(BaseModel):
    id: Optional[str] = None
    productName: Optional[str] = None
    components: List[Component] = []


# Define the Inventory model (for inventory data)
class InventoryItem(BaseModel):
    id: str
    type: str
    quantity: float
    unit: str
    source: str


# Define the Preferences model (for user preferences)
class Preferences(BaseModel):
    prioritize_recycled: Optional[bool] = True
    cost_weight: Optional[float] = 0.3
    environmental_weight: Optional[float] = 0.7


@app.post("/bom-optimize", tags=["AI Optimization"])
async def ai_optimization(
    bom: BOM, inventory: List[InventoryItem], preferences: Preferences = Preferences()
):
    # import joblib

    # generate_optimization_recommendations = joblib.load(
    #     "artifacts/models/ai_optimization_model.joblib"
    # )
    # Dummy implementation for AI optimization
    result = generate_optimization_recommendations(
        bom.dict(), [item.dict() for item in inventory]
    )
    return {"optimization_score": result}


# health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8085)
