Agent tests often cover only the successful path and miss timeouts or bad tool results.

# agent-reliability-chaos

```text
Agent tests often cover only the successful path and miss timeouts or bad tool results.
```

Run the local demo:

```console
python chaos.py transcript.jsonl --seed 4
```

Output from that run:

```text
turns: 4
ok: 2
timeout: 1
invalid: 1
```

This MVP injects deterministic labels into a local JSONL transcript and does not run tools.

Run the test:

```console
python test_chaos.py
```

Python standard library only. No model or network access is required.

What is missing is listed in [ROADMAP.md](ROADMAP.md): provider adapters, retry-policy assertions, and failure traces.
