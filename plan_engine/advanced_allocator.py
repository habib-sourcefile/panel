# plan_engine/advanced_allocator.py

import math
from typing import List, Dict


class AdvancedRoomAllocator:
    def __init__(self, plot_width: float, plot_depth: float):
        self.plot_width = plot_width
        self.plot_depth = plot_depth
        self.wall_thickness = 0.42  # 5 inches in feet

    def allocate_rooms(self, bedroom_count: int = 2, style: str = "modern") -> List[Dict]:
        """
        Advanced room allocation based on architectural principles
        Returns list of room dictionaries
        """
        rooms = []

        # Calculate plot area
        plot_area = self.plot_width * self.plot_depth

        # Room area calculations based on plot size
        if plot_area < 1000:
            living_area = plot_area * 0.25
            bedroom_area = plot_area * 0.15
            kitchen_area = plot_area * 0.12
            toilet_area = plot_area * 0.05
            dining_area = plot_area * 0.10
        else:
            living_area = min(300, plot_area * 0.20)
            bedroom_area = min(200, plot_area * 0.12)
            kitchen_area = min(150, plot_area * 0.10)
            toilet_area = min(80, plot_area * 0.04)
            dining_area = min(150, plot_area * 0.08)

        # 1. Living Room (front-left)
        living_width = min(self.plot_width * 0.7, math.sqrt(living_area * 1.2))
        living_height = living_area / living_width

        living_room = {
            "name": "Living Room",
            "x": self.wall_thickness,
            "y": self.plot_depth - living_height - self.wall_thickness,
            "width": living_width - self.wall_thickness,
            "height": living_height - self.wall_thickness,
            "color": "#e8f4f8",
            "area": round(living_area, 2)
        }
        rooms.append(living_room)

        # 2. Bedrooms (front-right, stacked vertically)
        bed_width = math.sqrt(bedroom_area * 1.2)
        bed_height = bedroom_area / bed_width

        for i in range(bedroom_count):
            x = self.plot_width - bed_width - self.wall_thickness
            y = self.wall_thickness + i * (bed_height + self.wall_thickness)

            bedroom = {
                "name": f"Bedroom {i + 1}",
                "x": x,
                "y": y,
                "width": bed_width - self.wall_thickness,
                "height": bed_height - self.wall_thickness,
                "color": "#f5e8d0",
                "area": round(bedroom_area, 2)
            }
            rooms.append(bedroom)

        # 3. Kitchen (bottom-left)
        kitchen_width = math.sqrt(kitchen_area * 0.8)
        kitchen_height = kitchen_area / kitchen_width

        kitchen = {
            "name": "Kitchen",
            "x": self.wall_thickness,
            "y": self.wall_thickness,
            "width": kitchen_width - self.wall_thickness,
            "height": kitchen_height - self.wall_thickness,
            "color": "#f0f0f0",
            "area": round(kitchen_area, 2)
        }
        rooms.append(kitchen)

        # 4. Toilet (near bedrooms)
        toilet_width = bed_width * 0.6
        toilet_height = toilet_area / toilet_width

        # Place toilet after last bedroom
        last_bedroom_y = self.wall_thickness + (bedroom_count - 1) * (bed_height + self.wall_thickness)

        toilet = {
            "name": "Toilet",
            "x": self.plot_width - toilet_width - self.wall_thickness,
            "y": last_bedroom_y + bed_height + self.wall_thickness,
            "width": toilet_width - self.wall_thickness,
            "height": toilet_height - self.wall_thickness,
            "color": "#ffffff",
            "area": round(toilet_area, 2)
        }
        rooms.append(toilet)

        # 5. Dining Area (if space available)
        if plot_area > 800:
            dining_width = math.sqrt(dining_area * 1.0)
            dining_height = dining_area / dining_width

            dining = {
                "name": "Dining Area",
                "x": living_room["x"] + living_room["width"] + self.wall_thickness,
                "y": living_room["y"],
                "width": dining_width - self.wall_thickness,
                "height": dining_height - self.wall_thickness,
                "color": "#e8f8e8",
                "area": round(dining_area, 2)
            }
            rooms.append(dining)

        return rooms