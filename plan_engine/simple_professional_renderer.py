# plan_engine/simple_professional_renderer.py

from typing import List, Dict


class SimpleProfessionalRenderer:
    def __init__(self, scale: float = 15.0):
        self.scale = scale

    def render(self, rooms: List[Dict], corridors: List[Dict],
               plot_width: float, plot_depth: float) -> str:
        svg_width = plot_width * self.scale
        svg_height = plot_depth * self.scale

        svg = [
            f'<svg width="{svg_width}" height="{svg_height}" xmlns="http://www.w3.org/2000/svg">',
            f'<rect width="100%" height="100%" fill="#FFFFFF"/>',
            f'<rect x="0" y="0" width="{svg_width}" height="{svg_height}" '
            f'fill="none" stroke="#2C3E50" stroke-width="2"/>'
        ]

        # Draw corridors
        for corridor in corridors:
            self._draw_rectangle(svg, corridor)

        # Draw rooms
        for room in rooms:
            self._draw_room(svg, room)

        # Add entry point
        entry_x = svg_width / 2
        entry_y = svg_height - 10
        svg.append(
            f'<circle cx="{entry_x}" cy="{entry_y}" r="8" '
            f'fill="#E74C3C" stroke="#C0392B" stroke-width="2"/>'
        )
        svg.append(
            f'<text x="{entry_x}" y="{entry_y - 15}" '
            f'text-anchor="middle" font-family="Arial" font-size="10" '
            f'font-weight="bold" fill="#E74C3C">ENTRY</text>'
        )

        # Add grid
        grid_size = 10 * self.scale
        for x in range(int(grid_size), int(svg_width), int(grid_size)):
            svg.append(
                f'<line x1="{x}" y1="0" x2="{x}" y2="{svg_height}" '
                f'stroke="#BDC3C7" stroke-width="0.5" stroke-dasharray="5,5"/>'
            )

        for y in range(int(grid_size), int(svg_height), int(grid_size)):
            svg.append(
                f'<line x1="0" y1="{y}" x2="{svg_width}" y2="{y}" '
                f'stroke="#BDC3C7" stroke-width="0.5" stroke-dasharray="5,5"/>'
            )

        svg.append('</svg>')
        return '\n'.join(svg)

    def _draw_rectangle(self, svg: List[str], rect: Dict):
        x = rect["x"] * self.scale
        y = rect["y"] * self.scale
        width = rect["width"] * self.scale
        height = rect["height"] * self.scale

        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'fill="{rect["color"]}" stroke="#2C3E50" stroke-width="1.5" rx="2"/>'
        )

    def _draw_room(self, svg: List[str], room: Dict):
        x = room["x"] * self.scale
        y = room["y"] * self.scale
        width = room["width"] * self.scale
        height = room["height"] * self.scale

        # Room rectangle
        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'fill="{room["color"]}" stroke="#2C3E50" stroke-width="1.5" rx="3"/>'
        )

        # Room name
        text_x = x + width / 2
        text_y = y + height / 2

        svg.append(
            f'<text x="{text_x}" y="{text_y - 8}" '
            f'text-anchor="middle" font-family="Arial" font-size="11" '
            f'font-weight="bold" fill="#2C3E50">{room["name"]}</text>'
        )

        # Room area
        svg.append(
            f'<text x="{text_x}" y="{text_y + 10}" '
            f'text-anchor="middle" font-family="Arial" font-size="9" '
            f'fill="#34495E">{room["area"]} sqft</text>'
        )