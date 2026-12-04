# Grounded or not?

A tiny, dependency-free checker that splits an answer into sentences, scores each one against each sentence in a reference, and returns a verdict plus its closest source sentence.

## Live demo\n\nTry the browser version at https://vikash-anan-d.github.io/grounded-or-not/ . It runs entirely in your browser and uses the same transparent word-overlap heuristic.\n\n## Run

Requires Python 3.10+.

```sh
python checker.py --reference examples/policy.txt --answer "Returns ship within 3 business days. Customers receive free overnight shipping."
```

Output is JSON. `supported` means at least 55% of the claim's distinct words appear in one reference sentence; `unsupported` means under 20%; values between are `uncertain`. Punctuation and case are ignored. An empty reference yields unsupported claims.

## Examples and tests

Three hand-written answers live in `examples/`: supported, unsupported, and mixed. Run the checks with:

```sh
python -m unittest -v
```

## Limits and next change

This is a lexical baseline, not a fact checker. It can miss paraphrases and mark a false claim supported when it repeats policy vocabulary (for example, a negation reversal). It only looks for overlap within one reference sentence and does not flag omitted requirements. With more time, I would add negation and number/quantity checks, then evaluate thresholds on a broader labeled set.

