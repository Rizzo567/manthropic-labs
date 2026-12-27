"""Score paired ASR outputs. Python 3.9+, standard library only."""
import csv
import math
import sys
import unicodedata
from collections import defaultdict
from statistics import median


def tokens(text):
    text = unicodedata.normalize("NFC", text).casefold().replace("’", "'")
    return "".join(c if c.isalnum() or c == "'" else " " for c in text).split()


def errors(ref, hyp):
    previous = list(range(len(hyp) + 1))
    for i, word in enumerate(ref, 1):
        row = [i]
        for j, candidate in enumerate(hyp, 1):
            row.append(min(previous[j] + 1, row[-1] + 1,
                           previous[j - 1] + (word != candidate)))
        previous = row
    return previous[-1]


def score(rows):
    by_model = defaultdict(dict)
    references = {}
    for row in rows:
        key, model = row['clip'], row['model']
        ref, hyp = tokens(row['reference']), tokens(row['output'])
        ms = float(row['latency_ms'])
        if not (key and model and ref and math.isfinite(ms) and ms >= 0):
            raise ValueError(f'Invalid row for {key} / {model}')
        if references.setdefault(key, ref) != ref or key in by_model[model]:
            raise ValueError(f'Duplicate or inconsistent reference for {key}')
        by_model[model][key] = errors(ref, hyp), ms
    if not references:
        raise ValueError('No measurements')
    words = sum(map(len, references.values()))
    results = {}
    for model, clips in by_model.items():
        if clips.keys() != references.keys():
            raise ValueError(f'Unpaired clips for {model}')
        counts, timings = zip(*clips.values())
        results[model] = (sum(counts) / words, median(timings),
                          sorted(timings)[math.ceil(.95 * len(timings)) - 1])
    return results


if __name__ == '__main__':
    with open(sys.argv[1], newline='', encoding='utf-8-sig') as file:
        for model, (wer, p50, p95) in score(csv.DictReader(file)).items():
            print(f'{model}   WER {wer:.1%}   median {p50:g} ms   p95 {p95:g} ms')
