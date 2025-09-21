from pydantic import BaseModel, Field
from typing import List, Optional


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


from fastapi import FastAPI, HTTPException
from pydantic import ValidationError
from typing import List
import random
from datetime import datetime

app = FastAPI()


# # Dummy optimization function (the same as before)
def generate_optimization_recommendations(bom_data, inventory_data):
    processing_delay = random.uniform(500, 1500)
    material_allocation = []

    if "components" in bom_data:
        for index, component in enumerate(bom_data["components"]):
            recycled_percentage = random.randint(60, 100)  # 60-100%
            primary_percentage = 100 - recycled_percentage

            material_allocation.append(
                {
                    "product": bom_data.get("productName", f"Product {index + 1}"),
                    "component": component.get("name", f"Component {index + 1}"),
                    "material": component.get("materialType", "Unknown Material"),
                    "grade": component.get("materialGrade", "Standard"),
                    "allocations": [
                        {
                            "source": "Recycled",
                            "percentage": recycled_percentage,
                            "quantity": int(
                                (
                                    component.get("requiredQuantity", 10)
                                    * recycled_percentage
                                )
                                / 100
                            ),
                            "unit": component.get("unit", "kg"),
                            "cost_per_unit": random.randint(100, 150),
                            "availability": "Available",
                            "lead_time": random.randint(3, 10),
                        },
                        {
                            "source": "Primary",
                            "percentage": primary_percentage,
                            "quantity": int(
                                (
                                    component.get("requiredQuantity", 10)
                                    * primary_percentage
                                )
                                / 100
                            ),
                            "unit": component.get("unit", "kg"),
                            "cost_per_unit": random.randint(150, 250),
                            "availability": "Available",
                            "lead_time": random.randint(7, 14),
                        },
                    ],
                    "sustainability_score": random.randint(70, 100),
                    "confidence": random.randint(80, 100),
                }
            )

    logistics = {
        "optimal_routes": [
            {
                "route_id": f"ROUTE-{int(datetime.now().timestamp())}-001",
                "description": "Bauxite Mine → Odisha Processing Plant → Delhi Manufacturing",
                "materials": ["Aluminum", "Steel"],
                "total_distance": random.randint(800, 1300),
                "estimated_cost": random.randint(75000, 125000),
                "estimated_co2": random.randint(300, 500),
                "transport_modes": ["Rail", "Road"],
                "estimated_delivery": random.randint(7, 12),
            },
            {
                "route_id": f"ROUTE-{int(datetime.now().timestamp())}-002",
                "description": "Local Recycling Center → Processing → Manufacturing",
                "materials": ["Copper", "Plastic"],
                "total_distance": random.randint(150, 350),
                "estimated_cost": random.randint(35000, 60000),
                "estimated_co2": random.randint(80, 150),
                "transport_modes": ["Road"],
                "estimated_delivery": random.randint(3, 6),
            },
        ],
        "consolidation_opportunities": [
            {
                "opportunity": "Batch shipment consolidation",
                "potential_savings": random.randint(10, 25),
                "co2_reduction": random.randint(15, 35),
                "implementation_effort": "Medium",
            },
            {
                "opportunity": "Local supplier prioritization",
                "potential_savings": random.randint(20, 45),
                "co2_reduction": random.randint(25, 55),
                "implementation_effort": "Low",
            },
        ],
        "estimated_total_co2_saving": f"{random.randint(12, 22)}%",
        "estimated_cost_saving": f"{random.randint(7, 15)}%",
    }

    environmental_impact = {
        "carbon_footprint_reduction": random.randint(15, 35),
        "water_usage_reduction": random.randint(10, 25),
        "energy_savings": random.randint(18, 45),
        "waste_reduction": random.randint(22, 52),
        "circularity_improvement": random.randint(8, 20),
    }

    risk_assessment = {
        "supply_chain_risks": [
            {
                "risk": "Material shortage",
                "probability": "Low",
                "impact": "Medium",
                "mitigation": "Diversify supplier base",
            },
            {
                "risk": "Transportation delays",
                "probability": "Medium",
                "impact": "Low",
                "mitigation": "Build buffer inventory",
            },
            {
                "risk": "Quality variations",
                "probability": "Low",
                "impact": "High",
                "mitigation": "Enhanced quality testing",
            },
        ],
        "overall_risk_score": random.randint(20, 50),  # Low risk
    }

    return {
        "optimization_id": f"OPT-{int(datetime.now().timestamp())}-{random.randint(100000000, 999999999)}",
        "timestamp": datetime.now().isoformat(),
        "processing_time_ms": processing_delay,
        "recommendations": material_allocation,
        "logistics": logistics,
        "environmental_impact": environmental_impact,
        "risk_assessment": risk_assessment,
        "confidence_score": random.randint(85, 100),
        "model_version": "1.2.3-dummy",
        "data_sources": [
            "Material Inventory Database",
            "Historical Usage Patterns",
            "Market Price Feeds",
            "Transportation Networks",
            "Environmental Impact Database",
        ],
    }


# POST endpoint for optimization
@app.post("/api/optimize")
async def optimize(
    bom: BOM, inventory: List[InventoryItem], preferences: Preferences = Preferences()
):
    try:
        import joblib

        generator = joblib.load("artifacts/models/ai_optimization_model.joblib")
        # Generate optimization recommendations
        optimization_result = generator.generate_optimization_recommendations(
            bom.dict(), [item.dict() for item in inventory]
        )

        # Add request metadata
        response = {
            **optimization_result,
            "request_metadata": {
                "bom_id": bom.id or "unknown",
                "bom_name": bom.productName or "Unknown Product",
                "components_count": len(bom.components),
                "inventory_items_count": len(inventory),
                "preferences": preferences.dict(),
                "api_version": "1.0.0",
            },
        }

        return response

    except Exception as error:
        raise HTTPException(
            status_code=500, detail=f"Internal server error: {str(error)}"
        )


# GET endpoint to return API information
@app.get("/api")
async def api_info():
    return {
        "name": "LCA Optimization API",
        "version": "1.0.0",
        "description": "AI-powered material allocation and logistics optimization",
        "endpoints": {
            "POST /api/optimize": "Generate optimization recommendations",
        },
        "example_request": {
            "bom": {
                "id": "BOM-001",
                "productName": "Car Door Frame",
                "components": [
                    {
                        "name": "Main Frame",
                        "materialType": "Aluminum",
                        "materialGrade": "AA 6016",
                        "requiredQuantity": 15,
                        "unit": "kg",
                    },
                ],
            },
            "inventory": [
                {
                    "id": "MAT-001",
                    "type": "Aluminum",
                    "quantity": 200,
                    "unit": "tons",
                    "source": "Recycled",
                },
            ],
            "preferences": {
                "prioritize_recycled": True,
                "cost_weight": 0.3,
                "environmental_weight": 0.7,
            },
        },
        "response_fields": {
            "optimization_id": "Unique optimization session ID",
            "recommendations": "Material allocation recommendations",
            "logistics": "Transportation and routing optimization",
            "environmental_impact": "Environmental benefit analysis",
            "risk_assessment": "Supply chain risk evaluation",
            "confidence_score": "Overall recommendation confidence (0-100)",
        },
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
