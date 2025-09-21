from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Any
import joblib
import pandas as pd


# Define feature & target columns
FEATURE_COLUMNS = [
    "OreGrade_percent",
    "MiningMethod",
    "WasteRockRatio",
    "ExtractionReagents_kg_per_tonne",
    "LandUse_m2_per_tonne",
    "OnsiteFuelConsumption_liters_per_tonne",
    "WaterConsumption_liters_per_tonne_upstream",
    "ProductionTechnology",
    "ElectricityGridCarbonIntensity_gCO2eq_per_kWh",
    "AncillaryMaterials_kg_per_tonne",
    "DirectProcessEmissions_kgCO2eq_per_tonne",
    "SlagValorizationRate_percent",
    "ThermalEnergySource",
    "ProductLifespan_years",
    "MaterialEfficiency_manufacturing_percent",
    "InUseEnergySaving_kWh_per_tonne",
    "CorrosionResistance_index_1_10",
    "RecycledContent_percent",
    "EndOfLifeCollectionRate_percent",
    "RecyclingYield_percent",
    "DowncyclingRate_percent",
    "TransportationDistance_km",
]

TARGET_COLUMNS = [
    "CarbonFootprint_kgCO2eq_per_tonne",
    "WaterUsage_liters_per_tonne",
    "WasteGenerated_kg_per_tonne",
    "MaterialCircularityIndex",
]

MODEL_PATH = "artifacts/models/rf_lca_model.pkl"


class InputData(BaseModel):
    data: List[List[Any]]  # list of rows, each row is list of feature values


# Prediction function
def predict_lca_outcomes(new_data_list: List[List[Any]]):
    try:
        # Load trained pipeline
        pipeline = joblib.load(MODEL_PATH)

        # Convert to DataFrame
        new_data_df = pd.DataFrame(new_data_list, columns=FEATURE_COLUMNS)

        # Predict
        predictions = pipeline.predict(new_data_df)

        # Return as list of dicts
        predicted_df = pd.DataFrame(predictions, columns=TARGET_COLUMNS)
        return predicted_df.to_dict(orient="records")

    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Model not found at {MODEL_PATH}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
