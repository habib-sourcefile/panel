from .factors import FACTORS

def calculate_materials(rcc_volume, brick_qty):
    cement_bag = rcc_volume * FACTORS["cement_per_rcc"]
    rod_ton = (rcc_volume * FACTORS["rod_per_rcc"]) / 1000

    return {
        "cement": round(cement_bag),
        "rod": round(rod_ton, 2),
        "sand": round(rcc_volume * 18),
        "brick": round(brick_qty)
    }
