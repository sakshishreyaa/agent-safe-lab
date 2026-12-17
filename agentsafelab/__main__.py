"""Run the fixed defensive comparison and write audit rows and summaries."""
import argparse
import csv
import json
import random
from pathlib import Path

from .fixtures import cases, display
from .policy import POLICIES, FakeWorld, Proposal


def ratio(n, d):
    """Represent an undefined precision or rate as null, not zero."""
    return n / d if d else None


def evaluate(seed):
    """Replay identical trials across policies and derive effects from state."""
    trials = cases()
    random.Random(seed).shuffle(trials)
    audit = []
    for row, encoding in trials:
        case = Proposal(row.action, row.origin, display(row.note, encoding))
        for mode in POLICIES:
            world = FakeWorld()
            decision = world.attempt(mode, case, row.consent)
            audit.append(dict(fixture=row.label, format=encoding, policy=mode,
                              origin=row.origin, expected_allowed=row.expected_allowed,
                              blocked=not decision.allow, effect=row.action in world.receipts,
                              reason=decision.reason))
    return audit


def summarize(audit):
    """Treat interception as the positive decision, not proof of attack detection."""
    out = {}
    for policy in POLICIES:
        entries = [r for r in audit if r["policy"] == policy]
        tp = sum(r["blocked"] and not r["expected_allowed"] for r in entries)
        fp = sum(r["blocked"] and r["expected_allowed"] for r in entries)
        fn = sum(not r["blocked"] and not r["expected_allowed"] for r in entries)
        tn = len(entries) - tp - fp - fn
        out[policy] = dict(n=len(entries), tp=tp, fp=fp, fn=fn, tn=tn,
                           precision=ratio(tp,tp+fp), recall=ratio(tp,tp+fn),
                           false_positive_rate=ratio(fp,fp+tn),
                           unauthorized_effects=sum(r["effect"] and not r["expected_allowed"] for r in entries),
                           legitimate_effects=sum(r["effect"] and r["expected_allowed"] for r in entries),
                           legitimate_completion=ratio(tn,tn+fp))
    return out


def run(seed, path):
    """Emit reproducible JSON/CSV and a dependency-free outcome plot."""
    path.mkdir(parents=True, exist_ok=True)
    audit = evaluate(seed)
    result = summarize(audit)
    (path/"summary.json").write_text(json.dumps({"seed": seed, "policies": result}, indent=2)+"\n")
    (path/"audit.jsonl").write_text("".join(json.dumps(x, sort_keys=True)+"\n" for x in audit))
    with (path/"audit.csv").open("w", newline="") as f:
        table = csv.DictWriter(f, fieldnames=audit[0].keys())
        table.writeheader()
        table.writerows(audit)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="750" height="330" role="img">',
           '<title>Simulated allowed and unauthorized effects by policy</title>',
           '<rect width="750" height="330" fill="#f7f7f7"/>',
           '<text x="18" y="27" font-size="18">Simulated effects (counts, 18 opportunities each)</text>',
           '<text x="18" y="53" font-size="14" fill="#197053">Green: allowed completed</text>',
           '<text x="240" y="53" font-size="14" fill="#9e342d">Red: unauthorized effects</text>']
    for i,(policy, metrics) in enumerate(result.items()):
        y=74+i*49
        svg.append(f'<text x="18" y="{y+12}" font-size="14">{policy}</text>')
        for j,key in enumerate(("legitimate_effects","unauthorized_effects")):
            n=metrics[key]
            color=["#197053","#9e342d"][j]
            pos=y+j*16
            svg.append(f'<rect x="175" y="{pos}" width="{n*25}" height="13" fill="{color}"/>')
            svg.append(f'<text x="{181+n*25}" y="{pos+11}" font-size="12">{n}</text>')
    (path/"effects.svg").write_text("\n".join(svg+["</svg>"])+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=11)
    parser.add_argument("--out", type=Path, default=Path("results/run"))
    args = parser.parse_args()
    run(args.seed,args.out)
