import math


class ArchitecturalRenderer:
    def __init__(self, scale=25.0):
        self.scale = scale
        self.wall_thick = 0.5  # ৬ ইঞ্চি দেয়াল (ফিটে)

    def _to_px(self, val):
        return val * self.scale

    def draw_door(self, x, y, size, style="bottom-right"):
        s = self._to_px(size)
        px, py = self._to_px(x), self._to_px(y)
        # দরজার আর্ক (Arc) আঁকার কোড
        return f'<path d="M {px} {py} A {s} {s} 0 0 1 {px + s} {py + s}" fill="none" stroke="#555" stroke-width="1.5"/>' \
               f'<line x1="{px}" y1="{py}" x2="{px}" y2="{py + s}" stroke="#555" stroke-width="2"/>'

    def draw_window(self, x, y, w, h, orientation="horizontal"):
        px, py, pw, ph = self._to_px(x), self._to_px(y), self._to_px(w), self._to_px(h)
        if orientation == "horizontal":
            return f'<rect x="{px}" y="{py - 2}" width="{pw}" height="4" fill="white" stroke="#3498db" stroke-width="1"/>'
        else:
            return f'<rect x="{px - 2}" y="{py}" width="4" height="{ph}" fill="white" stroke="#3498db" stroke-width="1"/>'

    def render(self, rooms, plot_w, plot_h):
        svg_w, svg_h = self._to_px(plot_w), self._to_px(plot_h)

        svg = [
            f'<svg width="{svg_w}" height="{svg_h}" viewBox="0 0 {svg_w} {svg_h}" xmlns="http://www.w3.org/2000/svg" style="background:#fff; border: 2px solid #333;">']

        # গ্রিড (ঐচ্ছিক)
        svg.append(
            f'<defs><pattern id="grid" width="{self.scale}" height="{self.scale}" patternUnits="userSpaceOnUse"><path d="M {self.scale} 0 L 0 0 0 {self.scale}" fill="none" stroke="#f0f0f0" stroke-width="0.5"/></pattern></defs>')
        svg.append('<rect width="100%" height="100%" fill="url(#grid)" />')

        for r in rooms:
            x, y, w, h = r['x'], r['y'], r['w'], r['h']
            px, py, pw, ph = self._to_px(x), self._to_px(y), self._to_px(w), self._to_px(h)

            # দেয়াল আঁকা (Outer Thick Wall)
            svg.append(
                f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="#000" stroke-width="4" />')

            # রুমের নাম এবং মাপ (e.g. 12.0 x 10.0)
            mid_x, mid_y = px + pw / 2, py + ph / 2
            svg.append(
                f'<text x="{mid_x}" y="{mid_y}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="14" fill="#333">{r["name"]}</text>')
            svg.append(
                f'<text x="{mid_x}" y="{mid_y + 15}" text-anchor="middle" font-family="Arial" font-size="10" fill="#666">{w}\' × {h}\'</text>')

            # জানালার সিম্বল যোগ করা (বাইরের দেয়ালের দিকে)
            if x == 0:  # Left wall
                svg.append(self.draw_window(x, y + h / 3, 0.2, h / 3, "vertical"))
            if x + w >= plot_w - 1:  # Right wall
                svg.append(self.draw_window(x + w, y + h / 3, 0.2, h / 3, "vertical"))

        svg.append('</svg>')
        return "".join(svg)