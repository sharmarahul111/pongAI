import numpy as np
from network import Network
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


	def update(self, ball, dt):
		self.control() # get controls
		self.vel.y = (self.keys[1] - self.keys[0]) * 600 *dt
		self.pos += self.vel
		if self.pos.y <= WALL_THICKNESS:
			self.pos.y = WALL_THICKNESS
		if self.pos.y + self.height >= WINDOW_HEIGHT - WALL_THICKNESS:
			self.pos.y = WINDOW_HEIGHT - WALL_THICKNESS - self.height

class AIPlayer(Player):
	def __init__(self, x):
		super().__init__(x)
		self.network = Network(4, 4, 1)
		self.score = 0
	
	def control(self, ball):
		direction = self.network.forward(np.array([
			abs(ball.pos.x - (self.pos.x + self.width/2)) / WINDOW_WIDTH,
			(ball.pos.y - (self.pos.y + self.height/2)) / (WINDOW_HEIGHT/2),
			ball.vel.x / BALL_XVELOCITY,
			ball.vel.y / BALL_YVELOCITY
		]))[0]
		return direction

	def update(self, ball, dt):
		deltav = min(1,self.control(ball)) # get control
		self.vel = Vector(0, deltav * 500 * dt)
		self.pos += self.vel
		if self.pos.y <= WALL_THICKNESS:
			self.pos.y = WALL_THICKNESS
		if self.pos.y + self.height >= WINDOW_HEIGHT - WALL_THICKNESS:
			self.pos.y = WINDOW_HEIGHT - WALL_THICKNESS - self.height

	def mutate(self, copies, diversity):
		agents = []
		for i in range(copies):
			agent = AIPlayer(0)
			agent.network = self.network.mutate(diversity)
			agents.append(agent)
		return agents
