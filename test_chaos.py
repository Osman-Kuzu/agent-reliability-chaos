import runpy


module = runpy.run_path("chaos.py")
transcript = module["load"]("transcript.jsonl")
first = module["inject"](transcript, 4)
assert first == module["inject"](transcript, 4)
assert sum(first.values()) == len(transcript)
assert set(first) == {"ok", "timeout", "invalid"}
print("chaos test passed")
