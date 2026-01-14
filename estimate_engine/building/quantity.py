from .factors import FACTORS

def calculate_plinth_area(plot_area):
    return plot_area * FACTORS["plinth_ratio"]

def calculate_total_builtup(plinth, floors):
    return plinth * floors

def calculate_rcc_volume(builtup):
    return builtup * FACTORS["rcc_factor"]

def calculate_brick_quantity(builtup):
    return builtup * FACTORS["brick_factor"]

def calculate_plaster_area(builtup):
    return builtup * FACTORS["plaster_factor"]
