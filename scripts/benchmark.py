"""Shared rules of the benchmark: read editions, validate them, derive metrics.

Standard library only. An edition is a folder in editions/ with two files:
edition.json (how it was measured) and cells.csv (raw counts, never names).
"""
import csv
import datetime
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SOURCE_TYPES = [
    "government", "professional_body", "press", "directory_or_marketplace",
    "ranking_list", "social_or_forum", "video", "author_site", "other_site",
]
SRC_COLUMNS = ["src_" + t for t in SOURCE_TYPES]
CELL_COLUMNS = [
    "edition_id", "breakdown", "surface", "scope", "runs_total", "runs_valid",
    "runs_invalid", "responses_with_recommendation", "responses_without_name",
    "mention_counts", "responses_with_source",
] + SRC_COLUMNS
BENCHMARK_COLUMNS = [
    "edition_id", "segment", "status", "date_start", "date_end", "breakdown",
    "surface", "channel", "model", "scope", "prompt_intent", "prompts",
    "runs_per_prompt", "runs_total", "runs_valid", "runs_invalid",
    "responses_with_recommendation", "responses_without_name",
    "pct_with_recommendation", "mentions", "companies_per_valid_response",
    "distinct_companies", "top_company_mentions", "top_company_share_pct",
    "companies_for_half_of_mentions", "hhi", "responses_with_source",
] + SRC_COLUMNS + ["comparable_within_edition", "comparability_group", "source_doi"]

SURFACES = {"chatgpt", "claude", "gemini", "google_ai_mode", "google_aio", "perplexity"}
CHANNELS = {"browser", "app", "api"}
INTENTS = {"recommend_provider", "list_best"}
STATUSES = {"complete", "pilot"}
BREAKDOWNS = {"edition", "surface", "city"}
# Below this number of valid answers a concentration figure says nothing.
MIN_VALID_FOR_CONCENTRATION = 3
COUNTS = ["runs_total", "runs_valid", "runs_invalid",
          "responses_with_recommendation", "responses_without_name"]


def edition_dirs(root=ROOT):
    return sorted(p for p in (Path(root) / "editions").iterdir() if p.is_dir())


