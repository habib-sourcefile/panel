from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from typing import Optional
import json
from datetime import datetime
import uuid

from plan_engine.advanced_allocator import AdvancedRoomAllocator
from plan_engine.advanced_renderer import AdvancedSVGRenderer
from .models import Project, DesignConstraints

router = APIRouter()


@router.get("/projects/advanced", response_class=HTMLResponse)
async def advanced_plan_form(request: Request):
    """Show advanced floor plan generator form"""
    return request.app.state.templates.TemplateResponse(
        "project_advanced.html",
        {"request": request}
    )


@router.post("/projects/generate/advanced", response_class=HTMLResponse)
async def generate_advanced_plan(
        request: Request,
        project_name: str = Form(...),
        location: str = Form(...),
        plot_area: float = Form(...),
        plot_width: Optional[float] = Form(None),
        plot_depth: Optional[float] = Form(None),
        road_direction: str = Form("North"),
        bedroom_count: int = Form(2),
        include_dining: bool = Form(True),
        include_balcony: bool = Form(False),
        style: str = Form("modern")  # modern, traditional, compact
):
    # Calculate plot dimensions if not provided
    if not plot_width or not plot_depth:
        plot_width = plot_area ** 0.5
        plot_depth = plot_width * 0.8  # Typical depth:width ratio

    # Create constraints based on user preferences
    constraints = DesignConstraints()
    if style == "compact":
        constraints.min_room_area = 60
        constraints.max_room_area = 200

    # Create allocator and generate rooms
    allocator = AdvancedRoomAllocator(plot_width, plot_depth, constraints)

    preferences = {
        "bedroom_count": bedroom_count,
        "include_dining": include_dining,
        "include_balcony": include_balcony,
        "style": style
    }

    rooms = allocator.allocate_rooms(preferences)

    # Render SVG
    renderer = AdvancedSVGRenderer(scale=15.0)  # Larger scale for better view
    svg_content = renderer.render(rooms, plot_width, plot_depth)

    # Calculate statistics
    total_built_area = sum(room.area for room in rooms)
    coverage_percentage = (total_built_area / plot_area) * 100

    # Create project object
    project = Project(
        id=str(uuid.uuid4()),
        name=project_name,
        location=location,
        plot_area=plot_area,
        plot_width=plot_width,
        plot_depth=plot_depth,
        road_direction=road_direction,
        rooms=rooms,
        created_at=datetime.now().isoformat(),
        user_id="current_user"  # Replace with actual user ID
    )

    # Save project to database (pseudo-code)
    # await save_project(project)

    return request.app.state.templates.TemplateResponse(
        "plan_result.html",
        {
            "request": request,
            "project": project,
            "svg": svg_content,
            "statistics": {
                "total_built_area": round(total_built_area, 2),
                "coverage_percentage": round(coverage_percentage, 2),
                "room_count": len(rooms),
                "plot_dimensions": f"{plot_width:.1f}' × {plot_depth:.1f}'"
            }
        }
    )


@router.get("/projects/{project_id}/export")
async def export_project(project_id: str, format: str = "svg"):
    """Export project in different formats"""
    # Fetch project from database
    # project = await get_project(project_id)

    if format == "json":
        # Export as JSON for further processing
        return JSONResponse(content=project.dict())
    elif format == "dwg":
        # Export as DWG (would need additional library)
        pass

    return {"message": "Export feature coming soon"}


@router.get("/api/validate-design")
async def validate_design_api(
        plot_width: float,
        plot_depth: float,
        room_count: int
):
    """API endpoint for design validation"""
    constraints = DesignConstraints()

    # Calculate if design is feasible
    total_required_area = constraints.min_room_area * room_count
    total_area = plot_width * plot_depth

    feasibility = total_required_area <= total_area * 0.7  # 70% coverage max

    return {
        "feasible": feasibility,
        "message": "Design is feasible" if feasibility else "Plot too small for required rooms",
        "max_rooms_possible": int((total_area * 0.7) / constraints.min_room_area),
        "recommended_area": total_required_area * 1.2
    }