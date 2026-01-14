# plan_engine/improved_allocator.py

import math
from typing import List, Dict, Tuple, Optional
from enum import Enum
import random


class RoomType(Enum):
    LIVING = "LIVING"
    DINING = "DINING"
    KITCHEN = "KITCHEN"
    BEDROOM = "BEDROOM"
    MASTER_BEDROOM = "MASTER_BEDROOM"
    BATHROOM = "BATHROOM"
    TOILET = "TOILET"
    FAMILY = "FAMILY"
    STUDY = "STUDY"
    GARAGE = "GARAGE"
    LAUNDRY = "LAUNDRY"
    PORCH = "PORCH"
    ALFRESCO = "ALFRESCO"
    WIR = "WIR"
    HALL = "HALL"
    STORE = "STORE"
    CORRIDOR = "CORRIDOR"


class ImprovedArchitecturalAllocator:
    def __init__(self, plot_width: float, plot_depth: float):
        self.plot_width = plot_width
        self.plot_depth = plot_depth
        self.wall_thickness = 0.23  # Standard 9" wall
        self.clearance = 0.9  # Minimum clearance between rooms
        self.grid_size = 0.3  # 30cm grid for placement

        # Bangladesh standard room dimensions (in meters)
        self.bangladesh_standards = {
            RoomType.LIVING: {
                "min": (3.66, 4.88),  # 12' x 16'
                "max": (4.88, 6.10),  # 16' x 20'
                "preferred": (4.27, 5.49),  # 14' x 18'
                "aspect_ratio": 1.2  # width:depth
            },
            RoomType.DINING: {
                "min": (3.05, 3.66),  # 10' x 12'
                "max": (3.66, 4.27),  # 12' x 14'
                "preferred": (3.35, 3.96),  # 11' x 13'
                "aspect_ratio": 1.1
            },
            RoomType.KITCHEN: {
                "min": (2.44, 3.05),  # 8' x 10'
                "max": (3.05, 3.66),  # 10' x 12'
                "preferred": (2.74, 3.35),  # 9' x 11'
                "aspect_ratio": 1.2
            },
            RoomType.BEDROOM: {
                "min": (3.05, 3.66),  # 10' x 12'
                "max": (3.66, 4.27),  # 12' x 14'
                "preferred": (3.35, 3.96),  # 11' x 13'
                "aspect_ratio": 1.1
            },
            RoomType.MASTER_BEDROOM: {
                "min": (3.66, 4.27),  # 12' x 14'
                "max": (4.27, 5.49),  # 14' x 18'
                "preferred": (3.96, 4.88),  # 13' x 16'
                "aspect_ratio": 1.2
            },
            RoomType.BATHROOM: {
                "min": (1.83, 2.44),  # 6' x 8'
                "max": (2.44, 3.05),  # 8' x 10'
                "preferred": (2.13, 2.74),  # 7' x 9'
                "aspect_ratio": 1.3
            },
            RoomType.TOILET: {
                "min": (1.22, 1.83),  # 4' x 6'
                "max": (1.52, 2.13),  # 5' x 7'
                "preferred": (1.37, 1.98),  # 4.5' x 6.5'
                "aspect_ratio": 1.4
            },
            RoomType.FAMILY: {
                "min": (3.05, 3.66),  # 10' x 12'
                "max": (3.66, 4.27),  # 12' x 14'
                "preferred": (3.35, 3.96),  # 11' x 13'
                "aspect_ratio": 1.1
            },
            RoomType.STUDY: {
                "min": (2.44, 3.05),  # 8' x 10'
                "max": (3.05, 3.66),  # 10' x 12'
                "preferred": (2.74, 3.35),  # 9' x 11'
                "aspect_ratio": 1.2
            },
            RoomType.GARAGE: {
                "min": (5.49, 5.49),  # 18' x 18'
                "max": (6.10, 6.10),  # 20' x 20'
                "preferred": (5.79, 5.79),  # 19' x 19'
                "aspect_ratio": 1.0
            },
            RoomType.LAUNDRY: {
                "min": (1.83, 2.13),  # 6' x 7'
                "max": (2.44, 2.74),  # 8' x 9'
                "preferred": (2.13, 2.44),  # 7' x 8'
                "aspect_ratio": 1.1
            },
            RoomType.STORE: {
                "min": (1.52, 1.83),  # 5' x 6'
                "max": (2.13, 2.44),  # 7' x 8'
                "preferred": (1.83, 2.13),  # 6' x 7'
                "aspect_ratio": 1.2
            },
            RoomType.HALL: {
                "min": (1.22, 2.44),  # 4' x 8'
                "max": (1.52, 10.0),  # 5' x variable
                "preferred": (1.37, 3.05),  # 4.5' x 10'
                "aspect_ratio": 0.45
            },
            RoomType.CORRIDOR: {
                "min": (1.07, 2.44),  # 3.5' x 8'
                "max": (1.37, 15.0),  # 4.5' x variable
                "preferred": (1.22, 3.66),  # 4' x 12'
                "aspect_ratio": 0.33
            }
        }

        # Colors for different rooms
        self.room_colors = {
            RoomType.LIVING: "#FFE4B5",  # Light Orange
            RoomType.DINING: "#FFDAB9",  # Peach
            RoomType.KITCHEN: "#E6E6FA",  # Lavender
            RoomType.BEDROOM: "#D8BFD8",  # Thistle
            RoomType.MASTER_BEDROOM: "#DDA0DD",  # Plum
            RoomType.BATHROOM: "#B0E0E6",  # Powder Blue
            RoomType.TOILET: "#87CEFA",  # Light Sky Blue
            RoomType.FAMILY: "#FAFAD2",  # Light Goldenrod
            RoomType.STUDY: "#F0FFF0",  # Honeydew
            RoomType.GARAGE: "#D3D3D3",  # Light Gray
            RoomType.LAUNDRY: "#F5F5F5",  # White Smoke
            RoomType.STORE: "#BC8F8F",  # Rosy Brown
            RoomType.HALL: "#F8F8FF",  # Ghost White
            RoomType.CORRIDOR: "#F0F8FF",  # Alice Blue
            RoomType.PORCH: "#FFFACD",  # Lemon Chiffon
            RoomType.ALFRESCO: "#F0FFFF",  # Azure
            RoomType.WIR: "#FFF0F5",  # Lavender Blush
        }

        # Room priorities (higher = placed earlier)
        self.room_priority = {
            RoomType.GARAGE: 10,
            RoomType.LIVING: 9,
            RoomType.MASTER_BEDROOM: 8,
            RoomType.BEDROOM: 7,
            RoomType.KITCHEN: 6,
            RoomType.DINING: 5,
            RoomType.BATHROOM: 4,
            RoomType.HALL: 3,
            RoomType.CORRIDOR: 2,
            RoomType.OTHERS: 1
        }

    def allocate_floor_plan(self, requirements: Dict) -> List[Dict]:
        """
        Smart allocation using grid-based approach
        """
        # Convert to meters if in feet
        if self.plot_width > 50:  # Assuming feet if > 50
            self.plot_width *= 0.3048
            self.plot_depth *= 0.3048

        # Initialize grid
        grid_cols = int(self.plot_width / self.grid_size)
        grid_rows = int(self.plot_depth / self.grid_size)
        grid = [[0 for _ in range(grid_cols)] for _ in range(grid_rows)]

        rooms = []
        placed_rooms = []

        # 1. Generate room list based on requirements
        room_list = self._generate_room_list(requirements)

        # 2. Sort rooms by priority
        room_list.sort(key=lambda x: self.room_priority.get(
            x["type"], self.room_priority[RoomType.OTHERS]
        ), reverse=True)

        # 3. Place rooms strategically
        for room_spec in room_list:
            room_type = room_spec["type"]
            room_data = self.bangladesh_standards[room_type]

            # Try multiple positions
            placed = False
            for attempt in range(10):  # Try 10 different positions
                # Determine room size (try preferred first)
                if attempt == 0:
                    width, depth = room_data["preferred"]
                else:
                    # Try smaller size if can't place
                    width = random.uniform(room_data["min"][0], room_data["preferred"][0])
                    depth = random.uniform(room_data["min"][1], room_data["preferred"][1])

                # Calculate in grid cells
                width_cells = int(width / self.grid_size)
                depth_cells = int(depth / self.grid_size)

                # Find suitable position
                for y in range(grid_rows - depth_cells + 1):
                    for x in range(grid_cols - width_cells + 1):
                        if self._can_place_room(grid, x, y, width_cells, depth_cells, room_type):
                            # Place room
                            self._place_room(grid, x, y, width_cells, depth_cells, room_type)

                            # Calculate actual coordinates
                            actual_x = x * self.grid_size
                            actual_y = y * self.grid_size

                            # Create room dict
                            room = self._create_room_dict(
                                room_type, actual_x, actual_y, width, depth
                            )

                            # Add to corridor if needed
                            if len(placed_rooms) > 0 and room_type not in [RoomType.HALL, RoomType.CORRIDOR]:
                                self._add_corridor_if_needed(rooms, room, placed_rooms[-1])

                            rooms.append(room)
                            placed_rooms.append(room)
                            placed = True
                            break
                    if placed:
                        break
                if placed:
                    break

        # 4. Add missing corridors and connections
        rooms = self._connect_rooms_with_corridors(rooms)

        # 5. Add doors and windows
        rooms = self._add_doors_windows(rooms)

        return rooms

    def _generate_room_list(self, requirements: Dict) -> List[Dict]:
        """Generate list of rooms needed based on requirements"""
        rooms = []

        # Required rooms
        if requirements.get("has_garage", False):
            rooms.append({"type": RoomType.GARAGE, "count": 1})

        # Living area
        rooms.append({"type": RoomType.LIVING, "count": 1})

        if requirements.get("has_dining", True):
            rooms.append({"type": RoomType.DINING, "count": 1})

        # Kitchen
        rooms.append({"type": RoomType.KITCHEN, "count": 1})

        # Bedrooms
        bedroom_count = requirements.get("bedrooms", 3)
        rooms.append({"type": RoomType.MASTER_BEDROOM, "count": 1})
        if bedroom_count > 1:
            rooms.append({"type": RoomType.BEDROOM, "count": bedroom_count - 1})

        # Bathrooms
        bathroom_count = requirements.get("bathrooms", 2)
        rooms.append({"type": RoomType.BATHROOM, "count": bathroom_count})

        # Optional rooms
        if requirements.get("has_family_room", False):
            rooms.append({"type": RoomType.FAMILY, "count": 1})

        if requirements.get("has_study", False):
            rooms.append({"type": RoomType.STUDY, "count": 1})

        if requirements.get("has_laundry", True):
            rooms.append({"type": RoomType.LAUNDRY, "count": 1})

        if requirements.get("has_store", True):
            rooms.append({"type": RoomType.STORE, "count": 1})

        # Entry hall
        rooms.append({"type": RoomType.HALL, "count": 1})

        return rooms

    def _can_place_room(self, grid: List[List[int]], x: int, y: int,
                        width: int, depth: int, room_type: RoomType) -> bool:
        """Check if room can be placed at given grid position"""
        # Check bounds
        if x + width > len(grid[0]) or y + depth > len(grid):
            return False

        # Check if cells are empty
        for i in range(y, y + depth):
            for j in range(x, x + width):
                if grid[i][j] != 0:
                    return False

        # Special placement rules
        if room_type == RoomType.GARAGE:
            # Garage should be near entrance (bottom of plot)
            if y < len(grid) * 0.7:  # Not too far from bottom
                return False

        elif room_type == RoomType.KITCHEN:
            # Kitchen should not be too far from dining
            pass  # Will be handled by adjacency check

        return True

    def _place_room(self, grid: List[List[int]], x: int, y: int,
                    width: int, depth: int, room_type: RoomType):
        """Mark grid cells as occupied by room"""
        for i in range(y, y + depth):
            for j in range(x, x + width):
                grid[i][j] = 1  # 1 means occupied

    def _create_room_dict(self, room_type: RoomType, x: float, y: float,
                          width: float, depth: float) -> Dict:
        """Create room dictionary with all required info"""
        room_name = room_type.value
        if room_type == RoomType.MASTER_BEDROOM:
            room_name = "MASTER BEDROOM"
        elif room_type == RoomType.BATHROOM:
            room_name = "BATHROOM"

        area_sqm = width * depth
        area_sqft = area_sqm * 10.764

        return {
            "name": room_name,
            "type": room_type,
            "x": round(x, 2),
            "y": round(y, 2),
            "width": round(width, 2),
            "height": round(depth, 2),
            "color": self.room_colors[room_type],
            "area": round(area_sqm, 2),
            "area_sqm": round(area_sqm, 2),
            "area_sqft": round(area_sqft, 2),
            "dimensions": f"{width:.2f}m x {depth:.2f}m"
        }

    def _add_corridor_if_needed(self, all_rooms: List[Dict],
                                new_room: Dict, last_room: Dict):
        """Add corridor between rooms if they're not adjacent"""
        # Calculate distance between rooms
        x1, y1 = new_room["x"] + new_room["width"] / 2, new_room["y"] + new_room["height"] / 2
        x2, y2 = last_room["x"] + last_room["width"] / 2, last_room["y"] + last_room["height"] / 2

        distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

        if distance > 3.0:  # If rooms are more than 3m apart
            # Add a corridor
            corridor_width = 1.2  # Standard corridor width
            corridor_length = distance

            # Calculate corridor position
            corridor_x = min(x1, x2) - corridor_width / 2
            corridor_y = min(y1, y2)

            corridor = {
                "name": "CORRIDOR",
                "type": RoomType.CORRIDOR,
                "x": round(corridor_x, 2),
                "y": round(corridor_y, 2),
                "width": round(corridor_width, 2),
                "height": round(corridor_length, 2),
                "color": self.room_colors[RoomType.CORRIDOR],
                "area": round(corridor_width * corridor_length, 2),
                "area_sqm": round(corridor_width * corridor_length, 2),
                "area_sqft": round(corridor_width * corridor_length * 10.764, 2),
                "dimensions": f"{corridor_width:.2f}m x {corridor_length:.2f}m"
            }

            all_rooms.append(corridor)

    def _connect_rooms_with_corridors(self, rooms: List[Dict]) -> List[Dict]:
        """Add corridors to connect all rooms"""
        # Group rooms by zone
        living_zone = [r for r in rooms if r["type"] in [
            RoomType.LIVING, RoomType.DINING, RoomType.KITCHEN, RoomType.FAMILY
        ]]

        bedroom_zone = [r for r in rooms if r["type"] in [
            RoomType.MASTER_BEDROOM, RoomType.BEDROOM, RoomType.STUDY
        ]]

        service_zone = [r for r in rooms if r["type"] in [
            RoomType.BATHROOM, RoomType.TOILET, RoomType.LAUNDRY, RoomType.STORE
        ]]

        # Add main corridor connecting zones
        if living_zone and bedroom_zone:
            # Find central points
            living_center = self._calculate_zone_center(living_zone)
            bedroom_center = self._calculate_zone_center(bedroom_zone)

            # Add connecting corridor
            corridor_width = 1.2
            corridor_length = abs(bedroom_center[1] - living_center[1])

            corridor = {
                "name": "MAIN CORRIDOR",
                "type": RoomType.CORRIDOR,
                "x": round(living_center[0] - corridor_width / 2, 2),
                "y": round(min(living_center[1], bedroom_center[1]), 2),
                "width": round(corridor_width, 2),
                "height": round(corridor_length, 2),
                "color": self.room_colors[RoomType.CORRIDOR],
                "area": round(corridor_width * corridor_length, 2),
                "dimensions": f"{corridor_width:.2f}m x {corridor_length:.2f}m"
            }

            rooms.append(corridor)

        return rooms

    def _calculate_zone_center(self, rooms: List[Dict]) -> Tuple[float, float]:
        """Calculate center point of a zone"""
        if not rooms:
            return (0, 0)

        total_x = sum(r["x"] + r["width"] / 2 for r in rooms)
        total_y = sum(r["y"] + r["height"] / 2 for r in rooms)

        return (total_x / len(rooms), total_y / len(rooms))

    def _add_doors_windows(self, rooms: List[Dict]) -> List[Dict]:
        """Add door and window positions to rooms"""
        for room in rooms:
            room_type = room["type"]

            # Add doors based on room type
            if room_type in [RoomType.LIVING, RoomType.DINING, RoomType.FAMILY]:
                room["doors"] = [
                    {"wall": "bottom", "position": 0.5, "width": 0.9}  # Main door
                ]
                room["windows"] = [
                    {"wall": "top", "position": 0.3, "width": 1.8},
                    {"wall": "top", "position": 0.7, "width": 1.8}
                ]

            elif room_type in [RoomType.BEDROOM, RoomType.MASTER_BEDROOM, RoomType.STUDY]:
                room["doors"] = [
                    {"wall": "bottom", "position": 0.5, "width": 0.9}
                ]
                room["windows"] = [
                    {"wall": "top", "position": 0.5, "width": 1.5}
                ]

            elif room_type == RoomType.KITCHEN:
                room["doors"] = [
                    {"wall": "right", "position": 0.5, "width": 0.9}
                ]
                room["windows"] = [
                    {"wall": "top", "position": 0.5, "width": 1.2}
                ]

            elif room_type in [RoomType.BATHROOM, RoomType.TOILET]:
                room["doors"] = [
                    {"wall": "right", "position": 0.5, "width": 0.75}
                ]
                room["windows"] = [
                    {"wall": "top", "position": 0.8, "width": 0.6}
                ]

        return rooms


