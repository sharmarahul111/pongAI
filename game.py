import random

from settings import *
from ball import Ball
from rect import Rect
from vector import Vector
# pong environment
class Game:
	def __init__(self):
		# setting up the playground
		self.ball = Ball(WINDOW_WIDTH/2, WINDOW_HEIGHT/2)
		self.walls = [
			Rect(0, 0, WINDOW_WIDTH, WALL_THICKNESS),
			Rect(0, WINDOW_HEIGHT-WALL_THICKNESS, WINDOW_WIDTH, WALL_THICKNESS)
		]
		self.players = [None, None]
		# debugging
		self.predicted_y = None


	def update(self, dt=None):
		if dt is None:
			dt = get_frame_time()
		self.reward_tracking(dt)
		self.handle_collision(self.ball, self.players)
		self.ball.update(dt)
		if self.ball.pos.x - self.ball.radius <= 0:
			self.players[1].score += MISS_SCORE_REWARD
			self.players[0].score -= MISS_SCORE_REWARD
			self.reset_ball(-1)
		elif self.ball.pos.x + self.ball.radius >= WINDOW_WIDTH:
			self.players[0].score += MISS_SCORE_REWARD
			self.players[1].score -= MISS_SCORE_REWARD
			self.reset_ball(1)
		for player in self.players:
			player.update(self.ball, dt)

	def reward_tracking(self, dt):
		ball = self.ball
		min_y = WALL_THICKNESS + ball.radius
		max_y = WINDOW_HEIGHT - WALL_THICKNESS - ball.radius
		bounce_height = max_y - min_y

		for index, player in enumerate(self.players):
			if index == 0:
				if ball.vel.x >= 0:
					continue
				paddle_x = player.pos.x + player.width + ball.radius
			else:
				if ball.vel.x <= 0:
					continue
				paddle_x = player.pos.x - ball.radius

			time_to_paddle = abs(paddle_x - ball.pos.x) / abs(ball.vel.x)
			projected_y = ball.pos.y + ball.vel.y * time_to_paddle
			reflected_y = (projected_y - min_y) % (2 * bounce_height)
			if reflected_y > bounce_height:
				reflected_y = 2 * bounce_height - reflected_y
			predicted_y = min_y + reflected_y
			# debugging
			self.predicted_y = predicted_y

			paddle_center = player.pos.y + player.height / 2
			error = abs(predicted_y - paddle_center)
			accuracy = max(0, 1 - error / (WINDOW_HEIGHT / 2))
			player.score += accuracy * TRACKING_SCORE_RATE * dt

	def draw(self, textures):
		wall_texture = textures["wall"]
		for wall in self.walls:
			for x in range(
				int(wall.pos.x),
				int(wall.pos.x + wall.width),
				wall_texture.width
			):
				draw_texture(wall_texture, x, int(wall.pos.y), WHITE)

		for index, player in enumerate(self.players):
			paddle_key = "paddle_left" if index == 0 else "paddle_right"
			draw_texture(
				textures[paddle_key],
				int(player.pos.x),
				int(player.pos.y),
				WHITE
			)

		ball_texture = textures["ball"]
		draw_texture(
			ball_texture,
			int(self.ball.pos.x - ball_texture.width / 2),
			int(self.ball.pos.y - ball_texture.height / 2),
			WHITE
		)
		# debugging
		# draw a line from 0 to x at height predicted_y
		# if self.predicted_y is not None:
		# 	draw_line(0, int(self.predicted_y), int(WINDOW_WIDTH), int(self.predicted_y), GREEN)

	# def init

	def handle_collision(self, ball, players):
		# left player collision
		if ball.pos.x - ball.radius <= players[0].pos.x + players[0].width and ball.pos.x - ball.radius >= players[0].pos.x:
			if ball.pos.y + ball.radius >= players[0].pos.y and ball.pos.y - ball.radius <= players[0].pos.y + players[0].height:
				ball.vel.x *= -1
				ball.pos.x = players[0].pos.x + players[0].width + ball.radius
				# change y velocity based on where the ball hit the paddle
				hit_pos = (ball.pos.y - players[0].pos.y) / players[0].height
				ball.vel.y = (hit_pos - 0.5) * 2 * BALL_YVELOCITY
				self.players[0].score += HIT_SCORE_REWARD
				
		# right player collision
		if ball.pos.x + ball.radius >= players[1].pos.x and ball.pos.x + ball.radius <= players[1].pos.x + players[1].width:
			if ball.pos.y + ball.radius >= players[1].pos.y and ball.pos.y - ball.radius <= players[1].pos.y + players[1].height:
				ball.vel.x *= -1
				ball.pos.x = players[1].pos.x - ball.radius
				# change y velocity based on where the ball hit the paddle
				hit_pos = (ball.pos.y - players[1].pos.y) / players[1].height
				ball.vel.y = (hit_pos - 0.5) * 2 * BALL_YVELOCITY
				self.players[1].score += HIT_SCORE_REWARD

	def reset_ball(self, horizontal_direction=1):
		self.ball.pos = Vector(WINDOW_WIDTH/2, WINDOW_HEIGHT/2)
		direction = random.choice([-1, 1])
		self.ball.vel = Vector(horizontal_direction * BALL_XVELOCITY*direction, BALL_YVELOCITY*random.uniform(-1, 1))

	def init(self, player1, player2):
		self.players = [player1, player2]
		player1.pos = Vector(20, WINDOW_HEIGHT/2 - player1.height/2)
		player2.pos = Vector(WINDOW_WIDTH - 40, WINDOW_HEIGHT/2 - player2.height/2)
		player1.score = 0
		player2.score = 0
		self.reset_ball()