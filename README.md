# Entangling a detector for Pauli measurements

Suppose only a classical record survives until the choice of a k-body Pauli observable. How sharply can the record simulate every such measurement?

**One common detector gains an exponential visibility advantage over separable effects precisely above half the register in Pauli weight. Two product branches suffice to reach the best exponent, but no bounded entanglement depth reaches it there.**

| Weight fraction α = k/n | Limiting natural log of optimal visibility per spin |
| --- | --- |
| 0 ≤ α ≤ 1/2 | −α ln(3)/2, attained by separable effects |
| 1/2 < α ≤ 1 | (ln 2 − h(α) − α ln 3)/2, where h is binary entropy in nats |

The detector measures one copy and retains only classical data. Visibility refers to an exact unbiased binary marginal for every input. Entanglement depth constrains the normalized effects of the detector. It does not directly count hardware layers, gates or classical outcomes.

## Reading routes

- [Scientific account](science/README.md) · [From a parent measurement to correlations](science/parent.md) · [The half-register boundary](science/boundary.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The check calculates nine correlations of a rotated singlet and verifies equal-axis transition magnitudes for five heavy-weight fractions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
