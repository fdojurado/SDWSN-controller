"""The agent of the ELISE paper must choose the slotframe sizes of the paper."""
import importlib.util
import pathlib

SCRIPT = pathlib.Path(__file__).parents[2] / \
    "tutorials/reinforcement-learning/elise/replay.py"


def test_elise_replay():
    spec = importlib.util.spec_from_file_location("elise_replay", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rows = module.replay()
    assert len(rows) == 160
    for zone, (_, _, paper) in enumerate(module.ZONES):
        steady = [r["slotframe_size"] for r in rows[zone * 40 + 30:zone * 40 + 40]]
        assert abs(sum(steady) / len(steady) - paper) <= 1
