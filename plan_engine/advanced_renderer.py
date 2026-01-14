# plan_engine/advanced_renderer.py

def render_advanced_svg(rooms: List[Dict], plot_width: float, plot_depth: float, scale: float = 10.0) -> str:
    """
    Render rooms to SVG with advanced features
    """
    svg_width = plot_width * scale
    svg_height = plot_depth * scale

    svg_parts = [
        f'<svg width="{svg_width}" height="{svg_height}" xmlns="http://www.w3.org/2000/svg">',
        # Background
        f'<rect width="{svg_width}" height="{svg_height}" fill="#f8f9fa" stroke="#333" stroke-width="2"/>',

        # Plot dimensions label
        f'<text x="10" y="20" font-family="Arial" font-size="12" fill="#333">'
        f'Plot: {plot_width:.1f}\' × {plot_depth:.1f}\'</text>'
    ]

    # Draw each room
    for room in rooms:
        x = room["x"] * scale
        y = room["y"] * scale
        width = room["width"] * scale
        height = room["height"] * scale

        # Room rectangle
        svg_parts.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'fill="{room["color"]}" stroke="#333" stroke-width="1.5"/>'
        )

        # Room label
        center_x = x + width / 2
        center_y = y + height / 2

        svg_parts.append(
            f'<text x="{center_x}" y="{center_y - 5}" '
            f'text-anchor="middle" font-family="Arial" font-size="10" font-weight="bold" fill="#000">'
            f'{room["name"]}</text>'
        )

        # Room area
        svg_parts.append(
            f'<text x="{center_x}" y="{center_y + 10}" '
            f'text-anchor="middle" font-family="Arial" font-size="9" fill="#444">'
            f'{room["area"]} sqft</text>'
        )

        # Room dimensions (small text)
        svg_parts.append(
            f'<text x="{x + 5}" y="{y + height - 5}" '
            f'font-family="Arial" font-size="7" fill="#666">'
            f'{room["width"]:.1f}×{room["height"]:.1f}</text>'
        )

    # Add grid for measurement
    grid_size = 10 * scale  # 10 feet grid
    for grid_x in range(int(grid_size), int(svg_width), int(grid_size)):
        svg_parts.append(
            f'<line x1="{grid_x}" y1="0" x2="{grid_x}" y2="{svg_height}" '
            f'stroke="#ddd" stroke-width="0.5" stroke-dasharray="5,5"/>'
        )
        # Grid labels
        svg_parts.append(
            f'<text x="{grid_x - 5}" y="15" font-family="Arial" font-size="8" fill="#888">'
            f'{grid_x / scale:.0f}</text>'
        )

    for grid_y in range(int(grid_size), int(svg_height), int(grid_size)):
        svg_parts.append(
            f'<line x1="0" y1="{grid_y}" x2="{svg_width}" y2="{grid_y}" '
            f'stroke="#ddd" stroke-width="0.5" stroke-dasharray="5,5"/>'
        )

    # Total area calculation
    total_built_area = sum(room["area"] for room in rooms)
    coverage = (total_built_area / (plot_width * plot_depth)) * 100

    svg_parts.append(
        f'<text x="10" y="{svg_height - 10}" font-family="Arial" font-size="10" fill="#333">'
        f'Total Built-up: {total_built_area:.0f} sqft ({coverage:.1f}% coverage)</text>'
    )

    svg_parts.append('</svg>')
    return '\n'.join(svg_parts)