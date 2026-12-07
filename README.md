# Space Invaders Reinforcement Learning

This project explores reinforcement learning strategies for playing the classic Space Invaders game using the Atari Learning Environment (ALE) and Gymnasium.

## What We're Doing

We implement and compare multiple agents to play Space Invaders:

1. **Random Agent** - Baseline with random action selection
2. **Naive Agent** - Simple heuristic: shoot when safe, move to avoid incoming fire
3. **ε-Greedy Bandit** - Treats each action as a slot machine arm, learns value estimates with ε-greedy exploration
4. **Monte Carlo Control** - Tabular method using state aggregation (32 states based on cannon position, enemy shots, and shield coverage)

## Project Structure

- `space_invaders.ipynb` - Main Jupyter notebook with all experiments
- `.venv/` - Python virtual environment

## Environment

- **Observation**: RGB image `(210, 160, 3)`, pixel values 0-255
- **Action Space**: Discrete(6) - NOOP, FIRE, RIGHT, LEFT, RIGHTFIRE, LEFTFIRE
- **Reward**: Positive points for destroying invaders (+5 to +30 based on row), +200 for command ship
- **Termination**: 3 hits to player OR invaders reach bottom

## Results Summary

The ε-greedy strategy found optimal exploration rate ε* ≈ 0.4. Monte Carlo control uses state aggregation to handle the high-dimensional observation space.

## License

MIT License - see [LICENSE](LICENSE) for details.

## Acknowledgments

- Atari Learning Environment (ALE)
- Gymnasium
- Space Invaders by Taito Corporation
