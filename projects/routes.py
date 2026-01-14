# projects/routes.py - শুধু নতুন রাউটস যোগ করুন

from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from plan_engine.scaled_allocator import ScaledRectangleAllocator

from plan_engine.svg_renderer import render_svg

# নতুন ইম্পোর্ট - Advanced Version
from plan_engine.advanced_allocator import AdvancedRoomAllocator
from plan_engine.advanced_renderer import render_advanced_svg

# নতুন ইম্পোর্ট - Professional Version
from plan_engine.smart_allocator import SmartRoomAllocator
from plan_engine.simple_professional_renderer import SimpleProfessionalRenderer

router = APIRouter()

# ==================== আপনার বর্তমান রাউটস ====================
@router.get("/projects/new", response_class=HTMLResponse)
def new_project(request: Request):
    return request.app.state.templates.TemplateResponse(
        "project_new.html",
        {"request": request}
    )

@router.post("/projects/plan/generate", response_class=HTMLResponse)
def generate_plan(
    request: Request,
    project_name: str = Form(...),
    location: str = Form(...),
    plot_area: float = Form(...),
    road_direction: str = Form(...)
):
    plot_width = plot_area ** 0.5
    plot_depth = plot_width

    rooms = allocate_rooms(plot_width, plot_depth)
    svg = render_svg(rooms, plot_width, plot_depth)

    return request.app.state.templates.TemplateResponse(
        "project_plan.html",
        {
            "request": request,
            "project": project_name,
            "svg": svg
        }
    )

# ==================== নতুন এডভান্সড রাউটস ====================
@router.get("/projects/advanced", response_class=HTMLResponse)
def advanced_project(request: Request):
    """Advanced ফ্লোর প্ল্যান ফর্ম"""
    return request.app.state.templates.TemplateResponse(
        "project_advanced.html",
        {"request": request}
    )

@router.post("/projects/advanced/generate", response_class=HTMLResponse)
def generate_advanced_plan(
    request: Request,
    project_name: str = Form(...),
    location: str = Form(...),
    plot_area: float = Form(...),
    plot_width: float = Form(None),
    plot_depth: float = Form(None),
    bedroom_count: int = Form(2),
    style: str = Form("modern"),
    include_dining: bool = Form(True),
    include_balcony: bool = Form(False)
):
    """Advanced ফ্লোর প্ল্যান জেনারেট"""
    if not plot_width or not plot_depth:
        plot_width = plot_area ** 0.5
        plot_depth = plot_width * 0.8

    allocator = AdvancedRoomAllocator(plot_width, plot_depth)
    rooms = allocator.allocate_rooms(bedroom_count, style)

    svg = render_advanced_svg(rooms, plot_width, plot_depth, scale=12.0)

    total_built_area = sum(room["area"] for room in rooms)
    total_plot_area = plot_width * plot_depth
    coverage_percentage = (total_built_area / total_plot_area) * 100

    return request.app.state.templates.TemplateResponse(
        "project_advanced_result.html",
        {
            "request": request,
            "project": project_name,
            "location": location,
            "plot_width": plot_width,
            "plot_depth": plot_depth,
            "plot_area": total_plot_area,
            "rooms": rooms,
            "svg": svg,
            "statistics": {
                "total_built_area": round(total_built_area, 2),
                "coverage_percentage": round(coverage_percentage, 2),
                "room_count": len(rooms)
            }
        }
    )

# ==================== নতুন প্রফেশনাল রাউটস ====================
@router.get("/projects/professional", response_class=HTMLResponse)
def professional_project(request: Request):
    """Professional ফ্লোর প্ল্যান ফর্ম"""
    return request.app.state.templates.TemplateResponse(
        "project_professional.html",
        {"request": request}
    )

@router.post("/projects/professional/generate", response_class=HTMLResponse)
def generate_professional_plan(
    request: Request,
    project_name: str = Form(...),
    plot_area: float = Form(...),
    plot_width: float = Form(None),
    plot_depth: float = Form(None),
    bedroom_count: int = Form(2),
    include_dining: bool = Form(True),
    include_kitchen: bool = Form(True)
):
    """Professional ফ্লোর প্ল্যান জেনারেট"""
    # Calculate dimensions
    if not plot_width or not plot_depth:
        plot_width = plot_area ** 0.5
        plot_depth = plot_width * 0.75

    # Create smart floor plan - NOW USING SmartRoomAllocator
    allocator = SmartRoomAllocator(plot_width, plot_depth)
    rooms = allocator.allocate_rooms(bedroom_count)
    corridors = allocator.get_circulation_space(rooms)

    # Render professional SVG - NOW USING SimpleProfessionalRenderer
    renderer = SimpleProfessionalRenderer(scale=15.0)
    svg = renderer.render(rooms, corridors, plot_width, plot_depth)

    # Calculate statistics
    total_built_area = sum(room["area"] for room in rooms)
    total_circulation = sum(corridor.get("area", 0) for corridor in corridors)
    total_plot_area = plot_width * plot_depth
    coverage = ((total_built_area + total_circulation) / total_plot_area) * 100

    return request.app.state.templates.TemplateResponse(
        "project_professional_result.html",
        {
            "request": request,
            "project": project_name,
            "plot_width": round(plot_width, 2),
            "plot_depth": round(plot_depth, 2),
            "rooms": rooms,
            "corridors": corridors,
            "svg": svg,
            "statistics": {
                "total_built_area": round(total_built_area, 1),
                "circulation_area": round(total_circulation, 1),
                "total_area": round(total_built_area + total_circulation, 1),
                "coverage_percentage": round(coverage, 1),
                "room_count": len(rooms)
            }
        }
    )

@router.get("/projects/export/svg")
def export_to_svg(request: Request):
    """Export floor plan to SVG"""
    return {
        "message": "SVG export coming soon. Use browser's 'Save Image As' on the plan.",
        "instructions": "Right-click on floor plan → Save Image As..."
    }

# ==================== আপনার বর্তমান allocate_rooms ফাংশন ====================
def allocate_rooms(plot_width, plot_depth):
    """
    আপনার বর্তমান allocate_rooms ফাংশন
    """
    WALL = 0.42
    GAP = 0.5

    rooms = []

    # Living Room
    living_width = plot_width * 0.5
    living_height = plot_depth * 0.35

    living = {
        "name": "Living Room",
        "x": WALL,
        "y": WALL,
        "width": living_width - WALL,
        "height": living_height - WALL,
        "color": "#d1d5db"
    }
    rooms.append(living)

    # Bedroom
    bedroom_width = plot_width - living_width - WALL * 2
    bedroom_height = living_height - WALL

    bedroom = {
        "name": "Bedroom",
        "x": living["x"] + living["width"] + WALL,
        "y": WALL,
        "width": bedroom_width,
        "height": bedroom_height,
        "color": "#fde9bd"
    }
    rooms.append(bedroom)

    # Toilet
    toilet_width = bedroom_width * 0.6
    toilet_height = plot_depth - bedroom_height - WALL * 2

    toilet = {
        "name": "Toilet",
        "x": bedroom["x"],
        "y": bedroom["y"] + bedroom["height"] + WALL,
        "width": toilet_width,
        "height": toilet_height,
        "color": "#ffffff"
    }
    rooms.append(toilet)

    return rooms