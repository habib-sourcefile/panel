from pydantic import BaseModel
from typing import List, Optional, Dict

class Room(BaseModel):
    name: str
    x: float
    y: float
    width: float
    height: float
    color: str
    area: float
    doors: List[Dict] = []
    windows: List[Dict] = []

class Project(BaseModel):
    id: str
    name: str
    location: str
    plot_area: float
    plot_width: float
    plot_depth: float
    road_direction: str
    rooms: List[Room]
    created_at: str
    user_id: str

class DesignConstraints(BaseModel):
    min_room_area: float = 80  # sqft
    max_room_area: float = 300  # sqft
    aspect_ratio_range: tuple = (0.5, 2.0)
    required_rooms: List[str] = ["Living Room", "Bedroom", "Kitchen", "Toilet"]
    optional_rooms: List[str] = ["Dining Room", "Study Room", "Balcony"]