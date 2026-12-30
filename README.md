# Pong AI

A small Pong simulation where neural-network agents are evaluated and evolved over generations.

The AI performs well, but it is not always accurate. More training may improve its performance. For now, this project is considered complete.

### Best AI playing against a version of itself

<img width="1280" height="720" alt="Pong AI match" src="https://github.com/user-attachments/assets/7771e00c-21a2-4a96-9f03-ff8c3131edb5" />

<br/><br/>


The trainer runs 50 agents in 25 simultaneous matches, evaluating them over four rounds per generation. Pressing **S** in the game window saves the current best agent to `saved.pkl`. If that file exists when training starts, it is loaded into the initial population.

## Run

1. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

2. Start training:

   ```bash
   python main.py
   ```

   Press **S** in the game window to save the best agent to `saved.pkl`.

3. Run a match using the saved agent:

   ```bash
   python match.py
   ```

   This requires `saved.pkl`. Press **S** while training to create it.

## Files

- `main.py` — trains and evolves the AI agents.
- `match.py` — runs the saved agent against a copy of its network.
- `game.py` — game rules, collisions, and fitness scoring.
- `player.py` — player and AI behavior.
- `network.py` — neural network and mutation logic.
- `ball.py` — ball movement.
- `rect.py`, `vector.py` — geometry and vector helpers.
- `settings.py` — game and window settings.
- `save.py` — saves and loads agents.
- `convert_assets.py` — converts SVG artwork to PNG.
- `requirements.txt` — Python packages used by the project.
- `assets/` — game artwork in SVG and PNG formats.
