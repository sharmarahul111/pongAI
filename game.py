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
		for player in players:
			if (
				(ball.pos.x + ball.radius >= player.pos.x) and
				(ball.pos.x - ball.radius <= player.pos.x + player.width) and
				(ball.pos.y + ball.radius >= player.pos.y) and
				(ball.pos.y - ball.radius <= player.pos.y + player.height)
			):
				ball.vel.x *= -1