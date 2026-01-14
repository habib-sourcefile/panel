# plan_engine/scaled_allocator.py

from plan_engine.room_program import ROOM_PROGRAM

class ScaledRectangleAllocator:
    def __init__(self, plot_width_ft, plot_depth_ft, requirements):
        self.plot_width = plot_width_ft
        self.plot_depth = plot_depth_ft
        self.requirements = requirements

        self.buildable_width = plot_width_ft - 2   # 1 ft setback both side
        self.buildable_depth = plot_depth_ft - 2

    def allocate(self):
        rooms = []

        # Step-1: total required area
        total_required_area = 0
        room_list = []

        for room_type, count in self.requirements.items():
            if room_type not in ROOM_PROGRAM:
                continue
            for i in range(count):
                room_list.append(room_type)
                total_required_area += ROOM_PROGRAM[room_type]["min_area"]

        available_area = self.buildable_width * self.buildable_depth
        scale = available_area / total_required_area

        # Step-2: Zoning (Front → Back)
        cursor_y = self.buildable_depth

        for room_type in sorted(room_list, key=lambda r: ROOM_PROGRAM[r]["priority"]):
            base_area = ROOM_PROGRAM[room_type]["min_area"]
            actual_area = round(base_area * scale, 1)

            room_depth = actual_area / self.buildable_width

            rooms.append({
                "name": room_type,
                "x": 1,
                "y": round(cursor_y - room_depth, 1),
                "w": round(self.buildable_width, 1),
                "h": round(room_depth, 1),
                "area": actual_area
            })

            cursor_y -= room_depth

        return rooms
