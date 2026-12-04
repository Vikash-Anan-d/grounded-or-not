import re
from dataclasses import dataclass
from pathlib import Path

WORD = re.compile(r"[a-z0-9]+(?:'[a-z0-9]+)?")
SENTENCE = re.compile(r"[^.!?\n]+(?:[.!?]+|$)")

@dataclass
class Verdict:
    claim: str
    status: str
    evidence: str | None
    score: float

def tokens(text: str) -> list[str]:
    return WORD.findall(text.lower())

def split_sentences(text: str) -> list[str]:
    return [part.strip() for part in SENTENCE.findall(text) if part.strip()]

def check(reference: str, answer: str, threshold: float = 0.55) -> list[Verdict]:
    """Classify each answer sentence by lexical overlap with reference sentences.

    Statuses are supported (>= threshold), unsupported (< 0.20), or uncertain.
    These are heuristic labels, not entailment judgments.
    """
    sources = split_sentences(reference)
    source_tokens = [set(tokens(s)) for s in sources]
    results = []
    for claim in split_sentences(answer):
        words = set(tokens(claim))
        if not words or not sources:
            results.append(Verdict(claim, "unsupported", None, 0.0))
            continue
        overlaps = [len(words & source) / len(words) for source in source_tokens]
        best = max(range(len(overlaps)), key=overlaps.__getitem__)
        score = overlaps[best]
        status = "supported" if score >= threshold else "unsupported" if score < 0.20 else "uncertain"
        results.append(Verdict(claim, status, sources[best], score))
    return results

def main() -> None:
    import argparse, json
    parser = argparse.ArgumentParser(description="Check answer claims against a reference (lexical heuristic).")
    parser.add_argument("--reference", required=True, type=Path)
    parser.add_argument("--answer", required=True, help="Answer text to check")
    args = parser.parse_args()
    output = [vars(result) for result in check(args.reference.read_text(encoding="utf-8-sig"), args.answer)]
    print(json.dumps(output, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()

