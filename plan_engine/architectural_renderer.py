# plan_engine/architectural_renderer.py

from typing import List, Dict
import math


class ArchitecturalRenderer:
    def __init__(self, scale: float = 80.0):  # 80 pixels per meter
        self.scale = scale
        self.colors = {
            "wall": "#2C3E50",
            "grid": "#BDC3C7",
            "dimension": "#E74C3C",
            "room_name": "#2C3E50",
            "room_dim": "#7F8C8D",
            "door": "#8B4513",
            "window": "#3498DB"
        }

    def render(self, rooms: List[Dict], plot_width: float, plot_depth: float) -> str:
        """Render professional architectural floor plan"""
        # Convert to meters if needed
        if plot_width > 30:  # Assuming feet if > 30
            plot_width_m = plot_width * 0.3048
            plot_depth_m = plot_depth * 0.3048
        else:
            plot_width_m = plot_width
            plot_depth_m = plot_depth

        svg_width = plot_width_m * self.scale
        svg_height = plot_depth_m * self.scale

        svg = [
            f'<svg width="{svg_width}" height="{svg_height}" xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {svg_width} {svg_height}">',

            # Background
            f'<rect width="100%" height="100%" fill="#FFFFFF"/>',

            # Plot boundary with thick line
            f'<rect x="2" y="2" width="{svg_width - 4}" height="{svg_height - 4}" '
            f'fill="none" stroke="{self.colors["wall"]}" stroke-width="3"/>'
        ]

        # Add architectural grid (1m grid)
        self._add_arch_grid(svg, svg_width, svg_height)

        # Draw rooms
        for room in rooms:
            self._draw_arch_room(svg, room)

        # Add doors and windows
        self._add_doors_windows(svg, rooms)

        # Add dimensions
        self._add_dimensions(svg, rooms, plot_width_m, plot_depth_m)

        # Add title and scale
        self._add_title_scale(svg, svg_width)

        # Add room list
        self._add_room_list(svg, rooms, svg_width, svg_height)

        svg.append('</svg>')
        return '\n'.join(svg)

    def _add_arch_grid(self, svg: List[str], width: float, height: float):
        """Add architectural grid (1 meter)"""
        grid_size = 1.0 * self.scale

        # Vertical lines
        for x in range(int(grid_size), int(width), int(grid_size)):
            svg.append(
                f'<line x1="{x}" y1="0" x2="{x}" y2="{height}" '
                f'stroke="{self.colors["grid"]}" stroke-width="0.5" '
                f'stroke-dasharray="2,2" opacity="0.3"/>'
            )

            # Grid labels every 5 meters
            if x % (5 * self.scale) < grid_size:
                svg.append(
                    f'<text x="{x}" y="15" text-anchor="middle" '
                    f'font-family="Arial" font-size="10" fill="#7F8C8D">'
                    f'{x / self.scale:.0f}m</text>'
                )

        # Horizontal lines
        for y in range(int(grid_size), int(height), int(grid_size)):
            svg.append(
                f'<line x1="0" y1="{y}" x2="{width}" y2="{y}" '
                f'stroke="{self.colors["grid"]}" stroke-width="0.5" '
                f'stroke-dasharray="2,2" opacity="0.3"/>'
            )

    def _draw_arch_room(self, svg: List[str], room: Dict):
        """Draw architectural room with dimensions"""
        x = room["x"] * self.scale
        y = room["y"] * self.scale
        width = room["width"] * self.scale
        height = room["height"] * self.scale

        # Room with shadow effect
        svg.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'fill="{room["color"]}" stroke="{self.colors["wall"]}" '
            f'stroke-width="2" rx="1" ry="1" '
            f'style="filter: drop-shadow(2px 2px 2px rgba(0,0,0,0.1))"/>'
        )

        # Room name (centered)
        text_x = x + width / 2
        text_y = y + height / 2

        svg.append(
            f'<text x="{text_x}" y="{text_y - 8}" '
            f'text-anchor="middle" font-family="Arial, sans-serif" '
            f'font-size="{max(12, min(16, self.scale / 6))}" font-weight="bold" '
            f'fill="{self.colors["room_name"]}">{room["name"]}</text>'
        )

        # Room dimensions
        svg.append(
            f'<text x="{text_x}" y="{text_y + 12}" '
            f'text-anchor="middle" font-family="Arial, sans-serif" '
            f'font-size="{max(10, min(14, self.scale / 8))}" '
            f'fill="{self.colors["room_dim"]}">{room.get("dimensions", "")}</text>'
        )

        # Room area
        area_text = f'{room["area_sqm"]:.1f} m² ({room["area_sqft"]:.0f} ft²)'
        svg.append(
            f'<text x="{text_x}" y="{text_y + 28}" '
            f'text-anchor="middle" font-family="Arial, sans-serif" '
            f'font-size="{max(9, min(12, self.scale / 10))}" '
            f'fill="#666">{area_text}</text>'
        )

    def _add_doors_windows(self, svg: List[str], rooms: List[Dict]):
        """Add doors and windows symbolically"""
        for room in rooms:
            x = room["x"] * self.scale
            y = room["y"] * self.scale
            width = room["width"] * self.scale
            height = room["height"] * self.scale

            # Add door for entry hall
            if room["name"] == "ENTRY HALL":
                door_width = 1.0 * self.scale * 0.8
                door_x = x + width / 2 - door_width / 2
                door_y = y + height

                # Door symbol
                svg.append(
                    f'<rect x="{door_x}" y="{door_y - 5}" width="{door_width}" '
                    f'height="5" fill="{self.colors["door"]}" '
                    f'stroke="#654321" stroke-width="1"/>'
                )

                # Door swing arc
                svg.append(
                    f'<path d="M {door_x + door_width} {door_y - 5} '
                    f'A {door_width} {door_width} 0 0 1 {door_x} {door_y - 5 - door_width}" '
                    f'fill="none" stroke="#654321" stroke-width="1" stroke-dasharray="2,2"/>'
                )

            # Add windows for living room and bedrooms
            if room["name"] in ["LIVING", "MASTER BED", "BED 2", "BED 3"]:
                # Window on top wall
                window_width = width * 0.6
                window_x = x + width / 2 - window_width / 2
                window_y = y

                svg.append(
                    f'<rect x="{window_x}" y="{window_y}" width="{window_width}" '
                    f'height="8" fill="{self.colors["window"]}" '
                    f'stroke="#2980B9" stroke-width="1" opacity="0.6"/>'
                )

                # Window panes
                for i in range(1, 3):
                    pane_x = window_x + (window_width / 3) * i
                    svg.append(
                        f'<line x1="{pane_x}" y1="{window_y}" x2="{pane_x}" y2="{window_y + 8}" '
                        f'stroke="#FFFFFF" stroke-width="1"/>'
                    )

    def _add_dimensions(self, svg: List[str], rooms: List[Dict], plot_width: float, plot_depth: float):
        """Add dimension lines"""
        # Plot dimensions
        svg.append(
            f'<line x1="10" y1="30" x2="{plot_width * self.scale - 10}" y2="30" '
            f'stroke="{self.colors["dimension"]}" stroke-width="1"/>'
        )
        svg.append(
            f'<text x="{plot_width * self.scale / 2}" y="25" text-anchor="middle" '
            f'font-family="Arial" font-size="12" font-weight="bold" '
            f'fill="{self.colors["dimension"]}">{plot_width:.1f}m</text>'
        )

        svg.append(
            f'<line x1="{plot_width * self.scale - 30}" y1="40" '
            f'x2="{plot_width * self.scale - 30}" y2="{plot_depth * self.scale - 10}" '
            f'stroke="{self.colors["dimension"]}" stroke-width="1"/>'
        )
        svg.append(
            f'<text x="{plot_width * self.scale - 20}" y="{plot_depth * self.scale / 2}" '
            f'text-anchor="middle" writing-mode="tb" '
            f'font-family="Arial" font-size="12" font-weight="bold" '
            f'fill="{self.colors["dimension"]}">{plot_depth:.1f}m</text>'
        )

    def _add_title_scale(self, svg: List[str], svg_width: float):
        """Add title and scale bar"""
        svg.append(
            f'<text x="20" y="25" font-family="Arial, sans-serif" '
            f'font-size="16" font-weight="bold" fill="#2C3E50">'
            f'ARCHITECTURAL FLOOR PLAN</text>'
        )

        svg.append(
            f'<text x="{svg_width - 100}" y="25" font-family="Arial, sans-serif" '
            f'font-size="12" fill="#7F8C8D">SCALE: 1:{int(100 / self.scale)}</text>'
        )

        # Scale bar
        scale_x = svg_width - 150
        scale_y = 40

        # 5 meter scale bar
        svg.append(
            f'<rect x="{scale_x}" y="{scale_y}" width="{5 * self.scale}" height="4" '
            f'fill="#2C3E50"/>'
        )

        for i in range(6):
            tick_x = scale_x + i * self.scale
            svg.append(
                f'<line x1="{tick_x}" y1="{scale_y}" x2="{tick_x}" y2="{scale_y + 8}" '
                f'stroke="#2C3E50" stroke-width="1"/>'
            )

            if i % 5 == 0:
                svg.append(
                    f'<text x="{tick_x}" y="{scale_y + 20}" text-anchor="middle" '
                    f'font-family="Arial" font-size="10" fill="#2C3E50">{i}m</text>'
                )

    def _add_room_list(self, svg: List[str], rooms: List[Dict], svg_width: float, svg_height: float):
        """Add room list/legend"""
        legend_x = svg_width - 220
        legend_y = svg_height - 180

        # Legend background
        svg.append(
            f'<rect x="{legend_x - 10}" y="{legend_y - 30}" width="200" height="200" '
            f'fill="#F8F9FA" stroke="#BDC3C7" stroke-width="1" rx="5" '
            f'style="filter: drop-shadow(2px 2px 3px rgba(0,0,0,0.1))"/>'
        )

        svg.append(
            f'<text x="{legend_x}" y="{legend_y}" font-family="Arial, sans-serif" '
            f'font-size="14" font-weight="bold" fill="#2C3E50">ROOM LIST:</text>'
        )

        # Sort rooms by area
        sorted_rooms = sorted(rooms, key=lambda r: r["area_sqm"], reverse=True)

        # Display first 8 rooms
        for i, room in enumerate(sorted_rooms[:8]):
            y_pos = legend_y + 30 + i * 22

            # Color box
            svg.append(
                f'<rect x="{legend_x}" y="{y_pos - 8}" width="12" height="12" '
                f'fill="{room["color"]}" stroke="#2C3E50" stroke-width="0.5"/>'
            )

            # Room name and area
            text = f'{room["name"]}: {room["area_sqm"]:.1f}m²'
            svg.append(
                f'<text x="{legend_x + 20}" y="{y_pos}" font-family="Arial, sans-serif" '
                f'font-size="11" fill="#2C3E50">{text}</text>'
            )