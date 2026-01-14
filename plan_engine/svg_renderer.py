def render_svg(rooms, plot_width, plot_depth):
    SCALE = 40  # 1 ft = 40 px
    WALL = 0.42 * SCALE

    width_px = plot_width * SCALE
    height_px = plot_depth * SCALE

    svg = f"""
    <svg width="{width_px}" height="{height_px}"
         viewBox="0 0 {width_px} {height_px}"
         xmlns="http://www.w3.org/2000/svg">

    <!-- Plot Boundary -->
    <rect x="0" y="0" width="{width_px}" height="{height_px}"
          fill="none" stroke="black" stroke-width="4"/>
    """

    for r in rooms:
        x = r["x"] * SCALE
        y = height_px - (r["y"] + r["height"]) * SCALE
        w = r["width"] * SCALE
        h = r["height"] * SCALE

        svg += f"""
        <rect x="{x}" y="{y}" width="{w}" height="{h}"
              fill="{r['color']}"
              stroke="black" stroke-width="2"/>
        <text x="{x + w/2}" y="{y + h/2}"
              font-size="20"
              text-anchor="middle"
              dominant-baseline="middle">
              {r['name']}
        </text>
        """

    svg += "</svg>"
    return svg