# Renderer with improved visualization
class ImprovedArchitecturalRenderer:
    def __init__(self, scale: float = 80.0):
        self.scale = scale
        self.colors = {
            "wall": "#2C3E50",
            "grid": "#BDC3C7",
            "dimension": "#E74C3C",
            "room_name": "#2C3E50",
            "room_dim": "#7F8C8D",
            "door": "#8B4513",
            "window": "#3498DB",
            "corridor": "#F8F9FA"
        }

    def render(self, rooms: List[Dict], plot_width: float, plot_depth: float) -> str:
        """Render professional architectural floor plan"""
        # Convert to meters if needed
        if plot_width > 30:
            plot_width_m = plot_width * 0.3048
            plot_depth_m = plot_depth * 0.3048
        else:
            plot_width_m = plot_width
            plot_depth_m = plot_depth

        svg_width = plot_width_m * self.scale
        svg_height = plot_depth_m * self.scale

        svg = [
            f'<svg width="{svg_width}" height="{svg_height}" '
            f'xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {svg_width} {svg_height}">',

            # Background
            '<rect width="100%" height="100%" fill="#FFFFFF"/>',

            # Plot boundary
            f'<rect x="2" y="2" width="{svg_width - 4}" height="{svg_height - 4}" '
            f'fill="none" stroke="{self.colors["wall"]}" stroke-width="3" '
            f'stroke-dasharray="10,5" opacity="0.7"/>'
        ]

        # Draw rooms
        for room in rooms:
            self._draw_room(svg, room)

        # Draw walls
        self._draw_walls(svg, rooms)

        # Draw doors and windows
        self._draw_doors_windows(svg, rooms)

        # Add dimensions
        self._add_dimensions(svg, plot_width_m, plot_depth_m)

        # Add title
        self._add_title(svg, svg_width)

        svg.append('</svg>')
        return '\n'.join(svg)

    def _draw_room(self, svg: List[str], room: Dict):
        """Draw room with proper styling"""
        x = room["x"] * self.scale
        y = room["y"] * self.scale
        width = room["width"] * self.scale
        height = room["height"] * self.scale

        # Room fill
        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'fill="{room["color"]}" opacity="0.8" '
            f'stroke="#CCCCCC" stroke-width="1"/>'
        )

        # Room name
        if room["type"].value not in ["CORRIDOR", "HALL"]:
            text_x = x + width / 2
            text_y = y + height / 2

            svg.append(
                f'<text x="{text_x}" y="{text_y}" '
                f'text-anchor="middle" dominant-baseline="middle" '
                f'font-family="Arial, sans-serif" font-size="14" font-weight="bold" '
                f'fill="{self.colors["room_name"]}">{room["name"]}</text>'
            )

            # Dimensions
            svg.append(
                f'<text x="{text_x}" y="{text_y + 20}" '
                f'text-anchor="middle" dominant-baseline="middle" '
                f'font-family="Arial, sans-serif" font-size="11" '
                f'fill="{self.colors["room_dim"]}">{room["dimensions"]}</text>'
            )

    def _draw_walls(self, svg: List[str], rooms: List[Dict]):
        """Draw walls between rooms"""
        wall_thickness = 0.23 * self.scale

        for i, room1 in enumerate(rooms):
            for room2 in rooms[i + 1:]:
                # Check if rooms are adjacent
                if self._are_adjacent(room1, room2):
                    # Draw wall between them
                    wall_path = self._get_wall_path(room1, room2)
                    if wall_path:
                        svg.append(
                            f'<path d="{wall_path}" '
                            f'fill="{self.colors["wall"]}" '
                            f'stroke="{self.colors["wall"]}" stroke-width="{wall_thickness}"/>'
                        )

    def _are_adjacent(self, room1: Dict, room2: Dict) -> bool:
        """Check if two rooms are adjacent"""
        x1, y1, w1, h1 = room1["x"], room1["y"], room1["width"], room1["height"]
        x2, y2, w2, h2 = room2["x"], room2["y"], room2["width"], room2["height"]

        # Check if rooms touch (with small tolerance)
        tolerance = 0.1 * self.scale

        return (abs(x1 + w1 - x2) < tolerance or
                abs(x2 + w2 - x1) < tolerance or
                abs(y1 + h1 - y2) < tolerance or
                abs(y2 + h2 - y1) < tolerance)

    def _get_wall_path(self, room1: Dict, room2: Dict) -> str:
        """Get SVG path for wall between two rooms"""
        # Simplified implementation
        x1, y1, w1, h1 = room1["x"], room1["y"], room1["width"], room1["height"]
        x2, y2, w2, h2 = room2["x"], room2["y"], room2["width"], room2["height"]

        x1 *= self.scale
        y1 *= self.scale
        w1 *= self.scale
        h1 *= self.scale
        x2 *= self.scale
        y2 *= self.scale
        w2 *= self.scale
        h2 *= self.scale

        # Find common edge
        if abs(x1 + w1 - x2) < 1:  # room1 right touches room2 left
            y_start = max(y1, y2)
            y_end = min(y1 + h1, y2 + h2)
            if y_start < y_end:
                return f"M {x1 + w1} {y_start} L {x1 + w1} {y_end}"

        elif abs(x2 + w2 - x1) < 1:  # room2 right touches room1 left
            y_start = max(y1, y2)
            y_end = min(y1 + h1, y2 + h2)
            if y_start < y_end:
                return f"M {x2 + w2} {y_start} L {x2 + w2} {y_end}"

        elif abs(y1 + h1 - y2) < 1:  # room1 bottom touches room2 top
            x_start = max(x1, x2)
            x_end = min(x1 + w1, x2 + w2)
            if x_start < x_end:
                return f"M {x_start} {y1 + h1} L {x_end} {y1 + h1}"

        elif abs(y2 + h2 - y1) < 1:  # room2 bottom touches room1 top
            x_start = max(x1, x2)
            x_end = min(x1 + w1, x2 + w2)
            if x_start < x_end:
                return f"M {x_start} {y2 + h2} L {x_end} {y2 + h2}"

        return ""

    def _draw_doors_windows(self, svg: List[str], rooms: List[Dict]):
        """Draw doors and windows"""
        for room in rooms:
            if "doors" in room:
                for door in room["doors"]:
                    self._draw_door(svg, room, door)

            if "windows" in room:
                for window in room["windows"]:
                    self._draw_window(svg, room, window)

    def _draw_door(self, svg: List[str], room: Dict, door: Dict):
        """Draw a door"""
        x = room["x"] * self.scale
        y = room["y"] * self.scale
        width = room["width"] * self.scale
        height = room["height"] * self.scale

        door_width = door["width"] * self.scale
        position = door["position"]
        wall = door["wall"]

        if wall == "bottom":
            door_x = x + width * position - door_width / 2
            door_y = y + height
            svg.append(
                f'<rect x="{door_x}" y="{door_y - 5}" width="{door_width}" height="5" '
                f'fill="{self.colors["door"]}" stroke="#654321" stroke-width="1"/>'
            )
            # Door swing arc
            svg.append(
                f'<path d="M {door_x + door_width} {door_y - 5} '
                f'A {door_width} {door_width} 0 0 1 {door_x} {door_y - 5 - door_width}" '
                f'fill="none" stroke="#654321" stroke-width="1" stroke-dasharray="2,2"/>'
            )

    def _draw_window(self, svg: List[str], room: Dict, window: Dict):
        """Draw a window"""
        x = room["x"] * self.scale
        y = room["y"] * self.scale
        width = room["width"] * self.scale
        height = room["height"] * self.scale

        window_width = window["width"] * self.scale
        position = window["position"]
        wall = window["wall"]

        if wall == "top":
            window_x = x + width * position - window_width / 2
            window_y = y
            svg.append(
                f'<rect x="{window_x}" y="{window_y}" width="{window_width}" height="8" '
                f'fill="{self.colors["window"]}" stroke="#2980B9" stroke-width="1" opacity="0.6"/>'
            )

    def _add_dimensions(self, svg: List[str], plot_width: float, plot_depth: float):
        """Add plot dimensions"""
        # Width dimension
        svg.append(
            f'<line x1="20" y1="30" x2="{plot_width * self.scale - 20}" y2="30" '
            f'stroke="{self.colors["dimension"]}" stroke-width="2"/>'
        )
        svg.append(
            f'<text x="{plot_width * self.scale / 2}" y="25" text-anchor="middle" '
            f'font-family="Arial" font-size="14" font-weight="bold" '
            f'fill="{self.colors["dimension"]}">{plot_width:.2f} m</text>'
        )

        # Depth dimension
        svg.append(
            f'<line x1="{plot_width * self.scale - 30}" y1="40" '
            f'x2="{plot_width * self.scale - 30}" y2="{plot_depth * self.scale - 20}" '
            f'stroke="{self.colors["dimension"]}" stroke-width="2"/>'
        )
        svg.append(
            f'<text x="{plot_width * self.scale - 20}" y="{plot_depth * self.scale / 2}" '
            f'text-anchor="middle" writing-mode="tb" '
            f'font-family="Arial" font-size="14" font-weight="bold" '
            f'fill="{self.colors["dimension"]}">{plot_depth:.2f} m</text>'
        )

    def _add_title(self, svg: List[str], svg_width: float):
        """Add title to drawing"""
        svg.append(
            f'<text x="20" y="20" font-family="Arial, sans-serif" '
            f'font-size="18" font-weight="bold" fill="#2C3E50">'
            f'বাংলাদেশ স্ট্যান্ডার্ড ফ্লোর প্ল্যান</text>'
        )

        svg.append(
            f'<text x="{svg_width - 20}" y="20" text-anchor="end" '
            f'font-family="Arial, sans-serif" font-size="12" fill="#7F8C8D">'
            f'Scale: 1:{int(100 / self.scale)}</text>'
        )