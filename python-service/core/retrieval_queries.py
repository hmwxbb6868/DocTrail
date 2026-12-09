import re


def retrieval_queries(question: str) -> list[str]:
    """Retrieve explicitly numbered subquestions separately, with a bounded fan-out."""
    markers = list(re.finditer(r"[①②③④⑤⑥⑦⑧⑨⑩]", question))
    if len(markers) < 2:
        markers = list(re.finditer(r"(?m)^\s*\d{1,2}[.、）)]\s+", question))
    if len(markers) < 2:
        return [question]

    # Carry document titles into every query so unrelated documents do not dominate.
    preamble = question[:markers[0].start()]
    prefix = " ".join(dict.fromkeys(re.findall(r"《[^》\n]{1,100}》", preamble)))
    queries = []
    # Very long numbered lists keep the original query for the remaining items.
    for index, marker in enumerate(markers[:6]):
        end = markers[index + 1].start() if index + 1 < len(markers) else len(question)
        item = question[marker.end():end].strip(" \t\n；;")
        if item:
            queries.append(f"{prefix} {item}".strip())
    return list(dict.fromkeys([*queries, question]))
