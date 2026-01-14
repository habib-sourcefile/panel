# projects/architectural_routes.py - FINAL EXACT VERSION

from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse

router = APIRouter()

# সরাসরি Exact allocator import করো
from plan_engine.exact_pinoy_allocator import ExactPinoyAllocator, ExactPinoyRenderer

# Use exact versions
ArchitecturalAllocator = ExactPinoyAllocator
ArchitecturalRenderer = ExactPinoyRenderer


@router.get("/projects/architectural", response_class=HTMLResponse)
def architectural_design(request: Request):
    return request.app.state.templates.TemplateResponse(
        "architectural_design.html",
        {"request": request}
    )


@router.post("/projects/architectural/generate", response_class=HTMLResponse)
def generate_architectural_plan(
        request: Request,
        project_name: str = Form(...),
        plot_width: float = Form(10.0),  # Default 10.0 meters (ছবির মতো)
        plot_depth: float = Form(12.0),
        bedrooms: int = Form(3),
        bathrooms: int = Form(2),
        has_garage: bool = Form(True),
        has_dirty_kitchen: bool = Form(True),
        has_porch: bool = Form(True)
):
    requirements = {
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "has_garage": has_garage,
        "has_dirty_kitchen": has_dirty_kitchen,
        "has_porch": has_porch,
        "has_staircase": False,
        "has_family_room": False,
        "has_study": False,
        "style": "modern"
    }

    # Create exact plan
    allocator = ArchitecturalAllocator(plot_width, plot_depth)
    rooms = allocator.allocate_floor_plan(requirements)

    # Render exact plan
    renderer = ArchitecturalRenderer(scale=100.0)
    svg = renderer.render(rooms, plot_width, plot_depth)

    # Calculate stats
    total_area = sum(r.get("area_sqm", 0) for r in rooms)
    plot_area = plot_width * plot_depth
    coverage = (total_area / plot_area * 100) if plot_area > 0 else 0

    # Room counts
    room_counts = {}
    for room in rooms:
        name = room.get("name", "Unknown")
        room_type = name.split()[0] if ' ' in name else name
        room_counts[room_type] = room_counts.get(room_type, 0) + 1

    return request.app.state.templates.TemplateResponse(
        "architectural_result.html",
        {
            "request": request,
            "project": project_name,
            "plot_width": plot_width,
            "plot_depth": plot_depth,
            "rooms": rooms,
            "svg": svg,
            "statistics": {
                "total_area": round(total_area, 2),
                "plot_area": round(plot_area, 2),
                "coverage_percentage": round(coverage, 1),
                "room_count": len(rooms),
                "room_counts": room_counts
            },
            "requirements": requirements
        }
    )