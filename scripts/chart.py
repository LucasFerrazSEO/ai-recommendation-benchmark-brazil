"""Draw the README chart: how many times each company was named in one edition. Standard library only."""

EDITION = "2026-10-05-insurance-brokers"
GROUPS = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 9), (10, None)]
TEXT = {
    "en": ("%d of %d insurance brokers were named only once",
           "Brokers by number of times named, in %d valid answers from five AI assistants, Brazil, Oct 5, 2026",
           "Times the broker was named", "10 or more", "%d to %d",
           "One edition, one market, one day. No company is identified. Lucas Ferraz, AI Recommendation Benchmark Brazil"),
    "pt-BR": ("%d de %d corretoras de seguros foram nomeadas uma vez só",
              "Corretoras por número de vezes em que foram nomeadas, em %d respostas válidas de cinco IAs, Brasil, 5 out. 2026",
              "Vezes em que a corretora foi nomeada", "10 ou mais", "%d a %d",
              "Uma edição, um mercado, um dia. Nenhuma empresa é identificada. Lucas Ferraz, AI Recommendation Benchmark Brazil"),
    "es": ("%d de %d corredurías de seguros se nombraron una sola vez",
           "Corredurías según las veces que se nombraron, en %d respuestas válidas de cinco IA, Brasil, 5 oct. 2026",
           "Veces que se nombró la correduría", "10 o más", "%d a %d",
           "Una edición, un mercado, un día. Ninguna empresa se identifica. Lucas Ferraz, AI Recommendation Benchmark Brazil"),
}


def draw(lang, counts, valid):
    title, subtitle, axis, last, between, note = TEXT[lang]
    title, subtitle = title % (counts.count(1), len(counts)), subtitle % valid
    left, base, step, scale = 24, 288, 118, 3.1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 362" width="760" height="362" role="img" '
           'aria-label="%s. %s" font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif">'
           % (title, subtitle),
           '<rect width="100%" height="100%" fill="#ffffff"/>',
           '<text x="24" y="34" font-size="20" font-weight="600" fill="#191919">%s</text>' % title,
           '<text x="24" y="56" font-size="12.5" fill="#666666">%s</text>' % subtitle]
    for index, (low, high) in enumerate(GROUPS):
        total = sum(1 for c in counts if c >= low and (high is None or c <= high))
        height, center = total * scale, left + step * index + step / 2
        out.append('<path d="M%.1f %dv-%.1fa4 4 0 0 1 4 -4h16a4 4 0 0 1 4 4v%.1fz" fill="#257de0"/>'
                   % (center - 12, base, height - 4, height - 4))
        out.append('<text x="%.1f" y="%.1f" font-size="14" text-anchor="middle" fill="#191919">%d</text>'
                   % (center, base - height - 8, total))
        label = last if high is None else str(low) if low == high else between % (low, high)
        out.append('<text x="%.1f" y="%d" font-size="13" text-anchor="middle" fill="#666666">%s</text>'
                   % (center, base + 19, label))
    out.append('<path d="M%d %dH736" stroke="#c2c2c2"/>' % (left, base))
    out.append('<text x="380" y="%d" font-size="13" text-anchor="middle" fill="#666666">%s</text>' % (base + 39, axis))
    out.append('<text x="24" y="%d" font-size="11" fill="#666666">%s</text>' % (base + 62, note))
    return "\n".join(out + ["</svg>"]) + "\n"
