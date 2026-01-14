# plan_engine/exact_pinoy_allocator.py

from typing import List, Dict
import math


class ExactPinoyAllocator:
    """তোমার ছবির exact replica তৈরি করে"""

    def __init__(self, plot_width: float, plot_depth: float):
        self.plot_width = plot_width
        self.plot_depth = plot_depth

    def allocate_floor_plan(self, requirements: Dict) -> List[Dict]:
        """
        Exact তোমার ছবির layout তৈরি করে
        """
        rooms = []

        # তোমার ছবির exact measurements (মিটারে)
        # ছবিতে দেখা যায়: 10.0 METERS লিখা আছে
        # সুতরাং পুরো width = 10.0 মিটার

        scale_factor = self.plot_width / 10.0  # Adjust to user's plot size

        # EXACT তোমার ছবির layout:
        # বাম কলাম (উপর থেকে নিচে): BEDROOM 3, BEDROOM 2, BEDROOM 1
        # ডান কলাম (উপর থেকে নিচে): DIRTY KITCHEN, KITCHEN, T&B, T&B

        # Room sizes (ছবি অনুযায়ী)
        room_height = 3.5 * scale_factor
        room_width = 3.5 * scale_factor

        # BEDROOM 3 (উপর বাম)
        rooms.append({
            "name": "BEDROOM 3",
            "x": 1.0 * scale_factor,
            "y": 1.0 * scale_factor,
            "width": room_width,
            "height": room_height,
            "color": "#E6E6FA",  # Light Lavender
            "type": "BEDROOM"
        })

        # BEDROOM 2 (মাঝ বাম)
        rooms.append({
            "name": "BEDROOM 2",
            "x": 1.0 * scale_factor,
            "y": (1.0 + room_height + 0.5) * scale_factor,
            "width": room_width,
            "height": room_height,
            "color": "#D8BFD8",  # Thistle
            "type": "BEDROOM"
        })

        # BEDROOM 1 (নিচ বাম)
        rooms.append({
            "name": "BEDROOM 1",
            "x": 1.0 * scale_factor,
            "y": (1.0 + 2 * room_height + 1.0) * scale_factor,
            "width": room_width,
            "height": room_height,
            "color": "#DDA0DD",  # Plum
            "type": "BEDROOM"
        })

        # DIRTY KITCHEN (উপর ডান)
        rooms.append({
            "name": "DIRTY KITCHEN",
            "x": (1.0 + room_width + 1.0) * scale_factor,
            "y": 1.0 * scale_factor,
            "width": room_width,
            "height": room_height * 0.7,  # ছবিতে একটু ছোট
            "color": "#F5FFFA",  # Mint Cream
            "type": "KITCHEN"
        })

        # KITCHEN (মাঝ ডান)
        rooms.append({
            "name": "KITCHEN",
            "x": (1.0 + room_width + 1.0) * scale_factor,
            "y": (1.0 + room_height * 0.7 + 0.5) * scale_factor,
            "width": room_width,
            "height": room_height * 0.9,
            "color": "#F0FFF0",  # Honeydew
            "type": "KITCHEN"
        })

        # T&B 1 (নিচ ডান, উপর)
        rooms.append({
            "name": "T&B",
            "x": (1.0 + room_width + 1.0) * scale_factor,
            "y": (1.0 + room_height * 0.7 + room_height * 0.9 + 1.0) * scale_factor,
            "width": room_width * 0.8,
            "height": room_height * 0.6,
            "color": "#E0FFFF",  # Light Cyan
            "type": "BATHROOM"
        })

        # T&B 2 (নিচ ডান, নিচ)
        rooms.append({
            "name": "T&B",
            "x": (1.0 + room_width + 1.0 + room_width * 0.8 + 0.2) * scale_factor,
            "y": (1.0 + room_height * 0.7 + room_height * 0.9 + 1.0) * scale_factor,
            "width": room_width * 0.8,
            "height": room_height * 0.6,
            "color": "#E0FFFF",  # Light Cyan
            "type": "BATHROOM"
        })

        # HALLWAY/CORRIDOR (মাঝখানে)
        corridor_width = 1.2 * scale_factor
        corridor_height = (3 * room_height + 2 * 0.5) * scale_factor

        rooms.append({
            "name": "CORRIDOR",
            "x": (1.0 + room_width + 0.1) * scale_factor,
            "y": 1.0 * scale_factor,
            "width": corridor_width,
            "height": corridor_height,
            "color": "#F8F8FF",  # Ghost White
            "type": "CORRIDOR"
        })

        # PORCH/ENTRANCE (সামনে)
        if requirements.get("has_porch", True):
            porch_width = 4.0 * scale_factor
            porch_height = 2.0 * scale_factor

            rooms.append({
                "name": "PORCH",
                "x": (self.plot_width / 2 - porch_width / 2),
                "y": 0.2 * scale_factor,
                "width": porch_width,
                "height": porch_height,
                "color": "#FAFAD2",  # Light Goldenrod
                "type": "PORCH"
            })

        # GARAGE (যদি চায়)
        if requirements.get("has_garage", True):
            garage_width = 5.0 * scale_factor
            garage_height = 5.0 * scale_factor

            rooms.append({
                "name": "GARAGE",
                "x": 0.5 * scale_factor,
                "y": (self.plot_depth - garage_height - 0.5) * scale_factor,
                "width": garage_width,
                "height": garage_height,
                "color": "#D3D3D3",  # Light Gray
                "type": "GARAGE"
            })

        # Calculate areas and dimensions
        for room in rooms:
            room["area_sqm"] = round(room["width"] * room["height"], 2)
            room["area_sqft"] = round(room["area_sqm"] * 10.764, 2)
            room["dimensions"] = f"{room['width'] / scale_factor:.1f}m × {room['height'] / scale_factor:.1f}m"

        return rooms


