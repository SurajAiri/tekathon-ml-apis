class GenerateOptimizationRecommendations:
    def generate_optimization_recommendations(self, bom_data, inventory_data):
        import random
        from datetime import datetime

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
