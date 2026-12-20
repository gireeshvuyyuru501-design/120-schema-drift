import math, re, statistics
from collections import Counter

def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())

def analyze(x):
    rows = []
    def emit(label, score, evidence):
        if not math.isfinite(score) or not 0 <= score <= 100:
            raise ValueError("Invalid score")
        rows.append(dict(label=str(label), score=round(score, 2), evidence=evidence))

    for k,(a,b) in x["feeds"].items():
        if len(a)!=len(b) or min(a+b)<0 or min(sum(a),sum(b))<=0:
            raise ValueError("Align category bins and use nonnegative counts")
        shifts = [100*(v/sum(b)-u/sum(a)) for u,v in zip(a,b)]
        j = max(range(len(a)),key=lambda i:abs(shifts[i]))
        emit(k,min(100,sum(map(abs,shifts))/2),f"Largest change in bin {j+1}: {shifts[j]:+.1f} points")

    if not rows:
        raise ValueError("Supply at least one record")
    return sorted(rows, key=lambda r: -r["score"])
