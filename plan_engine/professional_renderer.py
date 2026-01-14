# plan_engine/professional_renderer.py

from typing import List, Dict


class ProfessionalRenderer:
    def __init__(self, scale: float = 100.0):
        self.scale = scale

    def render(self, rooms: List[Dict], plot_width: float, plot_depth: float) -> str:
        """প্রফেশনাল SVG রেন্ডার"""
        svg_width = plot_width * self.scale
        svg_height = plot_depth * self.scale

        margin = 50
        total_width = svg_width + (2 * margin)
        total_height = svg_height + (2 * margin)

        svg = [
            f'<svg width="{total_width}" height="{total_height}" viewBox="0 0 {total_width} {total_height}" '
            'xmlns="http://www.w3.org/2000/svg">',

            # Background
            '<rect width="100%" height="100%" fill="#FFFFFF"/>',

            # Title
            f'<text x="{total_width / 2}" y="30" text-anchor="middle" '
            'font-family="Arial, sans-serif" font-size="24" font-weight="bold" '
            'fill="#2C3E50">ARCHITECTURAL FLOOR PLAN</text>',

            # Drawing area
            f'<rect x="{margin}" y="{margin}" width="{svg_width}" height="{svg_height}" '
            'fill="#FFFFFF" stroke="#000000" stroke-width="2"/>',

            # Plot dimensions
            f'<text x="{total_width / 2}" y="{margin + svg_height + 40}" text-anchor="middle" '
            'font-family="Arial" font-size="16" font-weight="bold" fill="#2C3E50">'
            f'PLOT: {plot_width}m × {plot_depth}m</text>'
        ]

        # Draw rooms
        for room in rooms:
            self._draw_room(svg, room, margin)

        # Add scale
        self._add_scale(svg, total_width, total_height)

        svg.append('</svg>')
        return '\n'.join(svg)

    def _draw_room(self, svg: List[str], room: Dict, margin: float):
        """একটি রুম ড্র"""
        x = margin + (room["x"] * self.scale)
        y = margin + (room["y"] * self.scale)
        width = room["width"] * self.scale
        height = room["height"] * self.scale

        # Room rectangle
        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'fill="{room["color"]}" stroke="#333333" stroke-width="2"/>'
        )

        # Room walls (thicker)
        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            'fill="none" stroke="#000000" stroke-width="3"/>'
        )

        # Room name
        text_x = x + (width / 2)
        text_y = y + (height / 2)

        svg.append(
            f'<text x="{text_x}" y="{text_y}" text-anchor="middle" '
            'dominant-baseline="middle" font-family="Arial, sans-serif" '
            'font-size="14" font-weight="bold" fill="#000000">'
            f'{room["name"]}</text>'
        )

        # Room dimensions
        svg.append(
            f'<text x="{text_x}" y="{text_y + 20}" text-anchor="middle" '
            'dominant-baseline="middle" font-family="Arial" font-size="11" '
            'fill="#666666">{room["dimensions"]}</text>'
        )

    def _add_scale(self, svg: List[str], total_width: float, total_height: float):
        """স্কেল বার যোগ"""
        scale_x = total_width - 200
        scale_y = total_height - 50
        bar_length = 5 * self.scale  # 5 meters

        svg.append(
            f'<rect x="{scale_x}" y="{scale_y}" width="{bar_length}" height="8" '
            'fill="#2C3E50"/>'
        )

        svg.append(
            f'<text x="{scale_x + bar_length / 2}" y="{scale_y - 10}" text-anchor="middle" '
            'font-family="Arial" font-size="14" font-weight="bold" fill="#2C3E50">'
            '5 METERS</text>'
        )


# Backward compatibility
ArchitecturalRenderer = ProfessionalRenderer