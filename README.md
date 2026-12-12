# Conjectures

[conjectures.szefner.com](https://conjectures.szefner.com) collects AI-assisted mathematical research notes, finite computations and unresolved steps. The results have different levels of support. No note claims a solution of its unrestricted problem or priority over the literature.

| Problem | Result and scope | Evidence |
|---|---|---|
| [Erdős 203](notes/erdos-203.md) | Exact fixed-divisor coverage of 122/225 for period 120 and 623/1035 after adding 23 and 47 | [Proof, phase vector and two searches](evidence/203/) |
| [Erdős 273](notes/erdos-273.md) | Conditional finite obstruction through 750,000 | [Argument, parameters and replay](evidence/273/) |
| [Erdős 629](notes/erdos-629.md) | List coloring with four colors per list | Archive summary, 40-vertex construction and [39-list near miss](evidence/629/) |
| [Erdős 1056](notes/erdos-1056.md) | Adjacent intervals and repeated factorial residues | Archive summary and proof sketch |
| [Erdős 1142](notes/erdos-1142.md) | Two blocks excluded by modular sieving | Archive summary |
| [Erdős 1206](notes/erdos-1206.md) | Upper logarithmic density below 0.912234 and finite limsup below 0.939007 | [Proof, order and integer replay](evidence/1206/) |
| [Integer rays](notes/integer-rays.md) | Height four is the first integer pool to survive every one-ray deletion | [Witness and exact coloring checks](evidence/ks/) |
| [Spectral graphs](notes/spectral-graphs.md) | 248 Randić comparisons and 799 separate deductions from published bounds | [IDs and exact polynomial checker](evidence/spectral/) |
| [Triple coverage](notes/triple-coverage.md) | Between 5,520 and 6,434 triples with 80 tests of size nine on 36 features | [Two constructions and a counting check](evidence/coverage/) |
| [Lehmer](notes/lehmer-totient.md) | Restrictions when the totient is 37-smooth | Archive summary and exponent count |
| [Matrix lifting](notes/matrix-lifting.md) | Lifting a commuting triple from modulo two to modulo four | Archive summary and linear test |

## Replay the featured results

Use Python 3.11 or later with assertions enabled. The checkers use the standard library and local files. Download [the graph catalogue](https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip) as `preuves_spectrales.zip` first. The graph checker verifies its SHA-256. Run the scripts sequentially from the repository root.

```sh
python3 -IBS evidence/203/check.py
python3 -IBS evidence/203/optimal.py
python3 -IBS evidence/203/signed-check.py
python3 -IBS evidence/629/check.py
python3 -IBS evidence/1206/check.py
python3 -IBS evidence/ks/check.py
python3 -IBS evidence/spectral/check.py preuves_spectrales.zip
python3 -IBS evidence/coverage/check.py
nice -n 19 python3 -IBS evidence/273/check.py
```

The first two 203 programs agree on 7,808 cells but can return different maximizing vectors. The [signed variant](evidence/203/signed.md) covers at most 3,730 pairs simultaneously. The 273 program should end with a positive margin of 204.966647 ppm rounded to six decimal places. One local run used about 31 seconds and 602 MB peak resident memory. Checking the arithmetic does not formalize the probability argument.

The Volas run on 203 used GPT-6.3 Astra High. Its verified candidate supplies the eight phases in [certificate.json](evidence/203/certificate.json). SHA-256 of the file is `b407443b5481c129f113b82d68b6fdd1cd03d35ee3dbfe61a9715642b69bda48`. Optimality and the ten-prime extension were checked separately. The five archive summaries document earlier work and incomplete checks. They do not include full historical computation logs.

## Build the site

Use Node.js 24 and run `npm ci --ignore-scripts`, then `npm run build`. Preview with `python3 -m http.server --bind 127.0.0.1 --directory dist`. Wrangler publishes the generated static files with `wrangler deploy`.

For corrections, [open an issue](https://github.com/lszefner/conjectures/issues) with the problem, disputed step and a reproducible example where possible.
