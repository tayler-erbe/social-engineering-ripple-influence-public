# Experiment 01: headlines, two camps, and the vote (design notes)

## Question

Given what public research has measured about Republicans and Democrats (their values, moral foundations, personality
tendencies, trust and media habits), can we predict, for a given kind of headline or topic:

1. which way each group's **feelings** move (better or worse), and how strongly;
2. whether the two groups move **toward understanding** each other or **further apart**;
3. whether each group becomes **more or less motivated to vote**;
4. and, over a whole news diet across weeks, where each group ends up?

And then: **which kinds of message raise motivation to vote in both groups while narrowing the gap between them?**

## Mapping onto the model

| Model piece | Here |
|---|---|
| characteristics `x_i` | Moral Foundations scores (care, fairness, loyalty, authority, sanctity, liberty), Big Five, party identity and strength, political interest, trust in institutions |
| signal `a(t)` | each headline coded on: moral framing (the six foundations), tone (hopeful vs threatening), out-group blame, topic, call to civic action, source |
| response `W` | estimated from survey experiments in which people of known profile rate framed messages |
| relationships `A` | mostly within-group (homophily), with a tunable share of cross-group ties |
| goals | well-being per group; out-group warmth gap; turnout motivation per group; within-group spread |

## Steps

1. **Profiles.** Build a synthetic population whose trait distributions match published survey marginals for each
   group (no individual records are used or produced).
2. **Code headlines.** Score a public headline corpus on the framing features (hand-coded sample first, then a
   classifier checked against the hand codes).
3. **Estimate `W`.** Fit per-channel response weights from public survey-experiment data on message framing and
   emotional reaction. Report uncertainty.
4. **Validate.** Predict known shifts (e.g. feeling-thermometer and turnout-intention changes in panel waves around
   news events) that were not used for fitting. Pre-register the predictions before looking.
5. **Simulate.** Run single headlines and multi-week news diets through spread and memory; report every goal for every
   group.
6. **Search.** Look for message types that lift turnout motivation in both groups and do not widen the gap.

## What would count as success

- Predicted direction of feeling change per group matches held-out data clearly better than a baseline that ignores
  characteristics.
- The model correctly ranks which framings widen vs narrow the warmth gap.
- Results stated with intervals, per group, and with the failures shown.

## Starting hypotheses (to be tested, not assumed)

- Framings that appeal to several moral foundations at once reach both groups better than single-foundation framings.
- Out-group blame raises motivation but widens the gap; shared-stakes framing may raise motivation with less widening.
- Hopeful civic calls raise turnout intention more evenly across groups than threat-based ones.

## Out of scope

- Any targeting or profiling of real individuals.
- Generating or testing false or deceptive content.
- Optimising for one party's advantage.
