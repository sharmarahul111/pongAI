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
		self.network = Network(8, 8, 1)
		self.score = 0
	
	def control(self, ball):
		if self.pos.x < WINDOW_WIDTH / 2:
			paddle_x = self.pos.x + self.width + ball.radius
		else:
			paddle_x = self.pos.x - ball.radius

		playfield_top = WALL_THICKNESS + ball.radius
		playfield_bottom = WINDOW_HEIGHT - WALL_THICKNESS - ball.radius
		playfield_height = playfield_bottom - playfield_top
		paddle_center = self.pos.y + self.height / 2
		paddle_min_center = WALL_THICKNESS + self.height / 2
		paddle_max_center = WINDOW_HEIGHT - WALL_THICKNESS - self.height / 2
		time_to_paddle = (paddle_x - ball.pos.x) / ball.vel.x
		max_flight_time = WINDOW_WIDTH / abs(BALL_XVELOCITY)

		inputs = np.array([
			abs(paddle_x - ball.pos.x) / WINDOW_WIDTH,
			2 * (ball.pos.y - playfield_top) / playfield_height - 1,
			2 * (paddle_center - paddle_min_center) / (paddle_max_center - paddle_min_center) - 1,
			np.clip(time_to_paddle / max_flight_time, -1, 1),
			ball.vel.x / BALL_XVELOCITY,
			ball.vel.y / BALL_YVELOCITY,
			(ball.pos.y - playfield_top) / playfield_height,
			(playfield_bottom - ball.pos.y) / playfield_height,
		])
		return self.network.forward(inputs)[0]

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
