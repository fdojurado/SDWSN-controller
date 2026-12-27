#!/usr/bin/env python3
"""
Replay the evaluation of the ELISE paper (Sec. VI-D, Fig. 8) without a testbed.

The agent is the one that ran on the FIT IoT-LAB testbed. The network is replaced
by the curves that we fitted to its measurements (Fig. 6). The user requirements
change every 40 decisions, in the same order as in the paper.
"""
import argparse
import csv
import os

from stable_baselines3 import PPO

from sdwsn_controller.config import SDWSNControllerConfig, CONTROLLERS

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(HERE, "elise.json")
MODEL = os.path.join(HERE, "trained_model", "ppo_elise.zip")

# Priority, weights (power, delay, reliability) and slotframe size in the paper
ZONES = [
    ("balanced", (0.4, 0.3, 0.3), 18),
    ("delay", (0.1, 0.8, 0.1), 11),
    ("power", (0.8, 0.1, 0.1), 34),
    ("reliability", (0.1, 0.1, 0.8), 12),
]
DECISIONS = 40  # per zone
LAST_ACTIVE_SLOT = 9  # last slot with a cell in the schedule of the testbed
INITIAL_SIZE = 10


def replay(zones=ZONES):
    """Return one dictionary per decision."""
    config = SDWSNControllerConfig.from_json_file(CONFIG_FILE)
    controller = CONTROLLERS[config.controller_type](config)
    env = controller.reinforcement_learning.env
    model = PPO.load(MODEL, device="cpu")

    # reset() draws a random network state. We set the one of the testbed.
    env.reset()
    controller.last_tsch_link = LAST_ACTIVE_SLOT
    controller.current_slotframe_size = INITIAL_SIZE

    rows = []
    for name, weights, _ in zones:
        controller.user_requirements = weights
        obs, _ = env.unwrapped._get_obs()
        for _ in range(DECISIONS):
            action, _ = model.predict(obs, deterministic=True)
            obs, _, terminated, _, info = env.step(int(action))
            if terminated:
                raise RuntimeError("the agent chose a size out of range")
            rows.append({
                "decision": len(rows) + 1,
                "priority": name,
                "slotframe_size": info["current_sf_len"],
                "power_normalized": info["power_normalized"],
                "delay_normalized": info["delay_normalized"],
                "reliability": info["pdr_mean"],
            })
    controller.stop()
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o", "--output", help="save every decision in a CSV file")
    parser.add_argument("-w", "--weights", nargs=3, type=float,
                        metavar=("POWER", "DELAY", "RELIABILITY"),
                        help="use your own weights instead of the four of the paper")
    args = parser.parse_args()

    zones = ZONES
    if args.weights:
        if min(args.weights) < 0 or abs(sum(args.weights) - 1) > 1e-6:
            parser.error("the weights must be positive and add up to 1")
        zones = [("yours", tuple(args.weights), "-")]

    rows = replay(zones)

    print("\nSlotframe size chosen by the agent, in slots\n")
    print(f"{'Priority':<13}{'Path':<52}{'Settles at':<12}{'Mean':<7}Paper")
    for zone, (name, _, paper) in enumerate(zones):
        sizes = [r["slotframe_size"] for r in rows[zone * DECISIONS:(zone + 1) * DECISIONS]]
        steady = sizes[-10:]
        settled = next(i for i, s in enumerate(sizes) if s in steady)
        path = " ".join(map(str, sizes[:settled + 1]))
        final = "/".join(map(str, sorted(set(steady))))
        print(f"{name:<13}{path:<52}{final:<12}{sum(steady) / len(steady):<7.1f}{paper}")

    if args.output:
        with open(args.output, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        print(f"\nAll decisions saved in {args.output}")


if __name__ == "__main__":
    main()
