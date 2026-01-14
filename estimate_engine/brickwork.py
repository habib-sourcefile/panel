def brickwork_estimate(
    length_ft: float,
    height_ft: float,
    thickness_inch: int,
    rate_brick: float,
    rate_mortar: float = 120
):
    # Wall area
    wall_area = length_ft * height_ft  # SFT

    # Brick qty thumb rule
    if thickness_inch == 5:
        brick_per_sft = 55
        mortar_per_sft = 0.02
    else:  # 10 inch
        brick_per_sft = 110
        mortar_per_sft = 0.04

    brick_qty = wall_area * brick_per_sft
    mortar_qty = wall_area * mortar_per_sft

    brick_cost = brick_qty * rate_brick
    mortar_cost = mortar_qty * rate_mortar

    total_cost = brick_cost + mortar_cost

    return {
        "summary": {
            "wall_area": round(wall_area, 2),
            "total_cost": round(total_cost, 0)
        },
        "materials": {
            "brick_qty": round(brick_qty),
            "mortar_qty": round(mortar_qty, 2)
        },
        "cost": {
            "brick_cost": round(brick_cost, 0),
            "mortar_cost": round(mortar_cost, 0)
        },
        "logic_notes": [
            f"Wall area = Length × Height = {length_ft} × {height_ft}",
            f"Brick quantity assumed {brick_per_sft} pcs per SFT",
            f"Mortar quantity assumed {mortar_per_sft} CFT per SFT",
            "Total cost = Brick cost + Mortar cost"
        ]
    }
