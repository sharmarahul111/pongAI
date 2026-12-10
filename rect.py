from settings import *
from vector import Vector
class Rect:
    def __init__(self, x, y, width, height):
        self.pos = Vector(x, y)
        self.width = width
        self.height = height
        
    def draw(self):
        draw_rectangle(int(self.pos.x), int(self.pos.y), self.width, self.height, WHITE)