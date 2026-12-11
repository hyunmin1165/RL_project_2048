"""Train DQN with potential-based reward shaping from the CEM policy."""
import argparse
import json

import numpy as np

from eval_custom import run_eval, RL2048
from ntuple_td import to_bitboard, OUT_ROOT
from scout_cem import phi
import train as trainmod
from settings import Config


def main():
    p = argparse.ArgumentParser()
    p.add_argument("id")
    p.add_argument("--beta", type=float, default=1.0)
    p.add_argument("--steps", type=int, default=100000)
    a = p.parse_args()
    w = json.loads((OUT_ROOT / "C600" / "config.json").read_text(encoding="utf-8"))["weights"]
    w_pot = np.array(w[1:])  # drop the score-gain weight: Phi depends on the board only

    def potential(board):
        return float(np.dot(w_pot, phi(to_bitboard(board), 0)[1:]))

    def shaped_reward(state, next_state, info, config):
        base = float(info["score_delta"]) * config.reward_scale
        nxt = 0.0 if not np.any(info["action_mask"]) else potential(next_state)
        return base + a.beta * (config.gamma * nxt - potential(state))

    trainmod.compute_reward = shaped_reward
    config = Config(total_steps=a.steps, checkpoint_every=25000, reward_scale=0.01,
                    output_dir=str(OUT_ROOT / a.id)).validate()
    agent = trainmod.train(config)
    cfg = {**config.to_dict(), "reward": f"score*0.01 + {a.beta}*potential_shaping(C600 heuristic)",
           "shaping_weights": w[1:], "beta": a.beta}
    run_eval(agent, f"dqn_shaping_{a.id}", OUT_ROOT / f"{a.id}_eval", training_config=cfg,
             note="starter DQN greedy Q argmax (no epsilon)")


if __name__ == "__main__":
    main()
