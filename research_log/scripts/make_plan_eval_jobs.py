"""List internal evaluations for checkpoint selection and the R401 control."""
import argparse
import re
from pathlib import Path

O = "../../rl2048/outputs/exp"
OUT = Path(__file__).resolve().parents[2] / "rl2048" / "outputs" / "exp"
PY = "../../rl2048/.venv/Scripts/python.exe"
SPAWN = f"{O}/spawn_model/model_1000.json"


def ckpts(run):
    d = OUT / run
    files = sorted(d.glob("weights_g*.np[yz]"), key=lambda f: int(re.search(r"g(\d+)", f.name).group(1)))
    files += sorted(d.glob("weights_final.np[yz]"))
    return files


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run", required=True)
    p.add_argument("--script", default="nt6.py")
    p.add_argument("--only", default="", help="comma list of checkpoint names (e.g. g3000000,final)")
    a = p.parse_args()
    od = OUT / "plan_eval" / a.run
    od.mkdir(parents=True, exist_ok=True)
    lines = []
    for f in ckpts(a.run):
        name = f.stem.replace("weights_", "")
        if a.only and name not in a.only.split(","):
            continue
        w = f"{O}/{a.run}/{f.name}"
        g = od / f"{name}_greedy10k.json"
        d = od / f"{name}_d1_5k.json"
        lines.append(f"{g}\t{PY} {a.script} evalint --weights {w} --games 10000 --seed 10000000 --save {g}")
        lines.append(f"{d}\t{PY} {a.script} evalint --weights {w} --games 5000 --depth 1 --thr 0 --seed 30000000 "
                     f"--spawn-model {SPAWN} --save {d}")
    jobs = OUT / "plan_queue" / f"evals_{a.run}.txt"
    jobs.parent.mkdir(parents=True, exist_ok=True)
    jobs.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(lines)} jobs -> {jobs}")


if __name__ == "__main__":
    main()
