class SmartAllocator:
    def __init__(self, width, depth):
        self.width = width
        self.depth = depth

    def generate_layout(self):
        rooms = []
        # সাধারণত ডিজাইন হয়: সামনে (নিচে) লিভিং/বারান্দা, পেছনে বেডরুম

        # ১. Porch/Entrance (নিচে ডানে)
        rooms.append({'name': 'PORCH', 'x': self.width - 6, 'y': self.depth - 4, 'w': 6, 'h': 4})

        # ২. Living Area (সামনে)
        living_w = self.width * 0.6
        rooms.append({'name': 'LIVING', 'x': 0.5, 'y': self.depth - 12, 'w': living_w, 'h': 11})

        # ৩. Bedrooms (পেছনের সারিতে)
        bed_w = (self.width - 1.5) / 2
        rooms.append({'name': 'BEDROOM 1', 'x': 0.5, 'y': 0.5, 'w': bed_w, 'h': 10})
        rooms.append({'name': 'BEDROOM 2', 'x': bed_w + 1, 'y': 0.5, 'w': bed_w, 'h': 10})

        # ৪. Kitchen & Dining (মাঝখানে)
        rooms.append({'name': 'KITCHEN', 'x': self.width - 7, 'y': 11, 'w': 6.5, 'h': 8})
        rooms.append({'name': 'DINING', 'x': 0.5, 'y': 11, 'w': self.width - 8, 'h': 8})

        # ৫. Toilet & Bath (বেডরুমের পাশে)
        rooms.append({'name': 'T&B', 'x': bed_w - 2, 'y': 4, 'w': 4, 'h': 6})

        return rooms