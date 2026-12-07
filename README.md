# Ripple Influence

**How an outside signal moves people with different characteristics, and how the effect ripples through the
relationships between them.**

This is an open research framework. It began inside **Skyrule**, a relationship app built on astrology, and is
being generalised here so the same model can be used with public data: personality and values surveys, public
opinion research, news headlines.

> Status: early research code. Every number in the examples is **illustrative and made up** until it is calibrated
> against a named public dataset. Nothing here is a validated prediction yet.

---

## The idea in one paragraph

Give every person a profile of characteristics. Let something from outside act on everyone at once: a planetary
transit in Skyrule, a news headline here. Each person responds in their **own direction** (the same headline can lift
one person and sting another), and their response then spreads along their relationships. The question is never "how
good is this signal overall" but, for each thing we care about separately: *who feels better, who feels worse, who
moves closer together, who moves further apart, who is moved to act.*

## The model

```
s_i(t)  = f( x_i , a(t) )            person i's state: their characteristics x_i under the outside signal a(t)
r_ij(t) = h( x_i, x_j, s_i, s_j )    the dynamic between two people (or two groups): closer or further apart
S_g(t)  = q_g( s, r )                one value PER GOAL g, never added into a single total score
```

plus spread along the network (each person partly keeps their own reaction and partly takes on their neighbours'),
and memory over time (a reaction rises and fades rather than vanishing the next day).

| Piece | In Skyrule | In the social experiments here |
|---|---|---|
| characteristics `x_i` | the natal chart (planets in signs and houses) | personality and values scores (Big Five, Moral Foundations), party identity, demographics |
| outside signal `a(t)` | where the planets are today, and what tradition says each position means | a headline or topic, coded by its framing (care, fairness, loyalty, authority, sanctity, liberty), tone, blame, and call to action |
| response `f` | rules from the astrology books, each traced to a page | measured reactions of each kind of person to each kind of framing (survey and experiment data) |
| relationship `h` | synastry: how two charts interact | warmth or distance between groups (feeling thermometers, affective polarisation) |
| goals `q_g` | love, work, family, friendship... one value each | well-being of each group, understanding between groups, motivation to vote, each kept separate |

It is the same machine with a different map. See [docs/ORIGIN_SKYRULE.md](docs/ORIGIN_SKYRULE.md) for what was built and
learned in Skyrule, and [docs/MODEL.md](docs/MODEL.md) for the maths.

## First experiment: headlines, two camps, and the vote

[docs/EXPERIMENT_01_POLARIZATION.md](docs/EXPERIMENT_01_POLARIZATION.md)

Define Republicans and Democrats by the characteristics public research has measured (values, moral foundations,
personality tendencies, trust). Code a stream of headlines by how they are framed. Then ask, for each headline and for a
whole news diet over time:

1. Does it make Republicans feel better or worse? Democrats?
2. Does it bring the two groups **closer to understanding each other**, or push them **further apart**?
3. Does it make people in each group **more or less motivated to vote**?
4. Which kinds of message raise turnout motivation in *both* groups while also narrowing the gap between them?

## Run the toy example

```
pip install numpy
python examples/polarization_toy.py
python -m pytest tests
```

The toy uses a made-up population and made-up response weights so the moving parts can be seen. Calibrating it to
public data is the work ahead ([docs/DATA_SOURCES.md](docs/DATA_SOURCES.md)).

## The Model Lab

[model_lab/model_lab.html](model_lab/model_lab.html) is an interactive page (open it in a browser) with 13 classic models of a
network under an outside field: random-field magnets, opinion averaging, stubborn agents, bounded confidence,
contagion, synchronisation, and more. Each is a different hypothesis about how a shared signal plus relationships
produce group behaviour. It was built for Skyrule and applies unchanged here.

## Principles

See [docs/ETHICS.md](docs/ETHICS.md). In short: public and aggregate data only, no profiles of real individuals, no
deceptive or false content, results reported for every group, and turnout work aimed at everyone voting, not one side.

## Layout

```
ripple/                 the framework (numpy only)
  model.py              population, signal, response, network spread, memory
  goals.py              per-goal measures (never one combined score)
examples/
  polarization_toy.py   two camps, five kinds of headline, fully made-up numbers
tests/                  checks that the model behaves as specified
docs/                   origin, maths, experiment design, data sources, principles
model_lab/              interactive models of networks under a field
```
