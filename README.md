# Recombinator

Open [index.html](index.html) in a browser to explore commander pairings in the original application. [deck-recombinator.html](deck-recombinator.html) is an earlier version with different embedded data. Both are preserved. The research does not update the application or PreCon League.

Start with the [research guide](research/README.md) or [project manifest](research/manifest.json). The [acceptance record](research/acceptance.json) identifies the historical inputs to [integration #6](https://github.com/swestdahl/recombinator/pull/6). For a new analysis resolve GitHub main to a full commit and record it alongside the dataset versions.

Run `python3 -B research/verify.py` from a clean checkout with Python 3.12 and Node on PATH. The offline check uses temporary directories for rebuilds. Without Node it skips JavaScript checks. The original AAA PDF requires a separate source check. See [XRA-003](research/XRA-003.md) for cross-project checks and limits.
