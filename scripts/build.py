"""Build data/ and the result tables of the READMEs from editions/.

Usage: python scripts/build.py          write the files
       python scripts/build.py --check  fail when a file is out of date
       python scripts/build.py --show data/benchmark.csv  print one file, write nothing
"""
import csv
import hashlib
import io
import json
import re
import sys

import benchmark as bm
import chart

SURFACE_NAMES = {"chatgpt": "ChatGPT", "claude": "Claude", "gemini": "Gemini",
                 "google_ai_mode": "Google AI Mode", "google_aio": "Google AI Overviews",
                 "perplexity": "Perplexity"}
LANGUAGES = {
    "README.md": {
        "code": "en", "pilot": " (pilot)", "none": "n/a",
        "summary": ["Segment", "Date", "Channel", "Valid answers", "Answers naming a company",
                    "Distinct companies", "Mentions", "Companies that hold half of the mentions"],
        "surfaces": ["Surface", "Valid answers", "Answers naming a company", "Distinct companies",
                     "Companies per answer", "Most named company, share of mentions"],
        "of": "%s of %s", "channel": {"browser": "browser", "api": "API", "app": "app"}},
    "README.pt-BR.md": {
        "code": "pt-BR", "pilot": " (piloto)", "none": "n/d",
        "summary": ["Segmento", "Data", "Canal", "Respostas válidas", "Respostas que nomeiam empresa",
                    "Empresas distintas", "Menções", "Empresas que somam metade das menções"],
        "surfaces": ["Superfície", "Respostas válidas", "Respostas que nomeiam empresa", "Empresas distintas",
                     "Empresas por resposta", "Empresa mais nomeada, parte das menções"],
        "of": "%s de %s", "channel": {"browser": "navegador", "api": "API", "app": "aplicativo"}},
    "README.es.md": {
        "code": "es", "pilot": " (piloto)", "none": "n/d",
        "summary": ["Segmento", "Fecha", "Canal", "Respuestas válidas", "Respuestas que nombran una empresa",
                    "Empresas distintas", "Menciones", "Empresas que suman la mitad de las menciones"],
        "surfaces": ["Superficie", "Respuestas válidas", "Respuestas que nombran una empresa", "Empresas distintas",
                     "Empresas por respuesta", "Empresa más nombrada, parte de las menciones"],
        "of": "%s de %s", "channel": {"browser": "navegador", "api": "API", "app": "aplicación"}},
}


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return "\n".join(lines + ["| " + " | ".join(row) + " |" for row in rows])


def readme_blocks(editions, lang):
    decimal = (lambda t: t) if lang["code"] == "en" else (lambda t: t.replace(".", ","))
    summary, details = [], []
    for meta, rows in editions:
        name = meta["segment_name"][lang["code"]] + (lang["pilot"] if meta["status"] == "pilot" else "")
        total = next(r for r in rows if r["breakdown"] == "edition")
        summary.append([
            "[%s](editions/%s/edition.json)" % (name, meta["edition_id"]), meta["date_end"],
            lang["channel"].get(total["channel"], total["channel"]),
            lang["of"] % (total["runs_valid"], total["runs_total"]),
            lang["of"] % (total["responses_with_recommendation"], total["runs_valid"]),
            total["distinct_companies"], total["mentions"],
            total["companies_for_half_of_mentions"] if meta["status"] == "complete" else lang["none"]])
        if meta["status"] != "complete":
            continue
        body = [[SURFACE_NAMES[r["surface"]], lang["of"] % (r["runs_valid"], r["runs_total"]),
                 lang["of"] % (r["responses_with_recommendation"], r["runs_valid"]), r["distinct_companies"],
                 decimal(r["companies_per_valid_response"]),
                 "%s%% (%s)" % (decimal(r["top_company_share_pct"]), lang["of"] % (r["top_company_mentions"], r["mentions"]))
                 if r["top_company_share_pct"] else lang["none"]]
                for r in rows if r["breakdown"] == "surface"]
        details.append("### %s, %s\n\n%s" % (name, meta["date_end"], table(lang["surfaces"], body)))
    return {"summary": table(lang["summary"], summary), "surfaces": "\n\n".join(details)}


def fill(text, blocks):
    for key, content in blocks.items():
        pattern = r"(<!-- %s:start -->\n).*?(<!-- %s:end -->)" % (key, key)
        text, found = re.subn(pattern, lambda m: m.group(1) + content + "\n" + m.group(2), text, flags=re.S)
        if found != 1:
            raise SystemExit("marker %s not found once" % key)
    return text


def outputs(root=bm.ROOT):
    editions, charts = [], {}
    for folder in bm.edition_dirs(root):
        errors = bm.validate_edition(folder)
        if errors:
            raise SystemExit("%s: %s" % (folder.name, "; ".join(errors)))
        meta, _, cells = bm.load_edition(folder)
        editions.append((meta, [bm.derive(meta, row) for row in cells]))
        if folder.name == chart.EDITION:
            total = next(row for row in cells if row["breakdown"] == "edition")
            counts = [int(n) for n in total["mention_counts"].split(";")]
            charts = {"assets/mentions.%s.svg" % code: chart.draw(code, counts, int(total["runs_valid"]))
                      for code in chart.TEXT}
    rows = [row for _, group in editions for row in group]
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, bm.BENCHMARK_COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    typed = [{k: _typed(k, v) for k, v in row.items()} for row in rows]
    document = {"name": "ai-recommendation-benchmark-brazil", "license": "CC BY 4.0",
                "version": (root / "VERSION").read_text(encoding="utf-8").strip(),
                "editions": [meta for meta, _ in editions], "rows": typed}
    result = {"data/benchmark.csv": buffer.getvalue(),
              "data/benchmark.json": json.dumps(document, ensure_ascii=False, indent=1) + "\n"}
    for name, lang in LANGUAGES.items():
        if (root / name).exists():
            result[name] = fill((root / name).read_text(encoding="utf-8"), readme_blocks(editions, lang))
    result.update(charts)
    listed = {name: text for name, text in result.items() if name.startswith("data/")}
    for path in [root / "data/dictionary.csv"] + sorted((root / "editions").glob("*/*")):
        listed[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8")
    result["checksums.sha256"] = "".join(
        "%s  %s\n" % (hashlib.sha256(listed[name].encode("utf-8")).hexdigest(), name) for name in sorted(listed))
    return result


TEXT = {"edition_id", "segment", "status", "date_start", "date_end", "breakdown", "surface", "channel",
        "model", "scope", "prompt_intent", "comparable_within_edition", "comparability_group", "source_doi"}


def _typed(name, value):
    if value == "":
        return None
    if name in TEXT:
        return value
    return float(value) if "." in value else int(value)


def main(arguments):
    if arguments[:1] == ["--show"]:
        sys.stdout.buffer.write(outputs()[arguments[1]].encode("utf-8"))
        return 0
    stale = []
    for name, text in outputs().items():
        path = bm.ROOT / name
        if path.exists() and path.read_text(encoding="utf-8") == text:
            continue
        stale.append(name)
        if "--check" not in arguments:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(text.encode("utf-8"))
    print("out of date: " + ", ".join(stale) if stale else "up to date")
    return 1 if stale and "--check" in arguments else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