class ExactPinoyRenderer:
    """ছবির exact replica রেন্ডারার"""

    def __init__(self, scale: float = 100.0):
        self.scale = scale

    def render(self, rooms: List[Dict], plot_width: float, plot_depth: float) -> str:
        """Exact ছবির মতো রেন্ডার"""

        svg_width = plot_width * self.scale
        svg_height = plot_depth * self.scale

        margin = 50
        total_width = svg_width + 2 * margin
        total_height = svg_height + 2 * margin

        svg = [
            f'<svg width="{total_width}" height="{total_height}" '
            f'viewBox="0 0 {total_width} {total_height}" xmlns="http://www.w3.org/2000/svg">',

            # Background
            '<rect width="100%" height="100%" fill="#FFFFFF"/>',

            # Professional Title
            f'<text x="{total_width / 2}" y="30" text-anchor="middle" '
            'font-family="Arial, sans-serif" font-size="24" font-weight="bold" '
            'fill="#2C3E50">ARCHITECTURAL FLOOR PLAN</text>',

            # Drawing area with shadow
            f'<rect x="{margin - 10}" y="{margin - 10}" width="{svg_width + 20}" height="{svg_height + 20}" '
            'fill="#F8F9FA" stroke="#E0E0E0" stroke-width="1" rx="10"/>',

            # Plot boundary (thick black line)
            f'<rect x="{margin}" y="{margin}" width="{svg_width}" height="{svg_height}" '
            'fill="none" stroke="#000000" stroke-width="3"/>'
        ]

        # Draw grid (1 meter grid)
        grid_size = 1.0 * self.scale
        for x in range(int(grid_size), int(svg_width), int(grid_size)):
            svg.append(
                f'<line x1="{margin + x}" y1="{margin}" x2="{margin + x}" y2="{margin + svg_height}" '
                'stroke="#E0E0E0" stroke-width="0.5" opacity="0.5"/>'
            )

        for y in range(int(grid_size), int(svg_height), int(grid_size)):
            svg.append(
                f'<line x1="{margin}" y1="{margin + y}" x2="{margin + svg_width}" y2="{margin + y}" '
                'stroke="#E0E0E0" stroke-width="0.5" opacity="0.5"/>'
            )

        # Draw rooms (EXACT তোমার ছবির order এ)
        for room in rooms:
            self._draw_room_exact(svg, room, margin)

        # Draw walls between rooms
        self._draw_walls(svg, rooms, margin)

        # Add dimension lines (ছবির মতো "10.0 METERS")
        self._add_dimension_lines(svg, margin, svg_width, svg_height, plot_width)

        # Add scale bar (ছবির মতো)
        self._add_scale_bar(svg, total_width, total_height)

        # Add professional details
        self._add_professional_details(svg, total_width, total_height, plot_width, plot_depth)

        svg.append('</svg>')
        return '\n'.join(svg)

    def _draw_room_exact(self, svg: List[str], room: Dict, margin: float):
        """ছবির exact style এ রুম ড্র"""
        x = margin + (room["x"] * self.scale)
        y = margin + (room["y"] * self.scale)
        width = room["width"] * self.scale
        height = room["height"] * self.scale

        # Room with shadow (professional look)
        svg.append(
            f'<rect x="{x + 2}" y="{y + 2}" width="{width}" height="{height}" '
            'fill="#000000" opacity="0.05"/>'
        )

        # Room fill
        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'fill="{room["color"]}" '
            'stroke="#333333" stroke-width="2"/>'
        )

        # Room walls (thick)
        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            'fill="none" stroke="#000000" stroke-width="3"/>'
        )

        # Room name (BOLD and centered - exactly like your picture)
        text_x = x + width / 2
        text_y = y + height / 2

        svg.append(
            f'<text x="{text_x}" y="{text_y}" text-anchor="middle" '
            'dominant-baseline="middle" font-family="Arial, sans-serif" '
            'font-size="16" font-weight="bold" fill="#000000">'
            f'{room["name"]}</text>'
        )

        # Room dimensions (smaller text below)
        if "dimensions" in room:
            svg.append(
                f'<text x="{text_x}" y="{text_y + 20}" text-anchor="middle" '
                'dominant-baseline="middle" font-family="Arial" '
                'font-size="12" fill="#666666">'
                f'{room["dimensions"]}</text>'
            )

        # Room area (even smaller)
        if "area_sqm" in room:
            area_text = f'{room["area_sqm"]:.1f} m²'
            svg.append(
                f'<text x="{text_x}" y="{text_y + 35}" text-anchor="middle" '
                'dominant-baseline="middle" font-family="Arial" '
                'font-size="10" fill="#888888">'
                f'{area_text}</text>'
            )

    def _draw_walls(self, svg: List[str], rooms: List[Dict], margin: float):
        """দেয়াল ড্র"""
        wall_thickness = 4

        for room in rooms:
            x = margin + (room["x"] * self.scale)
            y = margin + (room["y"] * self.scale)
            width = room["width"] * self.scale
            height = room["height"] * self.scale

            # Draw four walls
            walls = [
                (x, y, x + width, y),  # Top
                (x + width, y, x + width, y + height),  # Right
                (x, y + height, x + width, y + height),  # Bottom
                (x, y, x, y + height)  # Left
            ]

            for wall in walls:
                svg.append(
                    f'<line x1="{wall[0]}" y1="{wall[1]}" x2="{wall[2]}" y2="{wall[3]}" '
                    f'stroke="#000000" stroke-width="{wall_thickness}" '
                    'stroke-linecap="square"/>'
                )

    def _add_dimension_lines(self, svg: List[str], margin: float,
                             svg_width: float, svg_height: float, plot_width: float):
        """ছবির মতো dimension lines"""
        # Horizontal dimension (তোমার ছবিতে "10.0 METERS")
        dimension_y = margin - 20

        svg.append(
            f'<line x1="{margin}" y1="{dimension_y}" '
            f'x2="{margin + svg_width}" y2="{dimension_y}" '
            'stroke="#FF0000" stroke-width="2"/>'
        )

        # Arrow heads
        svg.append(
            f'<polygon points="{margin},{dimension_y - 5} {margin},{dimension_y + 5} {margin - 10},{dimension_y}" '
            'fill="#FF0000"/>'
        )

        svg.append(
            f'<polygon points="{margin + svg_width},{dimension_y - 5} {margin + svg_width},{dimension_y + 5} {margin + svg_width + 10},{dimension_y}" '
            'fill="#FF0000"/>'
        )

        # "10.0 METERS" text (exactly like your picture)
        svg.append(
            f'<text x="{margin + svg_width / 2}" y="{dimension_y - 10}" text-anchor="middle" '
            'font-family="Arial, sans-serif" font-size="20" font-weight="bold" '
            'fill="#FF0000">10.0 METERS</text>'
        )

        # Vertical dimensions
        dimension_x = margin - 25

        svg.append(
            f'<line x1="{dimension_x}" y1="{margin}" '
            f'x2="{dimension_x}" y2="{margin + svg_height}" '
            'stroke="#FF0000" stroke-width="2"/>'
        )

        svg.append(
            f'<text x="{dimension_x - 15}" y="{margin + svg_height / 2}" text-anchor="middle" '
            'writing-mode="tb" font-family="Arial, sans-serif" font-size="16" '
            'font-weight="bold" fill="#FF0000">{plot_width:.1f} M</text>'
        )

    def _add_scale_bar(self, svg: List[str], total_width: float, total_height: float):
        """স্কেল বার যোগ"""
        scale_x = total_width - 180
        scale_y = total_height - 60

        # Scale bar (5 meters)
        bar_length = 5 * self.scale

        svg.append(
            f'<rect x="{scale_x}" y="{scale_y}" width="{bar_length}" height="10" '
            'fill="#2C3E50"/>'
        )

        # Scale text
        svg.append(
            f'<text x="{scale_x + bar_length / 2}" y="{scale_y - 10}" text-anchor="middle" '
            'font-family="Arial" font-size="14" font-weight="bold" fill="#2C3E50">'
            'SCALE 1:100</text>'
        )

        # Meter indicators
        for i in range(0, 6):
            tick_x = scale_x + (i * self.scale)
            svg.append(
                f'<line x1="{tick_x}" y1="{scale_y}" x2="{tick_x}" y2="{scale_y + 15}" '
                'stroke="#2C3E50" stroke-width="2"/>'
            )

            if i % 5 == 0:
                svg.append(
                    f'<text x="{tick_x}" y="{scale_y + 30}" text-anchor="middle" '
                    'font-family="Arial" font-size="12" fill="#2C3E50">{i}m</text>'
                )

    def _add_professional_details(self, svg: List[str], total_width: float, total_height: float,
                                  plot_width: float, plot_depth: float):
        """প্রফেশনাল ডিটেইলস যোগ"""
        # Project info box
        info_x = total_width - 250
        info_y = 80

        svg.append(
            f'<rect x="{info_x}" y="{info_y}" width="230" height="120" '
            'fill="#F8F9FA" stroke="#BDC3C7" stroke-width="1" rx="5"/>'
        )

        # Project title
        svg.append(
            f'<text x="{info_x + 15}" y="{info_y + 30}" '
            'font-family="Arial" font-size="16" font-weight="bold" '
            'fill="#2C3E50">PROJECT INFO</text>'
        )

        # Plot size
        svg.append(
            f'<text x="{info_x + 15}" y="{info_y + 55}" '
            'font-family="Arial" font-size="12" fill="#666">'
            f'Plot Size: {plot_width:.1f}m × {plot_depth:.1f}m</text>'
        )

        # Area
        area = plot_width * plot_depth
        svg.append(
            f'<text x="{info_x + 15}" y="{info_y + 75}" '
            'font-family="Arial" font-size="12" fill="#666">'
            f'Plot Area: {area:.1f} m² ({area * 10.764:.0f} ft²)</text>'
        )

        # Date
        svg.append(
            f'<text x="{info_x + 15}" y="{info_y + 95}" '
            'font-family="Arial" font-size="12" fill="#666">'
            'Drawing Date: 2024</text>'
        )

        # Scale
        svg.append(
            f'<text x="{info_x + 15}" y="{info_y + 115}" '
            'font-family="Arial" font-size="12" fill="#666">'
            f'Scale: 1:{int(100 / self.scale)}</text>'
        )

        # Architect stamp
        stamp_x = 50
        stamp_y = total_height - 100

        svg.append(
            f'<rect x="{stamp_x}" y="{stamp_y}" width="200" height="80" '
            'fill="none" stroke="#2C3E50" stroke-width="2" stroke-dasharray="5,5"/>'
        )

        svg.append(
            f'<text x="{stamp_x + 100}" y="{stamp_y + 30}" text-anchor="middle" '
            'font-family="Arial" font-size="14" font-weight="bold" '
            'fill="#2C3E50">ARCHITECT\'S STAMP</text>'
        )

        svg.append(
            f'<text x="{stamp_x + 100}" y="{stamp_y + 50}" text-anchor="middle" '
            'font-family="Arial" font-size="12" fill="#666">'
            'Professional Architectural Drawing</text>'
        )