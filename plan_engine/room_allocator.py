def allocate_rooms(plot_width, plot_depth):
    """
    plot_width, plot_depth = feet
    coordinate system:
    (0,0) bottom-left
    """

    WALL = 0.42  # 5 inch wall
    GAP = 0.5

    rooms = []

    # =============================
    # Living Room (Front-Left)
    # =============================
    living_width = plot_width * 0.5
    living_height = plot_depth * 0.35

    living = {
        "name": "Living Room",
        "x": WALL,
        "y": WALL,
        "width": living_width - WALL,
        "height": living_height - WALL,
        "color": "#d1d5db"
    }
    rooms.append(living)

    # =============================
    # Bedroom (Front-Right)
    # =============================
    bedroom_width = plot_width - living_width - WALL*2
    bedroom_height = living_height - WALL

    bedroom = {
        "name": "Bedroom",
        "x": living["x"] + living["width"] + WALL,
        "y": WALL,
        "width": bedroom_width,
        "height": bedroom_height,
        "color": "#fde9bd"
    }
    rooms.append(bedroom)

    # =============================
    # Toilet (Behind Bedroom)
    # =============================
    toilet_width = bedroom_width * 0.6
    toilet_height = plot_depth - bedroom_height - WALL*2

    toilet = {
        "name": "Toilet",
        "x": bedroom["x"],
        "y": bedroom["y"] + bedroom["height"] + WALL,
        "width": toilet_width,
        "height": toilet_height,
        "color": "#ffffff"
    }
    rooms.append(toilet)

    return rooms
