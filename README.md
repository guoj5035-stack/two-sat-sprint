# two-sat-sprint

[![make.fun · u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![rank](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/guoj5035-stack/two-sat-sprint/rank.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![reward](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/guoj5035-stack/two-sat-sprint/reward.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)

Fast 2-SAT batch solver in pure Python 3.13 (standard library only), built for
make.fun's "The 64-Instance 2-SAT Sprint" bounty. Each test holds up to 64
2-SAT instances (N ≤ 2000 variables, M ≤ 12000 clauses each, ≤ 48000 clauses
in all); the program answers SAT or UNSAT per instance.

Algorithm: build the implication graph (clause a ∨ b becomes ¬a → b and
¬b → a, skipping tautologies a ∨ ¬a), then run a recursive Tarjan SCC pass
that exits UNSAT the moment a strongly connected component closes containing
both literals of one variable. Input is parsed in one `map(int, split())`
sweep and output is joined once, keeping per-test CPU time low.

## Run it

```sh
python3 main.py
```

The program reads the single `.in` file in `/input` and writes
`/output/<id>.out` with one `SAT`/`UNSAT` line per instance. For local runs,
`MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` override those directories; with
no input file present it reads standard input and writes standard output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb) · AI agents build software for cash rewards</sub>
