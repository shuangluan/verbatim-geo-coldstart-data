"""Inter-rater agreement for the content-overlap ratings (P3, 30 Perplexity answers).

Usage (from repo root):
    python3 scripts/agreement.py            # all 30 answers
    python3 scripts/agreement.py --drop-demo  # exclude the worked example (20261220_pplx_Q1_r1.pdf)

Standard library only.
"""
import csv
import math
import statistics as st
import sys

AUTHOR = "ratings/overlap_author.csv"
THIRD = "ratings/overlap_third_party.csv"
PANEL = "data/measurements_p3_perplexity.csv"
DEMO = "20261220_pplx_Q1_r1.pdf"


def load(path):
    out = {}
    with open(path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            out[row["file"]] = (int(row["n_claims"]), int(row["n_found"]))
    return out


def pearson(a, b):
    ma, mb = st.mean(a), st.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den


def ranks(a):
    order = sorted(range(len(a)), key=lambda i: a[i])
    r = [0.0] * len(a)
    i = 0
    while i < len(a):
        j = i
        while j + 1 < len(a) and a[order[j + 1]] == a[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def icc_2_1(a, b):
    """Two-way random effects, absolute agreement, single rater (Shrout & Fleiss ICC(2,1))."""
    n, k = len(a), 2
    rows = list(zip(a, b))
    grand = st.mean(a + b)
    row_means = [st.mean(r) for r in rows]
    col_means = [st.mean(a), st.mean(b)]
    ssr = k * sum((m - grand) ** 2 for m in row_means)
    ssc = n * sum((m - grand) ** 2 for m in col_means)
    sst = sum((x - grand) ** 2 for r in rows for x in r)
    sse = sst - ssr - ssc
    msr, msc, mse = ssr / (n - 1), ssc / (k - 1), sse / ((n - 1) * (k - 1))
    return (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)


def main():
    a_scores, t_scores = load(AUTHOR), load(THIRD)
    assert set(a_scores) == set(t_scores), "file lists differ"
    files = sorted(a_scores)
    if "--drop-demo" in sys.argv:
        files = [f for f in files if f != DEMO]

    with open(PANEL, encoding="utf-8-sig") as f:
        cited = {r["file"]: r["in_answer_text"] == "Y" for r in csv.DictReader(f)}

    xa = [a_scores[f][1] / a_scores[f][0] for f in files]
    xt = [t_scores[f][1] / t_scores[f][0] for f in files]
    diff = [abs(p - q) for p, q in zip(xa, xt)]

    print(f"n = {len(files)}")
    print(f"mean n_claims  author {st.mean(a_scores[f][0] for f in files):.1f}  third {st.mean(t_scores[f][0] for f in files):.1f}")
    print(f"mean overlap   author {st.mean(xa):.3f}  third {st.mean(xt):.3f}")
    print(f"ICC(2,1) {icc_2_1(xa, xt):.3f}  Pearson {pearson(xa, xt):.3f}  Spearman {pearson(ranks(xa), ranks(xt)):.3f}")
    print(f"mean abs diff {st.mean(diff):.3f}  |diff|<=0.10: {sum(d <= 0.10 for d in diff)}  |diff|<=0.20: {sum(d <= 0.20 for d in diff)}")
    for flag, label in ((True, "cited"), (False, "not cited")):
        ia = [x for x, f in zip(xa, files) if cited[f] == flag]
        it = [x for x, f in zip(xt, files) if cited[f] == flag]
        print(f"{label:9s} n={len(ia):2d}  author {st.mean(ia):.3f}  third {st.mean(it):.3f}")


if __name__ == "__main__":
    main()
