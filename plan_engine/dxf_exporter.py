# plan_engine/dxf_exporter.py

from typing import List, Dict
import ezdxf


class DXFExporter:
    def __init__(self):
        self.dwg = ezdxf.new('R2010')
        self.msp = self.dwg.modelspace()

    def export(self, rooms: List[Dict], plot_width: float, plot_depth: float,
               filename: str = "floor_plan.dxf"):
        """Export floor plan to DXF file"""

        # Set units to feet
        self.dwg.header['$INSUNITS'] = 2  # 2 = Feet

        # Draw plot boundary
        self._draw_rectangle(0, 0, plot_width, plot_depth, "PLOT_BOUNDARY")

        # Draw walls
        for room in rooms:
            self._draw_room(room)

            # Draw doors and windows
            self._draw_doors_windows(room)

        # Add dimensions
        self._add_dimensions(plot_width, plot_depth)

        # Add text labels
        self._add_labels(rooms)

        # Save file
        self.dwg.saveas(filename)
        return filename

    def _draw_rectangle(self, x: float, y: float, width: float, height: float, layer: str):
        """Draw a rectangle"""
        points = [
            (x, y),
            (x + width, y),
            (x + width, y + height),
            (x, y + height),
            (x, y)
        ]
        self.msp.add_lwpolyline(points, dxfattribs={'layer': layer})

    def _draw_room(self, room: Dict):
        """Draw room walls"""
        layer_name = f"ROOM_{room['name'].replace(' ', '_')}"
        self._draw_rectangle(
            room["x"], room["y"], room["width"], room["height"], layer_name
        )

        # Add room name as text
        self.msp.add_text(
            room["name"],
            dxfattribs={
                'layer': "TEXT",
                'height': 1.0,
                'insert': (room["x"] + room["width"] / 2, room["y"] + room["height"] / 2)
            }
        )

    def _draw_doors_windows(self, room: Dict):
        """Draw doors and windows in DXF"""
        for door in room.get("doors", []):
            if door.get("position") == "bottom":
                door_x = room["x"] + room["width"] / 2 - door.get("width", 2.5) / 2
                door_y = room["y"] + room["height"]

                # Door rectangle
                self._draw_rectangle(
                    door_x, door_y - 0.2, door.get("width", 2.5), 0.2, "DOORS"
                )

                # Door swing arc
                self.msp.add_arc(
                    center=(door_x + door.get("width", 2.5), door_y),
                    radius=door.get("width", 2.5),
                    start_angle=0,
                    end_angle=90,
                    dxfattribs={'layer': "DOORS"}
                )

    def _add_dimensions(self, plot_width: float, plot_depth: float):
        """Add dimensions to DXF"""
        # Horizontal dimension
        self.msp.add_linear_dim(
            p1=(0, -5),
            p2=(plot_width, -5),
            dimstyle="Standard"
        ).render()

        # Vertical dimension
        self.msp.add_linear_dim(
            p1=(-5, 0),
            p2=(-5, plot_depth),
            dimstyle="Standard"
        ).render()

    def _add_labels(self, rooms: List[Dict]):
        """Add room labels and areas"""
        for room in rooms:
            # Room area
            self.msp.add_text(
                f"{room['area']} sqft",
                dxfattribs={
                    'layer': "AREA",
                    'height': 0.5,
                    'insert': (room["x"] + room["width"] / 2, room["y"] + room["height"] / 2 + 1)
                }
            )