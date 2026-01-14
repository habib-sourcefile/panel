def rcc_slab_estimate(
    slab_area_sft: float,
    thickness_inch: float,
    steel_percent: float,
    rate_cement: float,
    rate_rod: float,
    rate_sand: float,
    rate_aggregate: float
):
    # ---------------- BASIC VOLUME ----------------
    thickness_ft = thickness_inch / 12
    wet_volume = slab_area_sft * thickness_ft  # CFT

    # ---------------- DRY VOLUME ----------------
    dry_volume = wet_volume * 1.54

    # ---------------- MATERIAL BREAKDOWN (M20) ----------------
    cement_cft = dry_volume * (1 / 5.5)
    sand_cft = dry_volume * (1.5 / 5.5)
    aggregate_cft = dry_volume * (3 / 5.5)

    cement_bag = cement_cft / 1.25

    # ---------------- STEEL ----------------
    steel_kg = wet_volume * 160 * (steel_percent / 100)
    steel_ton = steel_kg / 1000

    # ---------------- COST ----------------
    cement_cost = cement_bag * rate_cement
    sand_cost = sand_cft * rate_sand
    aggregate_cost = aggregate_cft * rate_aggregate
    steel_cost = steel_ton * rate_rod

    total_cost = cement_cost + sand_cost + aggregate_cost + steel_cost

    return {
        "summary": {
            "slab_area": round(slab_area_sft, 2),
            "slab_thickness": thickness_inch,
            "total_cost": round(total_cost, 0)
        },
        "materials": {
            "cement": round(cement_bag, 2),
            "sand": round(sand_cft, 2),
            "aggregate": round(aggregate_cft, 2),
            "steel": round(steel_ton, 3)
        },
        "cost": {
            "cement_cost": round(cement_cost, 0),
            "sand_cost": round(sand_cost, 0),
            "aggregate_cost": round(aggregate_cost, 0),
            "steel_cost": round(steel_cost, 0)
        },
        "logic_notes": [
            "Slab wet volume = Area × Thickness",
            "Thickness converted from inch to feet",
            "Dry volume = Wet volume × 1.54",
            "Concrete mix assumed = 1 : 1.5 : 3 (M20)",
            "1 bag cement ≈ 1.25 CFT",
            "Steel quantity ≈ 160 kg per m³ (adjusted by steel %)",
            "Total cost = Cement + Sand + Aggregate + Steel"
        ]
    }
