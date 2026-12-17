# CSC2542 · When is the longer crossing worth it?

On the [river assignment](csc2542w19-a1.pdf), my first question is whether an extra chance to swim from an island makes the rocks worth trying. In one encoding the detour wins by **15 percentage points**. In another it loses by **half a point**.

The [goal](instance.pddl) requires the traveler to reach the far bank alive. This comparison comes from Winter 2019 coursework in knowledge representation and automated planning.

## Compare two policies

Try swimming directly. Then try the rocks, swimming from the island if the rocks leave you there. The table gives the probability of reaching the goal during those attempts, with no retries.

| Probabilistic encoding | Rocks, then island if needed | Direct swim |
| --- | ---: | ---: |
| [Original probabilities](old_river.prob.pddl) | 0.650 | 0.500 |
| [Repeated outcome branches](river.multiprob.pddl) | 0.650 | 0.500 |
| [Revised rock probabilities](river.prob.pddl) | 0.495 | 0.500 |

In the original domain the rocks succeed immediately with probability 0.25. They lead to the island with probability 0.50 and the subsequent swim succeeds with probability 0.80. This gives `0.25 + 0.50 × 0.80 = 0.65`. In the revised domain both the immediate crossing and the island branch have probability 0.275. The result falls just below the direct swim.

## What would change the choice?

Try an extra assumption outside the PDDL files. Award one point for crossing alive and charge `c` points for each attempted action, even on failure.

In the original domain, the rocks require a second action half the time. Their expected score is `0.65 − 1.5c`. Swimming directly scores `0.50 − c`. The two tie at **0.30 points per action**. Above that cost I would swim directly, even though the original survival probabilities are unchanged.

## Reproduce the arithmetic

```sh
python3 check_river.py
```

The [offline comparison](check_river.py) reads the actual probability literals, groups repeated branches and uses decimal arithmetic. For example, five separate direct-swim successes of 0.1 sum to 0.5. The remaining mass does not count as a success in this calculation. The script assumes the supplied preconditions and unconditional effects. It checks these two policies only.

<details>
<summary>Deterministic and nondeterministic versions, planner credits</summary>

[Deterministic river](river.pddl) makes the direct swim fatal. The [fully observable nondeterministic version](river.fond.pddl) instead permits a return to the near bank. A policy that retries raises a different question about eventual progress and fairness. The probabilities above do not apply to that formulation.

The repository includes two planner distributions. See the bundled [PRP 0.4 notes](PRP/README) and [ProbPRP tree’s README](ProbPRP/README) for usage and attribution. Building either planner is unnecessary for the table.

</details>
