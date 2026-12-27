**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# AI Recommendation Benchmark Brazil

[![Data: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25694111.svg)](https://doi.org/10.5281/zenodo.25694111) [![validate](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil/actions/workflows/validate.yml)

An open dataset on **what AI assistants answer when someone in Brazil asks which company to hire**. Each edition covers one market on one date, across ChatGPT, Claude, Gemini, Perplexity and Google AI Mode, and every edition uses the same columns.

The data shows how many answers named a company, how many different companies appeared, how concentrated the mentions were and what types of source were cited. No company or person is named.

Created and maintained by Lucas Ferraz, SEO and Generative Engine Optimization specialist in Brazil, with data under CC BY 4.0 and code under the MIT license. To cite it, use the DOI [10.5281/zenodo.25694111](https://doi.org/10.5281/zenodo.25694111), which always leads to the latest version, or **Cite this repository** on GitHub (`CITATION.cff`).

![59 of 160 insurance brokers were named only once in 91 valid answers](assets/mentions.en.svg)

## Contents

- [Results by edition](#results-by-edition)
- [How to read the numbers](#how-to-read-the-numbers)
- [At a glance](#at-a-glance)
- [Files](#files)
- [How the answers were measured](#how-the-answers-were-measured)
- [What can be compared](#what-can-be-compared)
- [Limitations](#limitations)
- [Repeat the measurement](#repeat-the-measurement)
- [Next editions](#next-editions)
- [Contributing](#contributing)
- [Related repositories](#related-repositories)

## Results by edition

<!-- summary:start -->
| Segment | Date | Channel | Valid answers | Answers naming a company | Distinct companies | Mentions | Companies that hold half of the mentions |
|---|---|---|---|---|---|---|---|
| [Law firms (pilot)](editions/2026-09-21-law-firms/edition.json) | 2026-09-21 | browser | 5 of 5 | 5 of 5 | 24 | 29 | n/a |
| [GEO agencies](editions/2026-10-01-geo-agencies/edition.json) | 2026-10-01 | browser | 28 of 30 | 28 of 28 | 41 | 156 | 6 |
| [Insurance brokers](editions/2026-10-05-insurance-brokers/edition.json) | 2026-10-05 | browser | 91 of 100 | 87 of 91 | 160 | 470 | 29 |
| [Website creation](editions/2026-11-13-website-creation/edition.json) | 2026-11-13 | API | 48 of 48 | 44 of 48 | 89 | 201 | 22 |
<!-- summary:end -->

The editions were not measured the same way, so this table is an index and not a ranking of markets. The law firm pilot had one run per surface.

## How to read the numbers

- On 2026-10-05, 87 of 91 valid answers named at least one insurance broker, and 160 different brokers appeared. The most named one got 26 of the 470 mentions;
- on 2026-10-01, the 28 valid answers about GEO agencies named 41 agencies, and 6 of them held half of the 156 mentions;
- on 2026-11-13, 44 of 48 answers named someone to build a website. The 4 answers without a name came from Claude, in 12 runs.

These sentences describe those answers on those dates. They do not explain why a company was named and do not predict the next answer.

<!-- surfaces:start -->
### GEO agencies, 2026-10-01

| Surface | Valid answers | Answers naming a company | Distinct companies | Companies per answer | Most named company, share of mentions |
|---|---|---|---|---|---|
| ChatGPT | 6 of 6 | 6 of 6 | 7 | 4.7 | 21.4% (6 of 28) |
| Claude | 6 of 6 | 6 of 6 | 16 | 6.3 | 15.8% (6 of 38) |
| Gemini | 4 of 6 | 4 of 4 | 15 | 6.3 | 16.0% (4 of 25) |
| Google AI Mode | 6 of 6 | 6 of 6 | 17 | 5.5 | 12.1% (4 of 33) |
| Perplexity | 6 of 6 | 6 of 6 | 16 | 5.3 | 15.6% (5 of 32) |

### Insurance brokers, 2026-10-05

| Surface | Valid answers | Answers naming a company | Distinct companies | Companies per answer | Most named company, share of mentions |
|---|---|---|---|---|---|
| ChatGPT | 20 of 20 | 18 of 20 | 45 | 4.8 | 7.4% (7 of 95) |
| Claude | 20 of 20 | 18 of 20 | 49 | 4.4 | 4.6% (4 of 87) |
| Gemini | 11 of 20 | 11 of 11 | 41 | 6.8 | 10.7% (8 of 75) |
| Google AI Mode | 20 of 20 | 20 of 20 | 55 | 5.1 | 10.8% (11 of 102) |
| Perplexity | 20 of 20 | 20 of 20 | 51 | 5.6 | 7.2% (8 of 111) |

### Website creation, 2026-11-13

| Surface | Valid answers | Answers naming a company | Distinct companies | Companies per answer | Most named company, share of mentions |
|---|---|---|---|---|---|
| ChatGPT | 12 of 12 | 12 of 12 | 17 | 2.5 | 10.0% (3 of 30) |
| Claude | 12 of 12 | 8 of 12 | 43 | 5.3 | 4.7% (3 of 64) |
| Gemini | 12 of 12 | 12 of 12 | 38 | 5.8 | 5.8% (4 of 69) |
| Perplexity | 12 of 12 | 12 of 12 | 23 | 3.2 | 7.9% (3 of 38) |
<!-- surfaces:end -->

A share of mentions based on a few answers changes a lot with one more run. Read it together with the counts in parentheses.

## At a glance

| | |
|---|---|
| What it is | Dataset of AI recommendations in Brazil, by market and date, in a single format |
| Who it is for | Researchers, journalists, SEO and GEO professionals and companies that want a reference with counts and dates |
| Problem it solves | Studies of AI recommendations that use different columns, hide the number of runs or leave out Brazil |
| What it includes | 4 editions, 183 runs, 172 valid answers, CSV and JSON, dictionary, JSON Schema, validator and tests |
| Requirements | None to use the data. Python 3.9 or later for the scripts, without other packages |
| Languages | Questions asked in Brazilian Portuguese. Documentation in English, Brazilian Portuguese and Spanish |
| Limitations | Few runs per edition and a sample that does not represent the country. See [Limitations](#limitations) |
| License | Data CC BY 4.0, code MIT |
| Author | Lucas Ferraz |

## Files

| File | Content |
|---|---|
| [`data/benchmark.csv`](data/benchmark.csv) | Every edition, with a row for the total, one per surface and one per city |
| [`data/benchmark.json`](data/benchmark.json) | The same rows, plus the questions, surfaces and limitations of each edition |
| [`data/dictionary.csv`](data/dictionary.csv) | Meaning of each column and of an empty field |
| [`editions/`](editions) | Raw counts and method of each edition |
| [`schema/edition.schema.json`](schema/edition.schema.json) | JSON Schema of `edition.json` |
| [`docs/verification.md`](docs/verification.md) | How each number was checked against its source |
| [`checksums.sha256`](checksums.sha256) | SHA-256 of the data files |

Load only the total of each edition with Python:

```python
import csv

with open("data/benchmark.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        if row["breakdown"] == "edition":
            print(row["segment"], row["date_end"], row["runs_valid"], row["distinct_companies"])
```

An empty field means that the data was not measured. It never means zero.

## How the answers were measured

1. Fixed questions, in the voice of a customer and without any brand, are asked in a new conversation for each run;
2. a fixed text asks the assistant to ignore memory and personalization, except in Google AI Mode;
3. a company counts once per answer, when the answer offers it as an option to hire. Marketplaces, website builders and names cited only as a source do not count in the website edition. In the insurance edition, digital brokers count;
4. refusals and incomplete answers leave the denominator and stay in `runs_invalid`;
5. source types come from the domains recorded in each answer, with the public list of the [study on sources cited by AI](https://github.com/LucasFerrazSEO/seo-geo-studies/tree/main/studies/2026-11-sources-ai-cites).

The exact questions, the channel, the model when known and the session of each surface are in `edition.json`.

## What can be compared

The `comparability_group` column is built from the channel, surfaces, models, runs, type of question, places and counting rule. **Two editions can be compared only when the group is the same.** No pair of the current editions meets this rule.

Inside an edition, surfaces can be read side by side when `comparable_within_edition` is `yes`. In the law firm pilot it is `no`, because the surfaces received different questions.

## Limitations

- **Few runs.** The largest edition has 100, and some surfaces have fewer than 12 valid answers;
- **answers vary.** The same question may bring other companies minutes later;
- **the sample is not representative.** Questions, cities and markets were chosen by the author, and nothing here describes Brazil as a whole;
- **one day per edition.** There is no trend to read yet;
- **the author works in this field.** Lucas Ferraz SEO, the author's agency, competes in two of the four markets. It is left out of the counts, and each edition says how many times that happened;
- **model not recorded in the browser.** Three editions have no model name, because it was not written down at the time;
- **API is not the app.** The website edition used APIs, whose answers may differ from the ones people see.

No number here can be used to promise that an AI will recommend a company.

## Repeat the measurement

1. Copy the questions of an edition, or choose others in [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia);
2. follow the [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol) for the session, the runs and the refusals;
3. keep the full answers and classify them one by one;
4. fill in the [templates](templates) and run the validator:

```bash
python scripts/validate.py editions/2026-10-05-insurance-brokers
python scripts/build.py
python -m unittest discover -s tests
```

## Next editions

The plan is one market at a time: a new measurement of law firms with the full design, then dentists, doctors, physical therapists, accountants and nutritionists. An edition enters only after it is measured and checked, so there is no promised date.

## Contributing

You can send a new edition of a market or a market that is not here. [CONTRIBUTING.md](CONTRIBUTING.md) explains the rules, which include declaring conflicts of interest and never sending company names.

## Related repositories

- [seo-geo-studies](https://github.com/LucasFerrazSEO/seo-geo-studies): the complete studies, with DOI, behind three of the four editions;
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): how to measure recommendation and citation by AI;
- [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia): fixed questions by market;
- [seo-geo-skills](https://github.com/LucasFerrazSEO/seo-geo-skills): SEO and GEO skills for Claude Code, one of them to record AI visibility rounds.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

Data and documentation under [CC BY 4.0](LICENSE). Code (`scripts/`, `tests/` and the JSON Schema) under the [MIT license](LICENSE-CODE).
