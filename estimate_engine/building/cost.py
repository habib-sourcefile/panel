def calculate_costs(materials, rates, construction_type):
    finishing_multiplier = 1.0
    if construction_type == "premium":
        finishing_multiplier = 1.25

    structure_cost = (
        materials["cement"] * rates["cement"] +
        materials["rod"] * rates["rod"]
    )

    finishing_cost = (
        materials["brick"] * rates["brick"]
    ) * finishing_multiplier

    total = structure_cost + finishing_cost

    return {
        "structure": round(structure_cost),
        "finishing": round(finishing_cost),
        "total": round(total)
    }
