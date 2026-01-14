# plan_engine/smart_allocator.py

import math
from typing import List, Dict


class SmartRoomAllocator:
    def __init__(self, plot_width: float, plot_depth: float):
        self.plot_width = plot_width
        self.plot_depth = plot_depth
        self.wall_thickness = 0.42
        self.clearance = 1.5

    def allocate_rooms(self, bedroom_count: int = 2) -> List[Dict]:
        rooms = []
        plot_area = self.plot_width * self.plot_depth

        # Room areas
        if plot_area < 1000:
            living_area = plot_area * 0.25
            bedroom_area = plot_area * 0.15
            kitchen_area = plot_area * 0.12
            toilet_area = plot_area * 0.05
            dining_area = plot_area * 0.10
        else:
            living_area = min(350, plot_area * 0.22)
            bedroom_area = min(220, plot_area * 0.14)
            kitchen_area = min(160, plot_area * 0.10)
            toilet_area = min(100, plot_area * 0.05)
            dining_area = min(180, plot_area * 0.08)

        # 1. Living Room
        living_width = min(self.plot_width * 0.6, math.sqrt(living_area * 1.3))
        living_height = living_area / living_width
        living_x = (self.plot_width - living_width) / 2
        living_y = self.plot_depth - living_height - self.wall_thickness - 5

        living_room = {
            "name": "LIVING ROOM",
            "x": living_x,
            "y": living_y,
            "width": living_width,
            "height": living_height,
            "color": "#F5E6CC",
            "area": round(living_area, 1)
        }
        rooms.append(living_room)

        # 2. Bedrooms
        bed_width = min(self.plot_width * 0.35, math.sqrt(bedroom_area * 1.2))
        bed_height = bedroom_area / bed_width

        for i in range(min(bedroom_count, 3)):  # Max 3 bedrooms
            bed_x = self.plot_width - bed_width - self.wall_thickness - 2
            bed_y = self.wall_thickness + i * (bed_height + self.clearance + 2)

            if bed_y + bed_height > self.plot_depth * 0.6:
                bed_y = self.wall_thickness
                bed_x -= bed_width + self.clearance

            bedroom = {
                "name": f"BEDROOM {i + 1}",
                "x": bed_x,
                "y": bed_y,
                "width": bed_width,
                "height": bed_height,
                "color": "#E1D5E7",
                "area": round(bedroom_area, 1)
            }
            rooms.append(bedroom)

        # 3. Kitchen
        kitchen_width = min(self.plot_width * 0.3, math.sqrt(kitchen_area))
        kitchen_height = kitchen_area / kitchen_width
        kitchen_x = self.wall_thickness + 2
        kitchen_y = self.wall_thickness + 2

        kitchen = {
            "name": "KITCHEN",
            "x": kitchen_x,
            "y": kitchen_y,
            "width": kitchen_width,
            "height": kitchen_height,
            "color": "#D4EDDA",
            "area": round(kitchen_area, 1)
        }
        rooms.append(kitchen)

        # 4. Dining
        dining_width = min(self.plot_width * 0.3, math.sqrt(dining_area * 1.1))
        dining_height = dining_area / dining_width
        dining_x = kitchen_x + kitchen_width + self.clearance
        dining_y = kitchen_y

        dining = {
            "name": "DINING",
            "x": dining_x,
            "y": dining_y,
            "width": dining_width,
            "height": dining_height,
            "color": "#F8D7DA",
            "area": round(dining_area, 1)
        }
        rooms.append(dining)

        # 5. Bathroom
        if bedroom_count > 0:
            toilet_width = bed_width * 0.6
            toilet_height = toilet_area / toilet_width
            toilet_x = self.plot_width - toilet_width - self.wall_thickness - 2
            toilet_y = self.plot_depth * 0.7

            toilet = {
                "name": "BATHROOM",
                "x": toilet_x,
                "y": toilet_y,
                "width": toilet_width,
                "height": toilet_height,
                "color": "#E8F4F8",
                "area": round(toilet_area, 1)
            }
            rooms.append(toilet)

        return rooms

    def get_circulation_space(self, rooms: List[Dict]) -> List[Dict]:
        corridors = []
        corridors.append({
            "name": "ENTRY HALL",
            "x": self.plot_width / 2 - 2.5,
            "y": self.plot_depth - 8,
            "width": 5,
            "height": 8,
            "color": "#F8F9FA",
            "area": 40
        })
        return corridors