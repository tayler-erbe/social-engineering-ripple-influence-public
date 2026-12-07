# Where this came from: Skyrule

Skyrule is a relationship app that uses astrology as its lens. Its core question was: *when the sky changes, who in
your circle does it touch, and what might it mean between you?* Answering that properly required a model that is not
really about astrology at all. It is about **a shared outside signal acting on a network of different people**.

## What was built

1. **A person's state.** Each person has a fixed profile (their natal chart). Each day the planets' positions are the
   outside signal. Rules taken from traditional astrology books (each one traced to a book page) say how a given
   position affects a given kind of profile, in which direction, and how strongly. Result: a daily state per person,
   per area of life.
2. **A pair's dynamic.** Two people's states plus how their profiles fit (synastry) give the dynamic between them, for
   each goal separately.
3. **One value per goal, never one total.** Love, work, family and friendship each get their own number. A single
   compatibility score was ruled out on purpose: it hides who is helped and who is hurt.
4. **The network.** Effects spread through a person's circle; the same sky can push one person up and their partner
   down on the same day. This "sky as a field on a network" view is what the Model Lab explores.
5. **Time shape.** Effects rise and fade around their peak instead of switching on and off.
6. **Discipline.** Every weight is marked provisional until calibrated; rules are released one by one after review;
   tests prove the engine does what the specification says; all test people are fabricated.

## What carried over

- The three-level structure (person, pair or group, goal).
- Refusing a single combined score.
- Direction matters: the same signal can move two people in opposite directions.
- Spread along relationships, and memory over time.
- Traceability: every effect should point back to its source (a book page there; a dataset and study here).
- Provisional weights until calibrated against data.

## What changes here

The characteristics, the signal and the response rules are no longer astrological. They come from public social
science: personality and values measures, measured reactions to message framing, and public opinion data. That makes
the model testable against real outcomes, which is the point of making it public.
