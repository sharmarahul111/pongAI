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

POPULATION_SIZE = 50
MATCH_COUNT = POPULATION_SIZE // 2
EVALUATION_ROUNDS = 4
MATCH_DURATION = 25
SIMULATION_STEPS_PER_FRAME = 5
SIMULATION_DT = 1 / FPS

agents = [AIPlayer(0) for _ in range(POPULATION_SIZE)]

# if saved.pkl exists, load agents from it
try:
	from save import load_agents
	agents[-1] = load_agents("saved.pkl")
	print(f"Loaded agent from saved.pkl")
except FileNotFoundError:
	pass
games = [Game() for _ in range(MATCH_COUNT)]
generation = 0
elapsed = 0

best_score = 0
best_agent = None
best_agent_index = 0
evaluation_round = 0
fitness_totals = {}
base_pairings = []
preview_game_index = 0
best_agent_side = None


def prepare_evaluation_round():
	global base_pairings, elapsed, best_agent_index
	global preview_game_index, best_agent_side
	if evaluation_round % 2 == 0:
		shuffled_agents = agents.copy()
		random.shuffle(shuffled_agents)
		base_pairings = [
			(shuffled_agents[index], shuffled_agents[index + 1])
			for index in range(0, POPULATION_SIZE, 2)
		]
		pairings = base_pairings
	else:
		pairings = [(right, left) for left, right in base_pairings]

	preview_game_index = 0
	best_agent_side = None
	for index, (left_agent, right_agent) in enumerate(pairings):
		games[index].init(left_agent, right_agent)
		if best_agent is left_agent:
			preview_game_index = index
			best_agent_side = "left"
		elif best_agent is right_agent:
			preview_game_index = index
			best_agent_side = "right"

	if best_agent is not None:
		best_agent_index = agents.index(best_agent)
	elapsed = 0


def start_generation():
	global evaluation_round, fitness_totals
	evaluation_round = 0
	fitness_totals = {agent: 0.0 for agent in agents}
	prepare_evaluation_round()


def finish_evaluation_round():
	global evaluation_round
	for agent in agents:
		fitness_totals[agent] += agent.score

	evaluation_round += 1
	if evaluation_round < EVALUATION_ROUNDS:
		prepare_evaluation_round()
		return

	for agent in agents:
		agent.score = fitness_totals[agent] / EVALUATION_ROUNDS
	next_generation()

def next_generation():
	global agents, generation, best_score, best_agent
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
	start_generation()


start_generation()

while not window_should_close():
	for _ in range(SIMULATION_STEPS_PER_FRAME):
		for game in games:
			game.update(SIMULATION_DT)
		elapsed += SIMULATION_DT
		if elapsed >= MATCH_DURATION:
			finish_evaluation_round()
			break

	begin_drawing()
	clear_background((55, 55, 55))
	i = preview_game_index
	games[i].draw(textures)
	draw_text(
		f"Generation: {generation}, Evaluation: {evaluation_round + 1}/{EVALUATION_ROUNDS}, "
		f"Time: {elapsed:.2f}/{MATCH_DURATION:.2f}",
		20, 20, 20, WHITE
	)
	draw_text(f"Best Score: {best_score:.2f}", 20, 45, 20, WHITE)
	if best_agent is None:
		draw_text(f"Match: {i + 1} / {MATCH_COUNT}", 20, 70, 20, WHITE)
	else:
		draw_text(
			f"Best agent match: {i + 1} / {MATCH_COUNT} ({best_agent_side})",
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