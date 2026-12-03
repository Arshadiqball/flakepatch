# flakepatch

A code edit is kept only when the failure is real, not a flake.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `flakoracle` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_flakepatch.py
```