def load_edition(folder):
    folder = Path(folder)
    meta = json.loads((folder / "edition.json").read_text(encoding="utf-8"))
    with open(folder / "cells.csv", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames
        cells = list(reader)
    return meta, header, cells


def number(text):
    """Empty means not measured. It is never read as zero."""
    return None if text in ("", None) else int(text)


def vector(text):
    return [int(part) for part in text.split(";")] if text else []


def comparability_group(meta):
    """Two editions share a group only when they were measured the same way."""
    if meta["status"] != "complete" or not meta["same_prompts_across_surfaces"]:
        return ""
    surfaces = "+".join(sorted(s["surface"] for s in meta["surfaces"]))
    channels = "+".join(sorted({s["channel"] for s in meta["surfaces"]}))
    models = "+".join(sorted(s["model"] for s in meta["surfaces"] if s["model"]))
    intents = "+".join(sorted(p["intent"] for p in meta["prompts"]))
    scope = "cities:" + "+".join(sorted(meta["cities"])) if meta["cities"] else "national"
    parts = [channels, surfaces, models or "model-not-recorded",
             "runs:%d" % meta["runs_per_prompt"], intents, scope, meta["counting_rule"]]
    return "|".join(parts)


def _is_date(text):
    try:
        datetime.date.fromisoformat(text)
        return True
    except (TypeError, ValueError):
        return False


def validate_meta(meta, folder_name):
    errors = []
    required = [
        "edition_id", "segment", "segment_name", "country", "status", "date_start",
        "date_end", "cities", "prompts", "surfaces", "runs_per_prompt",
        "same_prompts_across_surfaces", "neutralization", "counting_rule",
        "classification", "raw_answers_kept", "names_checked", "author_company",
        "contributor", "conflict_of_interest", "source", "limitations",
    ]
    missing = [key for key in required if key not in meta]
    if missing:
        return ["edition.json: missing " + ", ".join(missing)]
    if meta["edition_id"] != folder_name:
        errors.append("edition_id must be the folder name")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+", meta["edition_id"]):
        errors.append("edition_id must look like 2026-10-05-insurance-brokers")
    if meta["status"] not in STATUSES:
        errors.append("status must be complete or pilot")
    dates_ok = _is_date(meta["date_start"]) and _is_date(meta["date_end"])
    if not dates_ok:
        errors.append("date_start and date_end must be YYYY-MM-DD")
    elif not meta["date_start"] <= meta["date_end"]:
        errors.append("date_start is after date_end")
    elif meta["date_end"] > (datetime.date.today() + datetime.timedelta(days=1)).isoformat():
        errors.append("date_end is in the future")
    for prompt in meta["prompts"]:
        if prompt.get("intent") not in INTENTS:
            errors.append("unknown prompt intent: %r" % prompt.get("intent"))
        if not prompt.get("text"):
            errors.append("prompt without text")
    if not meta["prompts"]:
        errors.append("no prompt declared")
    seen = set()
    for item in meta["surfaces"]:
        if item.get("surface") not in SURFACES:
            errors.append("unknown surface: %r" % item.get("surface"))
        if item.get("channel") not in CHANNELS:
            errors.append("unknown channel: %r" % item.get("channel"))
        if item.get("channel") == "api" and not item.get("model"):
            errors.append("API surface needs the model id")
        if item.get("surface") in seen:
            errors.append("surface declared twice: %s" % item.get("surface"))
        seen.add(item.get("surface"))
    if meta["raw_answers_kept"] is not True:
        errors.append("raw answers must be kept by the contributor")
    if not str(meta["conflict_of_interest"]).strip():
        errors.append("conflict_of_interest must be declared, even if it is 'none'")
    if not str(meta["contributor"]).strip():
        errors.append("contributor is empty")
    if not meta["limitations"]:
        errors.append("limitations is empty")
    return errors


def validate_cells(meta, header, cells):
    errors = []
    if header != CELL_COLUMNS:
        return ["cells.csv: columns differ from templates/cells.csv"]
    declared = {s["surface"] for s in meta["surfaces"]}
    keys = set()
    for line, row in enumerate(cells, start=2):
        where = "cells.csv line %d: " % line
        if None in row or None in row.values():
            errors.append(where + "wrong number of columns")
            continue
        try:
            values = {name: number(row[name]) for name in COUNTS + ["responses_with_source"] + SRC_COLUMNS}
            counts = vector(row["mention_counts"])
        except ValueError:
            errors.append(where + "only whole numbers are accepted, no names")
            continue
        if any(v is not None and v < 0 for v in values.values()):
            errors.append(where + "negative number")
        if row["edition_id"] != meta["edition_id"]:
            errors.append(where + "edition_id differs from edition.json")
        if row["breakdown"] not in BREAKDOWNS:
            errors.append(where + "unknown breakdown")
        if row["surface"] != "all" and row["surface"] not in declared:
            errors.append(where + "surface not declared in edition.json")
        if (row["breakdown"] == "surface") != (row["surface"] != "all"):
            errors.append(where + "breakdown and surface do not match")
        if row["breakdown"] == "city" and row["scope"] not in meta["cities"]:
            errors.append(where + "city not declared in edition.json")
        if row["breakdown"] != "city" and row["scope"] != "all":
            errors.append(where + "scope must be all outside the city breakdown")
        key = (row["breakdown"], row["surface"], row["scope"])
        if key in keys:
            errors.append(where + "repeated row")
        keys.add(key)
        if any(values[name] is None for name in COUNTS):
            errors.append(where + "run counts cannot be empty")
            continue
        if values["runs_valid"] + values["runs_invalid"] != values["runs_total"]:
            errors.append(where + "valid + invalid differs from total")
        if (values["responses_with_recommendation"] + values["responses_without_name"]
                != values["runs_valid"]):
            errors.append(where + "with + without recommendation differs from valid")
        if counts != sorted(counts, reverse=True) or any(c < 1 for c in counts):
            errors.append(where + "mention_counts must be positive and in descending order")
        if counts and counts[0] > values["runs_valid"]:
            errors.append(where + "a company counts once per answer, so it cannot pass runs_valid")
        if sum(counts) < values["responses_with_recommendation"]:
            errors.append(where + "fewer mentions than answers with a recommendation")
        if counts and not values["responses_with_recommendation"]:
            errors.append(where + "mentions without any answer with a recommendation")
        with_source = values["responses_with_source"]
        types = [values[name] for name in SRC_COLUMNS]
        if with_source is None:
            if any(v is not None for v in types):
                errors.append(where + "source types filled in without responses_with_source")
        else:
            if with_source > values["runs_valid"]:
                errors.append(where + "more answers with source than valid answers")
            if any(v is None or v > with_source for v in types):
                errors.append(where + "source type empty or above responses_with_source")
            elif sum(types) < with_source:
                errors.append(where + "source types do not cover responses_with_source")
    if errors:
        return errors
    return errors + _validate_totals(meta, cells, declared)


def _validate_totals(meta, cells, declared):
    errors = []
    total = [row for row in cells if row["breakdown"] == "edition"]
    if len(total) != 1:
        return ["cells.csv needs exactly one row with breakdown = edition"]
    total = total[0]
    if {row["surface"] for row in cells if row["breakdown"] == "surface"} != declared:
        errors.append("every declared surface needs a row")
    cities = {row["scope"] for row in cells if row["breakdown"] == "city"}
    if cities and cities != set(meta["cities"]):
        errors.append("the city breakdown must have every declared city")
    for breakdown in ("surface", "city"):
        rows = [row for row in cells if row["breakdown"] == breakdown]
        if not rows:
            continue
        for name in COUNTS:
            if sum(int(row[name]) for row in rows) != int(total[name]):
                errors.append("%s rows do not add up to the edition in %s" % (breakdown, name))
        vectors = [vector(row["mention_counts"]) for row in rows]
        whole = vector(total["mention_counts"])
        if sum(map(sum, vectors)) != sum(whole):
            errors.append("%s mentions do not add up to the edition" % breakdown)
        if vectors and not max(map(len, vectors)) <= len(whole) <= sum(map(len, vectors)):
            errors.append("impossible number of distinct companies in the %s rows" % breakdown)
    if meta["status"] == "complete":
        places = len(meta["cities"]) or 1
        planned = len(meta["prompts"]) * places * meta["runs_per_prompt"] * len(declared)
        if int(total["runs_total"]) != planned:
            errors.append("runs_total is %s, the design declares %d" % (total["runs_total"], planned))
    return errors


def validate_edition(folder):
    folder = Path(folder)
    try:
        meta, header, cells = load_edition(folder)
    except (OSError, ValueError) as error:
        return ["cannot read the edition: %s" % error]
    errors = validate_meta(meta, folder.name)
    return errors or validate_cells(meta, header, cells)


def pct(part, whole):
    """One decimal, half up, without binary rounding surprises."""
    return "" if not whole else "%.1f" % (int(part * 2000 / whole + 1) // 2 / 10)


def derive(meta, row):
    counts = vector(row["mention_counts"])
    valid = int(row["runs_valid"])
    mentions = sum(counts)
    surface = next((s for s in meta["surfaces"] if s["surface"] == row["surface"]), None)
    out = dict.fromkeys(BENCHMARK_COLUMNS, "")
    out.update({name: row[name] for name in CELL_COLUMNS if name != "mention_counts"})
    channels = sorted({s["channel"] for s in meta["surfaces"]})
    out.update({
        "segment": meta["segment"], "status": meta["status"],
        "date_start": meta["date_start"], "date_end": meta["date_end"],
        "channel": surface["channel"] if surface else "+".join(channels),
        "model": (surface["model"] or "") if surface else "",
        "prompt_intent": "+".join(sorted({p["intent"] for p in meta["prompts"]})),
        "prompts": str(len(meta["prompts"])),
        "runs_per_prompt": str(meta["runs_per_prompt"]),
        "pct_with_recommendation": pct(int(row["responses_with_recommendation"]), valid),
        "mentions": str(mentions),
        "companies_per_valid_response": "%.1f" % (int(mentions * 20 / valid + 1) // 2 / 10) if valid else "",
        "distinct_companies": str(len(counts)),
        "comparable_within_edition": "yes" if meta["same_prompts_across_surfaces"] else "no",
        "comparability_group": comparability_group(meta),
        "source_doi": meta["source"].get("doi") or "",
    })
    if meta["status"] == "complete" and valid >= MIN_VALID_FOR_CONCENTRATION and mentions:
        half, running = 0, 0
        for count in counts:
            running += count
            half += 1
            if running * 2 >= mentions:
                break
        out["top_company_mentions"] = str(counts[0])
        out["top_company_share_pct"] = pct(counts[0], mentions)
        out["companies_for_half_of_mentions"] = str(half)
        out["hhi"] = "%.4f" % (sum(c * c for c in counts) / mentions ** 2)
    return out
