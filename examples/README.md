# Decision provenance in a fictional parcel inspection system

This original model demonstrates why a decision record should distinguish observed facts, rules that fired, and the final recommendation. It is not a reconstruction of any system in the book.

Represent the evidence in order: seal intact, weight matches, manual acceptance, manual rejection, and damaged package. Values are U (unknown), N (observed no), or Y (observed yes). Unknown is neither yes nor no. Never turn a missing weight reading into a recorded mismatch.

1. Recommend release when both the seal and weight pass. Priority 1.
2. Recommend holding the parcel when either check explicitly fails. Priority 1.
3. A recorded manual acceptance recommends release. Priority 2.
4. A recorded manual rejection recommends holding. Priority 2.
5. Observed damage recommends holding. Priority 2.

All fired rules remain visible. At the highest fired priority, recommendations for both outcomes give CONFLICT, not whichever rule appeared first. No fired rules gives REVIEW. This arbitrary precedence policy is for a toy model; use explicit authorization, audit retention and conservative control policies in real operational systems.

Run `python3 examples/check.py` from the repository root. The test compiles Rust with warnings denied and compares both command-line programs with an independent case-class oracle over all 243 three-valued assignments. Try adding a higher-priority "second inspection required" rule. Explain how that changes (or does not change) the original evidence and lower-priority trace.
