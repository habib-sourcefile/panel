from .quantity import *
from .materials import calculate_materials
from .cost import calculate_costs

def run_estimate(inputs):
    plot_area = inputs["plot_area"]
    floors = inputs["floors"]
    rates = inputs["rates"]
    ctype = inputs["type"]

    plinth = calculate_plinth_area(plot_area)
    builtup = calculate_total_builtup(plinth, floors)

    rcc_volume = calculate_rcc_volume(builtup)
    brick_qty = calculate_brick_quantity(builtup)
    plaster_area = calculate_plaster_area(builtup)

    materials = calculate_materials(rcc_volume, brick_qty)
    costs = calculate_costs(materials, rates, ctype)

    return {
        "summary": {
            "total": costs["total"],
            "structure": costs["structure"],
            "finishing": costs["finishing"]
        },
        "structure": {
            "rcc_qty": round(rcc_volume, 2),
            "brick_qty": round(brick_qty),
            "rcc_cost": costs["structure"]
        },
        "finishing": {
            "plaster_qty": round(plaster_area),
            "floor_qty": round(plaster_area * 0.6),
            "plaster_cost": int(costs["finishing"] * 0.3),
            "floor_cost": int(costs["finishing"] * 0.4)
        },
        "materials": materials,
        "logic_notes": [
            "Estimate based on standard residential building practice",
            "Structural quantities derived from typical RCC ratios",
            "Material consumption aligned with BNBC practice",
            "Rates based on user-defined market assumption",
            "Finishing adjusted by construction type"
        ]
    }
