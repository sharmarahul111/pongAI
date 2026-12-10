from settings import *
from game import Game

init_window(WINDOW_WIDTH, WINDOW_HEIGHT, "Pong AI")
set_target_fps(FPS)

game = Game()

while not window_should_close():
	# updating
	game.update()

	# drawing
	begin_drawing()
	clear_background((55, 55, 55))
	game.draw()
	end_drawing()
close_window()