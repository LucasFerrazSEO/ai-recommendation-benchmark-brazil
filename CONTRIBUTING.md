**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

You can contribute with a new edition of a market that is already here, with a new market in Brazil or with a correction.

## Before you measure

1. Write the questions and do not change them during the edition. No brand may appear in them;
2. choose the surfaces, the channel, the cities and the number of runs, and use the same design on every surface;
3. follow the [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol);
4. save every answer in full, including refusals. An edition without the stored answers is not accepted.

A `complete` edition has at least two runs per question on each surface. With one run, or with different questions per surface, use `pilot`.

## How to send an edition

1. Create the folder `editions/YYYY-MM-DD-segment/`, with the first day of measurement;
2. copy [`templates/edition.json`](templates/edition.json) and [`templates/cells.csv`](templates/cells.csv) and fill them in;
3. in `cells.csv`, write one row for the edition, one for each surface and, when there are cities, one for each city;
4. in `mention_counts`, write how many answers named each company, from the highest to the lowest, separated by semicolons: `7;4;1`. The names stay with you;
5. leave empty what you did not measure. Never estimate and never write zero in its place;
6. run `python scripts/validate.py`, `python scripts/build.py` and `python -m unittest discover -s tests`;
7. open a pull request and say where the answers are stored.

## What is refused

- Invented, estimated or simulated data, including answers written by a model to imitate another one;
- names of companies or people, in any file or in the pull request;
- data from clients without their written permission;
- an edition made to promote a company, with questions that favor it or without a declared conflict of interest;
- answers obtained against the terms of a platform.

The maintainer may ask for a sample of the stored answers, in private, before accepting an edition. If you work for a company of the market you measured, say so in `conflict_of_interest`, leave the company out of the counts and record how many mentions were left out in `author_company`.

## Corrections

Open an issue with the file, the row and what is wrong. A corrected number is recorded in the [changelog](CHANGELOG.md) with the old value.

By contributing, you agree that the data is published under CC BY 4.0 and the code under the MIT license.
