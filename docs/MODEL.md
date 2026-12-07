# The model

## Pieces

- `N` people, each with a characteristics vector `x_i` (length `d`), and a group label (e.g. party).
- An outside signal `a(t)` (length `k`): the features of what everyone is exposed to at time `t`, such as the moral
  framing of a headline.
- `m` outcome channels per person, e.g. `affect` (feels better or worse), `outgroup_warmth` (warmer or colder
  toward the other group), `motivation` (more or less moved to act, e.g. to vote).

## 1. Immediate response

```
u_i(t)[c] = tanh( x_i^T W_c a(t) + b_c . a(t) )      for each outcome channel c
```

`W_c` (`d x k`) says how each characteristic interacts with each signal feature for channel `c`. This is where the
direction lives: a person high on one trait and low on another can be lifted by a framing that stings their neighbour.
`b_c` is the part of a signal's effect that is the same for everyone (blame cools warmth across the board; a civic
call raises motivation across the board). In Skyrule `W` came from book rules; here both are to be estimated from
survey experiments.

## 2. Spread along relationships

A row-normalised relationship matrix `A` (who listens to whom; homophily makes it mostly within-group). Each step a
person keeps part of their own reaction and takes part from their neighbours (Friedkin-Johnsen form):

```
s(t+1) = (1 - lam) * u(t) + lam * A s(t)
```

`lam = 0` means no social influence; values near 1 mean strong influence. Stubbornness can differ per person.

## 3. Memory

Reactions accumulate and fade:

```
z(t+1) = rho * z(t) + s(t+1)        0 <= rho < 1  (rho is how long a reaction lingers)
```

## 4. Goals (never summed)

Each goal is its own measure, reported per group:

- **well-being** of group `G`: mean `affect` of its members.
- **gap between groups**: difference in mean `outgroup_warmth` change; positive = moving toward understanding,
  negative = moving apart.
- **motivation** of group `G`: mean `motivation` (e.g. intention to vote).
- **spread**: within-group variance (a signal can unite a group or split it).

A message is described by the full table of these per-group values. The code has no function that adds them into one
score, on purpose.

## Relation to the Model Lab

The Model Lab shows 13 alternatives for steps 2 and 3 (bounded confidence, threshold contagion, synchronisation,
etc.). Which one fits real data is an empirical question this project will test.
