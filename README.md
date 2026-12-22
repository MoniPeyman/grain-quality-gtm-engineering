# Which segment first? A fictional go-to-market case

This repository shows a method on an invented case: choosing a first customer segment for an energy-monitoring tool for office buildings. An earlier project at this address is now private.

**Every company, number and rating is invented. The code and text were built with AI assistance.**

[Live demo](https://monipeyman.github.io/grain-quality-gtm-engineering/demo/)

## The problem

Three segments could buy the tool. A small team can only pursue one first.

## Method

1. Rate each segment on four criteria, and write down the assumption behind it.
2. Weight the criteria and rank the segments.
3. Check whether the top choice survives changes to the weights.
4. Order accounts by buying signal, size and whether a contact is known.
5. Decide the next step per account. Nothing is sent automatically.

## Result on the invented data

Co-working operators rank first on balanced priorities. Property managers lead if the size of the problem matters most. This says nothing about the real market.

## Limits

The ratings are guesses until interviews test them. There is no live data, CRM or outreach integration.

## Run

```
python3 src/score.py
python3 -m unittest discover -s tests
python3 build.py
```
