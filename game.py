from settings import *
from ball import Ball
from rect import Rect
from player import Player
# pong environment
class Game:
	def __init__(self):
		# setting up the playground
		self.ball = Ball(WINDOW_WIDTH/2, WINDOW_HEIGHT/2)
		self.walls = [
			Rect(0, 0, WINDOW_WIDTH, WALL_THICKNESS),
			Rect(0, WINDOW_HEIGHT-WALL_THICKNESS, WINDOW_WIDTH, WALL_THICKNESS)
		]
		self.players = [Player(50), Player(WINDOW_WIDTH - 70)]


	def update(self):
		dt = get_frame_time()
		self.handle_collision(self.ball, self.players)
		self.ball.update(dt)
		for player in self.players:
			player.update(dt)

	def draw(self):
		for wall in self.walls:
			wall.draw()
		for player in self.players:
			player.draw()
		self.ball.draw()

	def handle_collision(self, ball, players):
		# left player collision
		# sometimes the ball can go through the paddle if the ball is moving too fast, so we need to check if the ball is within the paddle's x range and y range
		
		if ball.pos.x - ball.radius <= players[0].pos.x + players[0].width and ball.pos.x - ball.radius >= players[0].pos.x:
			if ball.pos.y + ball.radius >= players[0].pos.y and ball.pos.y - ball.radius <= players[0].pos.y + players[0].height:
				ball.vel.x *= -1
				ball.pos.x = players[0].pos.x + players[0].width + ball.radius
				# change y velocity based on where the ball hit the paddle
				hit_pos = (ball.pos.y - players[0].pos.y) / players[0].height
				ball.vel.y = (hit_pos - 0.5) * 2 * BALL_YVELOCITY
		# right player collision
		if ball.pos.x + ball.radius >= players[1].pos.x and ball.pos.x + ball.radius <= players[1].pos.x + players[1].width:
			if ball.pos.y + ball.radius >= players[1].pos.y and ball.pos.y - ball.radius <= players[1].pos.y + players[1].height:
				ball.vel.x *= -1
				ball.pos.x = players[1].pos.x - ball.radius
				# change y velocity based on where the ball hit the paddle
				hit_pos = (ball.pos.y - players[1].pos.y) / players[1].height
				ball.vel.y = (hit_pos - 0.5) * 2 * BALL_YVELOCITY