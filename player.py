from settings import *
from rect import Rect
from vector import Vector

class Player(Rect):
	def __init__(self, x):
		super().__init__(x, WINDOW_HEIGHT/2, 20, 100)
		self.vel = Vector(0, 0)
		self.score = 0
		self.keys = [0,0] # up/down

	def control(self):
		if is_key_down(KEY_UP):
			self.keys[0] = 1
		else:
			self.keys[0] = 0

		if is_key_down(KEY_DOWN):
			self.keys[1] = 1
		else:
			self.keys[1] = 0


	def update(self, dt):
		self.control() # get controls
		self.vel.y = (self.keys[1] - self.keys[0]) * 400 *dt
		self.pos += self.vel
