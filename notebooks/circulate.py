import joblib
import pandas as pd

features = t = [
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
TARGET_VARIABLES = [
    "CarbonFootprint_kgCO2eq_per_tonne",
    "WaterUsage_liters_per_tonne",
    "WasteGenerated_kg_per_tonne",
    "MaterialCircularityIndex",
]


def predict_lca_outcomes(model_path, new_data_list, feature_columns, target_columns):
    """
    Loads a trained model pipeline and predicts LCA outcomes for new data.

    Args:
        model_path (str): The file path to the saved .pkl model pipeline.
        new_data_list (list of lists): A list where each inner list represents a row of new input data.
        feature_columns (pd.Index): The column names for the input features, in the correct order.
        target_columns (list): The column names for the predicted target variables.

    Returns:
        pandas.DataFrame: A DataFrame containing the predictions.
    """
    print(f"\n--- Prediction Function Running ---")
    try:
        # Load the saved model pipeline. The pipeline includes the OrdinalEncoder.
        loaded_pipeline = joblib.load(model_path)
        print(f"Model loaded successfully from '{model_path}'.")

        # Create a DataFrame from the new data with the correct feature names
        new_data_df = pd.DataFrame(new_data_list, columns=feature_columns)
        print("\nNew data to predict:")
        print(new_data_df)

        # Use the loaded pipeline to make predictions
        new_predictions = loaded_pipeline.predict(new_data_df)

        # Format the predictions into a user-friendly DataFrame
        predicted_df = pd.DataFrame(new_predictions, columns=target_columns)
        return predicted_df

    except FileNotFoundError:
        print(f"Error: Model file not found at '{model_path}'")
        return None
    except Exception as e:
        print(f"An error occurred during prediction: {e}")
        return None


# --- 10. Demonstrate the Prediction Function ---
print("\n\n--- Using the Prediction Function on New Data ---")

# Define the two new data rows provided by the user
new_data_to_predict = [
    [
        2.1,
        "Underground",
        5.9,
        31.7435,
        13.7498,
        85.0464,
        32606.879,
        "Smelting",
        664.1397,
        233.7926,
        1750.8293,
        28.9596,
        "Metallurgical Coal",
        34.4,
        87.9,
        189.8074,
        6,
        10.0,
        41.0,
        89.1,
        25.1,
        5030.5,
    ],
    [
        2.8,
        "Underground",
        4.9,
        16.2603,
        9.8156,
        49.6526,
        15756.327,
        "Electrolysis",
        600.3834,
        748.7472,
        431.1052,
        43.0167,
        "Natural Gas",
        36.3,
        86.5,
        1000.6053,
        7,
        16.3,
        58.5,
        92.1,
        30.8,
        514.9,
    ],
]

# Call the function with the model path and the new data
# We pass `features.columns` and `TARGET_VARIABLES` to ensure consistency
final_predictions = predict_lca_outcomes(
    model_path="../../../artifacts/models/rf_lca_model.pkl",
    new_data_list=new_data_to_predict,
    feature_columns=features,
    target_columns=TARGET_VARIABLES,
)

if final_predictions is not None:
    print("\n--- Model Predictions for New Data ---")
    print(final_predictions)

print("\n--- Script Finished ---")
