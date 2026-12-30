import random

from player import AIPlayer, Player
from settings import *
from game import Game
from save import load_agents

init_window(WINDOW_WIDTH, WINDOW_HEIGHT, "Pong AI")
set_target_fps(FPS)

textures = {
	"ball": load_texture("assets/ball.png"),
	"paddle_left": load_texture("assets/paddle-left.png"),
	"paddle_right": load_texture("assets/paddle-right.png"),
	"wall": load_texture("assets/wall-tile.png"),
}
for texture in textures.values():
	set_texture_filter(texture, TEXTURE_FILTER_POINT)
SIMULATION_DT = 1 / FPS

agent = load_agents("saved.pkl")
game = Game()

# game.init(agent, Player(WINDOW_WIDTH - 20))
game.init(agent, agent.mutate(1, 0.0)[0])

while not window_should_close():
	game.update(SIMULATION_DT)

	begin_drawing()
	clear_background((55, 55, 55))
	game.draw(textures)
	draw_text(
		f"Score: {game.players[0].score:.2f} - {game.players[1].score:.2f}",
		20, 25, 20, WHITE
	)
	draw_fps(20, 50)
	end_drawing()

for texture in textures.values():
	unload_texture(texture)
close_window()