# Manthropic Labs

Three small experiments for people building voice interfaces. These are standalone prototypes. The commercial Hearly app has a separate codebase.

## 01 · Insert text without losing the destination

Open [index.html](index.html) locally. Select a word in the brief, then click **Insert sample**. Only the selection changes. For dictation, use a browser with Web Speech support on localhost and allow microphone access. Audio may be processed by the browser vendor.

The code captures the target, selection and original value *before* recognition starts. If you edit the target while waiting, it discards the result. Try moving to the other field while speaking. The result still belongs to the original field. This prototype works inside the page only.

## 02 · Visualize a target

Use the two **Point to** buttons. The cursor moves between DOM coordinates using a quintic easing function with zero speed and acceleration at both ends. The destination is supplied by the user. There is no AI inference, device control or automatic clicking. Reduced Motion skips interpolation.

## 03 · Score speech recognition runs

Run locally with Python 3.9 or later, without third-party dependencies.

```sh
python3 -m unittest
python3 benchmark.py example.csv
```

[example.csv](example.csv) contains **synthetic fixtures**. Replace them with paired measurements for the same clips. Use one row per model and clip, and measure latency from the end of speech until final text is ready. Keep device, network and language mix constant. Compare cold and warm runs separately.

Word error rate is the total number of word insertions, deletions and substitutions divided by the total reference word count. Accents remain significant. Case and punctuation except apostrophes are ignored. The script reports median and nearest-rank p95 latency. With only two clips p95 is simply the maximum. No vendor performance is implied.

[NotchKit](https://github.com/Rizzo567/notch-kit) · [Hearly design notes](https://github.com/Rizzo567/hearly) · MIT
