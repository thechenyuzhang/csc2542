# CSC2542 · When does the safer river crossing change?

Winter 2019 coursework in Topics in Knowledge Representation and Reasoning: AI Automated Planning.

In the [river problem](instance.pddl) the traveler starts alive on the near bank. Reaching the far bank is only half the goal. The traveler must also survive. The [assignment](csc2542w19-a1.pdf) and several domain files show how the answer changes when the same actions acquire different outcomes.

## Compare two policies

Try swimming directly. Then try the rocks, swimming from the island if the rocks leave you there. The table gives the probability of reaching the goal during those attempts, with no retries.

| Probabilistic encoding | Rocks, then island if needed | Direct swim |
| --- | ---: | ---: |
| [Original probabilities](old_river.prob.pddl) | 0.650 | 0.500 |
| [Repeated outcome branches](river.multiprob.pddl) | 0.650 | 0.500 |
| [Revised rock probabilities](river.prob.pddl) | 0.495 | 0.500 |

In the original domain the rocks succeed immediately with probability 0.25. They lead to the island with probability 0.50 and the subsequent swim succeeds with probability 0.80. This gives `0.25 + 0.50 × 0.80 = 0.65`. In the revised domain both the immediate crossing and the island branch have probability 0.275. The result falls just below the direct swim.

## Reproduce the arithmetic

```sh
python3 check_river.py
```

The [offline comparison](check_river.py) reads the actual probability literals, groups repeated branches and uses decimal arithmetic. For example, five separate direct-swim successes of 0.1 sum to 0.5. The remaining mass does not count as a success in this calculation. The script assumes the supplied preconditions and unconditional effects. It checks these two policies only.

## Other formulations

[Deterministic river](river.pddl) makes the direct swim fatal. The [fully observable nondeterministic version](river.fond.pddl) instead permits a return to the near bank. A policy that retries raises a different question about eventual progress and fairness. The probabilities above do not apply to that formulation.

The repository includes two planner distributions. See the bundled [PRP 0.4 notes](PRP/README) and [ProbPRP tree’s README](ProbPRP/README) for usage and attribution. Building either planner is unnecessary for the table.
