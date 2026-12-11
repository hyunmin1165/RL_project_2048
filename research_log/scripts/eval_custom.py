"""Run a custom agent in the shared evaluation environment."""
import importlib
import multiprocessing as mp
import sys
from pathlib import Path

RL2048 = Path(__file__).resolve().parents[2] / "rl2048"
if str(RL2048) not in sys.path:
    sys.path.insert(0, str(RL2048))

from evaluate import evaluate_agent  # noqa: E402
from reporting import prepare_output, write_csv, write_json, summarize, plot_evaluation  # noqa: E402


def _write(out, records, model_name, episodes, seed, max_steps, training_config, note):
    summary = summarize(records, model_name)
    write_csv(out / "episodes.csv", records)
    write_csv(out / "summary.csv", [summary])
    write_json(out / "summary.json", summary)
    write_json(out / "evaluation_config.json", {
        "checkpoint": None, "baseline": None, "episodes": episodes,
        "environment_seed_start": seed, "max_steps": max_steps,
        "policy": note or "custom agent evaluated with rl2048.evaluate.evaluate_agent",
        "metric_denominator": "completed natural-terminal episodes only",
        "training_config": training_config})
    plot_evaluation(records, summary, out)
    best = max(r["max_tile"] for r in records)
    fmt = lambda x: "n/a" if x is None else f"{x:.0%}"  # noqa: E731
    print(f"{model_name}: mean={summary['mean_score']:.1f} std={summary['score_std']:.1f} "
          f"512={fmt(summary['rate_512'])} 1024={fmt(summary['rate_1024'])} "
          f"2048={fmt(summary['rate_2048'])} best_tile={best} -> {out}", flush=True)
    return summary


def run_eval(agent, model_name, output, episodes=100, seed=2026, max_steps=20000,
             training_config=None, note=""):
    out = prepare_output(output)
    records = evaluate_agent(agent, episodes, seed, max_steps, progress=False)
    return _write(out, records, model_name, episodes, seed, max_steps, training_config, note)


def _eval_chunk(task):
    factory, kwargs, seed, n, max_steps = task
    module, fn = factory.split(":")
    agent = getattr(importlib.import_module(module), fn)(**kwargs)
    return evaluate_agent(agent, n, seed, max_steps, progress=False)


def run_eval_parallel(factory, kwargs, model_name, output, episodes=100, seed=2026, workers=8,
                      max_steps=20000, training_config=None, note=""):
    out = prepare_output(output)
    base, extra = divmod(episodes, workers)
    sizes = [base + (i < extra) for i in range(workers) if base + (i < extra) > 0]
    tasks, s = [], seed
    for n in sizes:
        tasks.append((factory, kwargs, s, n, max_steps))
        s += n
    with mp.get_context("spawn").Pool(len(tasks)) as pool:
        parts = pool.map(_eval_chunk, tasks)
    records = [r for part in parts for r in part]
    for i, r in enumerate(records, 1):
        r["episode"] = i
    return _write(out, records, model_name, episodes, seed, max_steps, training_config, note)
