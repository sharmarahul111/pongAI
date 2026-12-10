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
			self.pos.y = max(self.pos.y, WALL_THICKNESS + self.radius)
			self.pos.y = min(self.pos.y, WINDOW_HEIGHT - WALL_THICKNESS - self.radius)
			self.vel.y *= -1
		if self.pos.x - self.radius <= 0 or self.pos.x + self.radius >= WINDOW_WIDTH:
			# scoring logic can be added here
			self.pos.x = max(self.pos.x, self.radius)
			self.pos.x = min(self.pos.x, WINDOW_WIDTH - self.radius)
			self.vel.x *= -1
			pass
		self.pos += self.vel * dt
	def draw(self):
		draw_circle(int(self.pos.x), int(self.pos.y), self.radius, BLACK)
		draw_circle(int(self.pos.x), int(self.pos.y), self.radius*(1-self.border), self.color)
		