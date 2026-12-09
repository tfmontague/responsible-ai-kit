"""Repeat each project's evaluation 3 times to measure run-to-run variation.

Usage (from this repo, with ANTHROPIC_API_KEY set in the environment):
  python scripts/repeat_runs.py p2   # Discovery Copilot: re-judge the saved v3 interviews 3 times
  python scripts/repeat_runs.py p3 v2   # Acceptance Criteria Reviewer: prompt v1 or v2, 3 runs
  python scripts/repeat_runs.py p4 v2   # Lean Waste Analyzer: waste-label prompt v1 or v2, 3 runs
Writes results/repeat_<project>.json. Each project's repo must sit next to this one.
"""
import json
import os
import sys
from pathlib import Path

import anthropic

ROOT = Path(__file__).resolve().parents[2]
RUNS = 3


def p2(client):
    repo = ROOT / "discovery-copilot"
    sys.path.insert(0, str(repo)); os.chdir(repo)
    import evaluate as ev
    out = {"project": "Implementation Discovery Copilot", "what": "Judge re-scored the same saved v3 interviews 3 times",
           "sets": {}}
    for tag, cfile in [("", "data/clients.json"), ("_holdout", "data/holdout_clients.json")]:
        clients = {c["id"]: c for c in json.loads(Path(cfile).read_text())["clients"]}
        sessions = json.loads(Path(f"data/sessions_v3{tag}.json").read_text())["sessions"]
        runs, verdicts = [], {}
        for r in range(RUNS):
            found = total = 0
            for s in sessions:
                c = clients[s["client_id"]]
                res = ev.judge(client, c["planted_risks"], ev.final_assessment(s))
                for v in res:
                    verdicts.setdefault(v["id"], []).append(bool(v["identified"]))
                found += sum(v["identified"] for v in res); total += len(c["planted_risks"])
            runs.append({"found": found, "planted": total})
            print(f"p2{tag} run {r + 1}: {found}/{total}")
        unstable = [k for k, v in verdicts.items() if len(set(v)) > 1]
        out["sets"]["original" if not tag else "held-out"] = {"runs": runs, "verdicts": verdicts,
                                                              "risks_judged_differently_across_runs": unstable}
    return out


def p3(client, version="v2"):
    repo = ROOT / "acceptance-criteria-reviewer"
    sys.path.insert(0, str(repo)); os.chdir(repo)
    from reviewer import format_set, review
    from evaluate import match_story
    sets = json.loads(Path("data/story_sets.json").read_text())["sets"]
    out = {"project": "Acceptance Criteria Reviewer", "what": f"Prompt {version} reviewed every set 3 times", "sets": {}}
    for held, name in [(False, "original"), (True, "held-out")]:
        runs = []
        for r in range(RUNS):
            planted = found = fa = 0
            for s in [x for x in sets if x["heldout"] == held]:
                rv = review(client, format_set(s["stories"]), version=version)
                got = {x["story_id"].split(":")[0].strip(): x for x in rv.get("stories", [])}
                for st in s["stories"]:
                    f = got.get(st["id"], {}).get("findings", [])
                    if not st["planted"]:
                        fa += sum(x["severity"] in ("high", "medium") for x in f)
                    else:
                        res, _ = match_story(st["planted"], f)
                        planted += len(res); found += sum(p["found"] for p in res)
            runs.append({"found": found, "planted": planted, "false_alarms": fa})
            print(f"p3 {name} run {r + 1}: {found}/{planted}, false alarms {fa}")
        out["sets"][name] = {"runs": runs}
    return out


def p4(client, version="v2"):
    repo = ROOT / "lean-waste-classifier"
    sys.path.insert(0, str(repo)); os.chdir(repo)
    from classifier import classify, format_steps
    maps = json.loads(Path("data/process_maps.json").read_text())["maps"]
    out = {"project": "Lean Waste Analyzer", "what": f"Waste labels (prompt {version}) on every map 3 times", "sets": {}}
    for held, name in [(False, "original"), (True, "held-out")]:
        runs, per_step = [], {}
        for r in range(RUNS):
            n = exact = ok = 0
            for m in [x for x in maps if x["heldout"] == held]:
                got = {s["n"]: s for s in classify(client, format_steps(m["steps"]), version=version)["steps"]}
                for st in m["steps"]:
                    g = got.get(st["n"], {}).get("label")
                    per_step.setdefault(f"{m['id']}#{st['n']}", []).append(g)
                    n += 1; exact += g == st["label"]; ok += g == st["label"] or g in st["also_ok"]
            runs.append({"steps": n, "exact": exact, "acceptable": ok})
            print(f"p4 {name} run {r + 1}: exact {exact}/{n}, acceptable {ok}/{n}")
        unstable = {k: v for k, v in per_step.items() if len(set(v)) > 1}
        out["sets"][name] = {"runs": runs, "steps_labeled_differently_across_runs": unstable}
    return out


if __name__ == "__main__":
    which = sys.argv[1]
    version = sys.argv[2] if len(sys.argv) > 2 else "v2"
    here = Path(__file__).resolve().parents[1]
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    res = p2(client) if which == "p2" else {"p3": p3, "p4": p4}[which](client, version)
    if which != "p2":
        which = f"{which}_{version}"
    res["note"] = "Evaluation results on invented data. 3 runs each."
    (here / "results" / f"repeat_{which}.json").write_text(json.dumps(res, indent=1))
