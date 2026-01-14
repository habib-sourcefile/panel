# plan_engine/professional_allocator.py

from typing import List, Dict, Tuple, Optional
from enum import Enum
import math


class RoomType(Enum):
    LIVING_ROOM = "LIVING ROOM"
    DINING = "DINING"
    KITCHEN = "KITCHEN"
    DIRTY_KITCHEN = "DIRTY KITCHEN"
    BEDROOM_1 = "BEDROOM 1"
    BEDROOM_2 = "BEDROOM 2"
    BEDROOM_3 = "BEDROOM 3"
    MASTER_BEDROOM = "MASTER BEDROOM"
    T_B = "T&B"
    BATHROOM = "BATHROOM"
    TOILET = "TOILET"
    GARAGE = "GARAGE"
    PORCH = "PORCH"
    STORE = "STORE"
    HALL = "HALL"
    STAIRCASE = "STAIRCASE"
    FAMILY = "FAMILY"
    STUDY = "STUDY"
    LAUNDRY = "LAUNDRY"


class ProfessionalAllocator:
    """সরলীকৃত প্রফেশনাল অ্যালোকেটর"""

    def __init__(self, plot_width: float, plot_depth: float):
        self.plot_width = plot_width
        self.plot_depth = plot_depth
        self.wall_thickness = 0.23

        # রুমের সাইজ (মিটারে)
        self.room_sizes = {
            RoomType.LIVING_ROOM: (4.8, 6.0),
            RoomType.DINING: (3.6, 4.2),
            RoomType.KITCHEN: (3.0, 3.6),
            RoomType.DIRTY_KITCHEN: (2.4, 3.0),
            RoomType.BEDROOM_1: (3.6, 4.2),
            RoomType.BEDROOM_2: (3.3, 3.9),
            RoomType.BEDROOM_3: (3.0, 3.6),
            RoomType.MASTER_BEDROOM: (4.2, 4.8),
            RoomType.T_B: (2.1, 2.7),
            RoomType.BATHROOM: (2.1, 2.7),
            RoomType.GARAGE: (5.4, 5.4),
            RoomType.PORCH: (2.4, 4.8),
            RoomType.STAIRCASE: (2.4, 4.2),
            RoomType.HALL: (1.2, 8.0),
        }

        # রুমের রঙ
        self.room_colors = {
            RoomType.LIVING_ROOM: "#FFE4C4",
            RoomType.DINING: "#FFF8DC",
            RoomType.KITCHEN: "#F0FFF0",
            RoomType.DIRTY_KITCHEN: "#F5FFFA",
            RoomType.BEDROOM_1: "#E6E6FA",
            RoomType.BEDROOM_2: "#D8BFD8",
            RoomType.BEDROOM_3: "#DDA0DD",
            RoomType.MASTER_BEDROOM: "#DA70D6",
            RoomType.T_B: "#E0FFFF",
            RoomType.BATHROOM: "#AFEEEE",
            RoomType.GARAGE: "#D3D3D3",
            RoomType.PORCH: "#FAFAD2",
            RoomType.STAIRCASE: "#F5F5DC",
            RoomType.HALL: "#F8F8FF",
        }

    def allocate_floor_plan(self, requirements: Dict) -> List[Dict]:
        """সরলীকৃত ফ্লোর প্ল্যান তৈরি"""
        rooms = []

        current_x = self.wall_thickness
        current_y = self.wall_thickness

        print(f"Creating plan for {self.plot_width}m x {self.plot_depth}m plot")

        # 1. PORCH (সামনে)
        if requirements.get("has_porch", True):
            porch = self._create_room(RoomType.PORCH, current_x + 2, current_y)
            rooms.append(porch)
            current_y += porch["height"] + 0.5

        # 2. LIVING ROOM (পোর্চের পিছনে)
        living_room = self._create_room(RoomType.LIVING_ROOM, current_x + 1, current_y)
        rooms.append(living_room)

        # 3. DINING (লিভিং এর পাশে)
        dining_x = living_room["x"] + living_room["width"] + 1.0
        if dining_x + 3.6 < self.plot_width:
            dining = self._create_room(RoomType.DINING, dining_x, current_y)
            rooms.append(dining)

        # 4. KITCHEN (ডাইনিং এর পিছনে)
        kitchen_y = current_y + max(living_room["height"], 4.2) + 1.0
        kitchen = self._create_room(RoomType.KITCHEN, current_x, kitchen_y)
        rooms.append(kitchen)

        # 5. DIRTY KITCHEN (যদি চায়)
        if requirements.get("has_dirty_kitchen", False):
            dirty_kitchen = self._create_room(
                RoomType.DIRTY_KITCHEN,
                kitchen["x"] + kitchen["width"] + 0.5,
                kitchen_y
            )
            rooms.append(dirty_kitchen)

        # 6. BEDROOMS (ডান পাশে)
        bedroom_count = requirements.get("bedrooms", 3)
        bedroom_y = kitchen_y

        for i in range(min(bedroom_count, 3)):
            if i == 0:
                room_type = RoomType.BEDROOM_1
                room_name = "BEDROOM 1"
            elif i == 1:
                room_type = RoomType.BEDROOM_2
                room_name = "BEDROOM 2"
            else:
                room_type = RoomType.BEDROOM_3
                room_name = "BEDROOM 3"

            bed_x = self.plot_width - self.room_sizes[room_type][0] - self.wall_thickness - 1
            bed_y = bedroom_y + (i * (self.room_sizes[room_type][1] + 1.0))

            if bed_y + self.room_sizes[room_type][1] < self.plot_depth - 2:
                bedroom = self._create_room(room_type, bed_x, bed_y)
                bedroom["name"] = room_name
                rooms.append(bedroom)

        # 7. BATHROOMS (বেডরুমের পাশে)
        bathroom_count = requirements.get("bathrooms", 2)
        for i in range(min(bathroom_count, bedroom_count)):
            if i < len(rooms) and "BEDROOM" in rooms[-bedroom_count + i]["name"]:
                bedroom = rooms[-bedroom_count + i]
                bath_x = bedroom["x"] - 2.5
                bath_y = bedroom["y"]
                bathroom = self._create_room(RoomType.T_B, bath_x, bath_y)
                bathroom["name"] = "T&B"
                rooms.append(bathroom)

        # 8. GARAGE (বাম পাশে)
        if requirements.get("has_garage", True):
            garage_x = self.wall_thickness
            garage_y = self.plot_depth - 6.0
            garage = self._create_room(RoomType.GARAGE, garage_x, garage_y)
            rooms.append(garage)

        # 9. STAIRCASE (মাঝখানে)
        if requirements.get("has_staircase", True):
            stair_x = self.plot_width / 2 - 1.2
            stair_y = self.plot_depth / 2 - 2.1
            staircase = self._create_room(RoomType.STAIRCASE, stair_x, stair_y)
            rooms.append(staircase)

        # 10. HALL (মধ্যবর্তী করিডোর)
        hall_width = 1.2
        hall_height = self.plot_depth * 0.6
        hall_x = self.plot_width / 2 - hall_width / 2
        hall_y = self.plot_depth * 0.2

        hall = {
            "name": "HALL",
            "type": "HALL",
            "x": round(hall_x, 2),
            "y": round(hall_y, 2),
            "width": round(hall_width, 2),
            "height": round(hall_height, 2),
            "color": "#F8F8FF",
            "dimensions": f"{hall_width:.1f}m × {hall_height:.1f}m"
        }
        rooms.append(hall)

        # এলাকা ক্যালকুলেট করো
        for room in rooms:
            if "area_sqm" not in room:
                room["area_sqm"] = round(room["width"] * room["height"], 2)
                room["area_sqft"] = round(room["area_sqm"] * 10.764, 2)

        print(f"Created {len(rooms)} rooms")
        return rooms

    def _create_room(self, room_type: RoomType, x: float, y: float) -> Dict:
        """রুম তৈরি"""
        width, height = self.room_sizes[room_type]

        # Boundary check
        if x + width > self.plot_width - self.wall_thickness:
            x = self.plot_width - width - self.wall_thickness - 1

        if y + height > self.plot_depth - self.wall_thickness:
            y = self.plot_depth - height - self.wall_thickness - 1

        area_sqm = width * height
        area_sqft = area_sqm * 10.764

        return {
            "name": room_type.value,
            "type": room_type.value,
            "x": round(x, 2),
            "y": round(y, 2),
            "width": round(width, 2),
            "height": round(height, 2),
            "color": self.room_colors[room_type],
            "area_sqm": round(area_sqm, 2),
            "area_sqft": round(area_sqft, 2),
            "dimensions": f"{width:.1f}m × {height:.1f}m"
        }


# Backward compatibility
ArchitecturalAllocator = ProfessionalAllocator