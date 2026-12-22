# Runnable Python and Rust lab

## Decision provenance

Compare [Python source](examples/decision.py) and [Rust source](examples/decision.rs). Both read five evidence symbols per line and return a recommendation, winning priority, and all fired rule IDs. [Lab setup and fixture details](examples/README.md).

Try `UNYNN`: the seal is unknown, the weight explicitly mismatches, and a manual acceptance is recorded. Both the normal hold rule and the higher-priority release rule fire; neither evidence record is erased. Try `UNYYN` to see the opposed manual records cause a conflict at the top tier.

## Check the evidence table

Run `python3 examples/check.py` with `rustc` on PATH. Both implementations match an independent table on all 243 input assignments and reject malformed input. This validates the finite fixture, not the appropriateness of a real decision policy.

[Go to the worked check](ch03.md#study-section-worked-check) · [Read about evaluating a rule system](ch08.md)
