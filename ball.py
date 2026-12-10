from settings import *
from vector import Vector
class Ball:
	def __init__(self, x, y):
		self.pos = Vector(x, y)
		self.vel = Vector(BALL_XVELOCITY, BALL_YVELOCITY)
		self.radius = 18
		self.color = RED
		self.border = .05

	def update(self, dt):
		# bounded by the walls and wall thickness
		if self.pos.y - self.radius <= WALL_THICKNESS or self.pos.y + self.radius >= WINDOW_HEIGHT - WALL_THICKNESS:
			self.vel.y *= -1
		if self.pos.x - self.radius <= WALL_THICKNESS or self.pos.x + self.radius >= WINDOW_WIDTH - WALL_THICKNESS:
			# scoring logic can be added here
			self.vel.x *= -1
		self.pos += self.vel * dt
	def draw(self):
		draw_circle(int(self.pos.x), int(self.pos.y), self.radius, BLACK)
		draw_circle(int(self.pos.x), int(self.pos.y), self.radius*(1-self.border), self.color)
		