# Space Invaders Reinforcement Learning

This project compares reinforcement learning methods from the course on Atari Space Invaders, using the Arcade Learning Environment (ALE) and Gymnasium.

## What We Did

We implement and compare eight agents:

1. **Random agent**: baseline with uniformly random actions.
2. **Rule-based agent**: hand-written heuristic that shoots when safe and dodges incoming bombs.
3. **ε-greedy bandit**: treats each of the 6 actions as an arm and ignores the state.
4. **First-visit Monte Carlo control**: on-policy, with an ε-soft policy and a constant step size α instead of 1/N.
5. **SARSA**: on-policy TD control.
6. **Q-learning**: off-policy TD control.
7. **Dyna-Q**: Q-learning plus n planning steps from a learned model.
8. **DQN**: deep Q-network with a CNN on raw pixels, experience replay and a target network.

The tabular methods (3 to 7) use a hand-made **91-state abstraction** of the screen (cannon position relative to the aliens, incoming bombs, shield cover). Exploration uses a decaying εₜ = ε_min + (ε_max − ε_min)·e^(−t/τ).

## Project Structure

- `final_review/space_invaders_final_v3.ipynb`: final notebook with every agent, the hyperparameter grids, the plots and the report text.

## Environment

- **Observation**: RGB image `(210, 160, 3)`, pixel values 0 to 255
- **Actions**: Discrete(6): NOOP, FIRE, RIGHT, LEFT, RIGHTFIRE, LEFTFIRE
- **Reward**: game points (+5 to +30 per invader, more for the command ship). For learning, we add a **−50 penalty when a life is lost**.
- **Termination**: all lives lost, or the invaders reach the ground

## Method

- Each tabular agent is trained for 300 games on 3 seeds. We tune τ, then α, and report the mean of the last 50 games with a 95% confidence interval.
- γ = 0.99 for every method. SARSA also has a γ sensitivity check.
- DQN is trained once for 1,500 games (MSE loss as in the lecture, gradient clipping, training every 4 steps).

## Results Summary

| Agent | Chosen settings | Score (approx.) |
|---|---|---|
| Random | none | ~150 |
| ε-greedy bandit | τ = 3,000 | ~275 |
| MC control | τ = 3,000, α = 0.1 | ~460 |
| SARSA | τ = 30,000, α = 0.03 | ~560 |
| Q-learning | τ = 30,000, α = 0.1 | ~470 |
| Dyna-Q | planning (n > 0) lowers the score | ~320 to 385 |
| DQN | 1,500 games, one seed | ~350 |

- **TD methods score highest**, MC comes next, and the bandit plateaus lowest because it ignores the state.
- **Constant α beats 1/N for MC**, because the policy keeps changing while ε decays.
- **Planning hurts Dyna-Q**: our 91-state abstraction is not Markov, so the model replays transitions that don't really hold.
- **DQN learns from raw pixels** and ends below the tuned tabular agents, with only 1,500 games and no tuning.
- With 3 seeds the confidence intervals overlap, so these are trends, not significant differences.

## License

MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgments

- Arcade Learning Environment (ALE)
- Gymnasium
- PyTorch
- Space Invaders by Taito Corporation