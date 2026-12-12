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

## How it works

`chaos.py` reads one JSON object per transcript line and uses the seed to assign each turn a repeatable outcome. User and assistant rows can become `ok` or `timeout`; tool rows can also become `invalid`. The command prints totals for all three outcomes, giving a test fixture a controlled mix of normal and failed turns without executing a tool.

Run the test:

```console
python test_chaos.py
```

Python standard library only. No model or network access is required.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
