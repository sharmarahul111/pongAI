import random

from player import AIPlayer
from settings import *
from game import Game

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

MATCH_COUNT = 100
POPULATION_SIZE = MATCH_COUNT * 2
MATCH_DURATION = 25
SIMULATION_STEPS_PER_FRAME = 5
SIMULATION_DT = 1 / FPS

agents = [AIPlayer(0) for _ in range(POPULATION_SIZE)]
games = [Game() for _ in range(MATCH_COUNT)]
generation = 0
elapsed = 0

best_score = 0
best_agent = None
best_agent_index = 0

def start_generation():
	global best_agent_index
	random.shuffle(agents)
	for index, game in enumerate(games):
		game.init(agents[index * 2], agents[index * 2 + 1])
	if best_agent is not None:
		best_agent_index = next(
			index for index, agent in enumerate(agents) if agent is best_agent
		)


def next_generation():
	global agents, generation, elapsed, best_score, best_agent
	agents.sort(key=lambda agent: agent.score, reverse=True)
	generation += 1
	best_agent = agents[0]
	if agents[0].score > best_score:
		best_score = agents[0].score
	print(f"Generation {generation} - Best Score: {agents[0].score}")

	parents = agents[:2]
	random_agent_count = POPULATION_SIZE // 4
	agents = parents + [
		parents[index % 2].mutate(1, 0.1)[0]
		for index in range(POPULATION_SIZE - len(parents) - random_agent_count)
	] + [
		AIPlayer(0) for _ in range(random_agent_count)
	]
	elapsed = 0
	start_generation()


start_generation()

while not window_should_close():
	for _ in range(SIMULATION_STEPS_PER_FRAME):
		for game in games:
			game.update(SIMULATION_DT)
		elapsed += SIMULATION_DT
		if elapsed >= MATCH_DURATION:
			next_generation()
			break

	begin_drawing()
	clear_background((55, 55, 55))
	i = best_agent_index // 2
	games[i].draw(textures)
	draw_text(f"Generation: {generation}, Time: {elapsed:.2f}/{MATCH_DURATION:.2f}", 20, 20, 20, WHITE)
	draw_text(f"Best Score: {best_score:.2f}", 20, 45, 20, WHITE)
	if best_agent is None:
		draw_text(f"Match: {i + 1} / {MATCH_COUNT}", 20, 70, 20, WHITE)
	else:
		side = "left" if best_agent_index % 2 == 0 else "right"
		draw_text(
			f"Best agent match: {i + 1} / {MATCH_COUNT} ({side})",
			20, 70, 20, WHITE
		)
	draw_text(
		f"Preview score: {games[i].players[0].score:.2f} - {games[i].players[1].score:.2f}",
		20, 95, 20, WHITE
	)
	draw_fps(20, 120)
	end_drawing()


	# save agent logic
	if is_key_pressed(KEY_S):
		from save import save_agents
		save_agents(agents[best_agent_index])
		print("Agents saved to saved.pkl")

for texture in textures.values():
	unload_texture(texture)
close_window()