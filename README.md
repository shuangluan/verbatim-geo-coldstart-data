# Verbatim GEO cold-start data

Raw data for the experience report *[title TBD]* (Shuang Luan, ZEAI Tech, Inc.), submitted to the SIGIR 2027 Industry Track.

The report follows one new Chinese-language content site, [byverbatim.com](https://byverbatim.com), from launch (2026-08-29) to 2026-12-25, and records whether two generative search engines (Perplexity, ChatGPT) list the site as a source and cite it in the answer text, on a fixed set of 10 Chinese queries.

All dates are US Pacific time.

## Contents

```
data/
  queries.csv                    10 fixed queries (5 topics × direct / scenario phrasing)
  interventions.csv              site changes and dates
  measurements_p0_p2.csv         P0 (2026-09-07/09), P1 (2026-11-06), P2 (2026-11-30); 1 run per query per engine
  measurements_p3_perplexity.csv P3 (2026-12-20 / 2026-12-25); 3 standard rounds + 1 wording-deviation round (R3x)
  measurements_p3_chatgpt.csv    P3 ChatGPT, C06A/C06B only
  traffic_summary.csv            aggregated Google Search Console and PostHog numbers
ratings/
  rater_guide_zh.md              rating instructions given to the third-party rater (Chinese, verbatim)
  overlap_author.csv             content-overlap ratings by the author (30 P3 answers)
  overlap_third_party.csv        content-overlap ratings by one third-party rater (same 30 answers)
scripts/
  agreement.py                   inter-rater agreement (ICC(2,1), Pearson, Spearman); standard library only
```

## Measurement setup

- **Perplexity:** not logged in; a fresh incognito window for each query.
- **ChatGPT:** web version, not logged in, default "Auto" model selection. Whether ChatGPT ran a web search was recorded per query.
- **Browser:** Google Chrome; version 152.0.7977.83 recorded after P3. Earlier versions were not recorded (Chrome auto-updates).
- **Location:** all runs from the same location in the United States, no VPN.
- Claude and Gemini were not tested.

## Field definitions

| field | meaning |
|---|---|
| `in_sources` / `in_top10` | any byverbatim.com URL appears in Perplexity's "Links" tab (≈10 sources), or among ChatGPT's cited sources |
| `position` | rank of the byverbatim.com URL in that list |
| `in_answer_text` | the answer text carries a citation marker pointing to byverbatim.com |
| `answer_citation_tags` | number of such markers in the answer text (P3 only) |
| `overlap_author_est` | P0–P2 only: the author's single-rater estimate of how much of the answer appears on the topic page, rounded to 10%, no written rubric. Not used for conclusions. Labelled "Claim Support Rate" in the original working sheet. |
| `n_claims`, `n_found` | P3 ratings: number of specific claims in the answer text, and how many can be found on the topic page |

## Notes and known issues

1. **P0 A19A correction.** The original working sheet marked this row "Mention = Y". The screenshot shows byverbatim.com only in the Links list, not in the answer text, so `in_answer_text` is N. The change is noted in the row.
2. **R3x is not a standard round.** Punctuation was dropped and two queries were shortened. It is kept as a supplementary observation and excluded from the main results.
3. **P3 R3 files are named `_r2`.** In `measurements_p3_perplexity.csv`, rows with round `R3` point to `20261225_*_r2.pdf`; the `_r1` files from that date are R3x.
4. **Worked example in the rating guide.** The rating guide uses `20261220_pplx_Q1_r1.pdf` as its example and shows the author's count (8 / 5). The third-party rater therefore saw the author's score for that one answer only. `python3 scripts/agreement.py --drop-demo` reports agreement without it.
5. **Overlap column.** The guide asks raters to round `overlap` to 10%; neither rater did. `agreement.py` recomputes every ratio from `n_found / n_claims` and ignores the `overlap` column.
6. **C06B wording.** The original working sheet for P0–P2 wrote this query with "·"; the author checked the screenshots and confirmed that "，" (a comma) was actually typed, as in P3. `measurements_p0_p2.csv` uses the text actually typed.
7. **ChatGPT source URLs** in `measurements_p0_p2.csv` notes have the `?utm_source=chatgpt.com` suffix removed; otherwise unchanged.
8. **Free-text notes** are in Chinese and kept as written by the author or rater.
9. **No causal claims.** Several site changes overlap in time and there is no control site; the data support correlational observations only.

## Answer archives

Full answers were archived by the author: P3 as PDFs (40 Perplexity + 2 ChatGPT), P0–P2 as screenshots. They are not included in this repository because they reproduce engine output and excerpts of third-party web pages. They are available to reviewers on request. The `file` column in the P3 tables identifies each archived answer.

## Reproducing the agreement numbers

```
python3 scripts/agreement.py
python3 scripts/agreement.py --drop-demo
```

## License

- Data (`data/`, `ratings/`) and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see `LICENSE-DATA`.
- Code (`scripts/`): MIT — see `LICENSE`.

## Citation

[to be added after submission]
