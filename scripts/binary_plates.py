"""Validate analytic values and source/image identities without plotting dependencies."""

import csv
import hashlib
import io
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "docs/manuscript"
FIGURES = PAPER / "figures"
NAMES = ("cover", "update", "minimum", "future", "support")
VALUES = FIGURES / "values.csv"
INDEX = FIGURES / "hashes.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def expected():
    # Independently evaluate F as posterior KL minus log evidence.
    def kl(x, y):
        return math.fsum(u * math.log(u / v)
                         for u, v in ((x, y), (1 - x, 1 - y)) if u)

    result = dict(evidence=0.5, posterior=0.75, joint_1=3/8, joint_2=1/8,
                  supported=math.log(4), unsupported=math.inf,
                  subnormal_exponent=-320, subnormal=-math.log(1e-320))
    for k in range(201):
        result[f"F_{k}"] = kl(k / 200, 0.75) + math.log(2)
    for name, prediction, accuracy, q in (("sense", 0.5, 0.75, 0.5),
                                         ("blind", 0.5, 0.5, 0.5),
                                         ("candidate", 0.625, 0.75, 0.75)):
        result[name + "_prediction"] = prediction
        result[name + "_risk"] = kl(prediction, 0.5)
        result[name + "_ambiguity"] = math.log(2) - kl(accuracy, 0.5)
        result[name + "_state_kl"] = kl(q, 0.5)
        # Under uniform preferences, risk + ambiguity is log 2 minus
        # mutual information H(reading) - H(reading | state).
        information = kl(accuracy, 0.5) - kl(prediction, 0.5)
        result[name + "_total"] = math.log(2) - information + kl(q, 0.5)
    return result


def read_values(text):
    rows = list(csv.DictReader(io.StringIO(text)))
    observed = {row["quantity"]: float(row["value"]) for row in rows}
    target = expected()
    require(len(rows) == len(target) and observed.keys() == target.keys(),
            "Unexpected, repeated or missing quantities")
    for name, value in target.items():
        require(math.isclose(observed[name], value, rel_tol=1e-13, abs_tol=1e-14),
                f"Julia and the analytic expression disagree for {name}")
    return observed


def hashes():
    files = [ROOT / "Chapters/vfe_model.jl", ROOT / "scripts/paper_values.jl",
             ROOT / "scripts/draw_binary.py", Path(__file__).resolve(), VALUES]
    return {
        "inputs": {str(path.relative_to(ROOT)): digest(path) for path in files},
        "images": {name: digest(FIGURES / f"{name}.png") for name in NAMES},
    }


def check():
    data = read_values(VALUES.read_text())
    require(hashes() == json.loads(INDEX.read_text()), "Rebuild the binary plates")
    return data


if __name__ == "__main__":
    print(f"Verified {len(check())} quantities and {len(NAMES)} binary plates")
