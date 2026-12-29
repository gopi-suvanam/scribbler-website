#!/usr/bin/env python3
# Usage: python3 scripts/build_examples.py --notebooks ../scribbler-examples --app ../scribbler
#
# Regenerates the example pages on scribbler.live from the .jsnb notebook files.
# Writes one page per notebook into _examples/ and rebuilds examples/index.md.
# Commit the output; GitHub Pages builds Jekyll in safe mode and cannot run this.
#
# Python 3.8+, standard library only. Nothing to install.
#
# Options:
#   --notebooks PATH   clone of github.com/gopi-suvanam/scribbler-examples
#   --app PATH         clone of github.com/gopi-suvanam/scribbler (its examples/ dir)
#   --site PATH        the site checkout to write into (default: the repo this script is in)
#   --overrides PATH   JSON file of hand-written titles/descriptions (default: scripts/example-overrides.json)
import argparse, hashlib, html, json, os, re, subprocess, sys, unicodedata

CATEGORY_LABELS = {
    "": "General JavaScript",
    "Basic JavaScript": "JavaScript basics",
    "Advanced JavaScript": "Advanced JavaScript",
    "AI-DataScience": "AI and data science",
    "XR-ImageProcessing": "XR and image processing",
    "Scientific Computation": "Scientific computing",
    "Libraries-APIs": "Libraries and APIs",
    "JavaScript": "JavaScript basics",
}
CATEGORY_ORDER = ["AI and data science", "Scientific computing", "Finance",
                  "Libraries and APIs", "XR and image processing",
                  "Advanced JavaScript", "JavaScript basics", "General JavaScript"]
GENERIC_NAMES = {"new jsnb", "scribbler notebook", "style test", "fizz", "hello world",
                 "untitled", "jsnb", "test", "example"}
# Notebooks with no page of their own: templates, internal tests, near-twins of a better page.
EXCLUDE_STEMS = {
    "example", "testing", "Timer", "Get-Square-Error", "curr_cell_example",
    "React-Plugin-Example", "MathJax-Plugin-Example", "PGLite-Template",
    "Timing-experiment", "Style-test", "Div-Overlay-Example",
    "Using-React-Notebook", "Learn", "Scribbler-AI-Intro", "Web-SD-Testing",
    "Stable-Diffusion-Art", "Web-Stable-Diffusion", "AI-Story-Illustrator",
    "AI-Podcast-Generator", "onnx-llm", "Top-10-JS-Interview-Questions",
    "Wav-to-MP3", "Crypto-Currency-TimeSeries", "Hello-world", "Accessing-Camera",
    "basics-of-js-variables", "Promise.all-VS-Promise.race", "XIRR-Finance",
    "Trees-Ensembles-Experiments", "todo",
}
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]")
CODE_MARKERS = ("//>", "// ", "function(", "=>", "console.", "const ", "let ", "var ",
                "return ", "(){", "}", "```", "###", "##", "<div", "<script")


def clean(t):
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<br\s*/?>", " ", t, flags=re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"[\u200b\u00a0\u200e\u200f]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def strip_md(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"`{1,3}[^`]*`{1,3}", " ", s)
    s = re.sub(r"^\s{0,3}#{1,6}\s*", "", s, flags=re.M)
    s = re.sub(r"[*_>`|]", " ", s)
    s = re.sub(r"^\s*[-+]\s+", "", s, flags=re.M)
    s = re.sub(r"^\s*\d+[.)]\s+", "", s, flags=re.M)
    return clean(s)


def is_prose(t):
    low = t.lower()
    if low.startswith(("http", "click ", "note:", "note ", "run each", "try more")):
        return False
    if any(m in t for m in CODE_MARKERS):
        return False
    if sum(c.isalpha() or c.isspace() for c in t) / max(len(t), 1) < 0.85:
        return False
    return not re.match(r"^\s*(\d+[.)]|[-+*])\s", t)


def tidy(t):
    t = EMOJI.sub("", t).replace("&nbsp;", " ").replace("\xa0", " ")
    return re.sub(r"\s+", " ", t).strip(" -:|")


def slugify(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"-{2,}", "-", re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower())


def prettify(stem):
    s = re.sub(r"\s+", " ", stem.replace("_", " ").replace("-", " ")).strip()
    small = {"vs", "and", "in", "of", "the", "for", "to", "with", "a", "an", "on", "using"}
    out = []
    for i, w in enumerate(s.split(" ")):
        out.append(w.lower() if i and w.lower() in small else (w if w.isupper() and len(w) > 1 else w[:1].upper() + w[1:]))
    return " ".join(out)


def analyse(path):
    try:
        d = json.load(open(path, encoding="utf-8", errors="replace"))
    except Exception:
        return None
    cells = d.get("cells") or []
    name = ((d.get("metadata") or {}).get("name") or "").strip()
    h1 = h2 = ""
    headings, prose = [], []
    for c in cells:
        code, typ = c.get("code") or "", c.get("type")
        if typ == "markdown":
            for line in code.split("\n"):
                m = re.match(r"^\s{0,3}(#{1,6})\s+(.+)$", line)
                if m:
                    t = strip_md(m.group(2))
                    if t:
                        headings.append(t)
                        if len(m.group(1)) == 1 and not h1:
                            h1 = t
                        elif len(m.group(1)) == 2 and not h2:
                            h2 = t
            for para in re.split(r"\n\s*\n", code):
                if re.match(r"^\s{0,3}#", para) or re.match(r"^\s*\|", para):
                    continue
                t = strip_md(para)
                if len(t.split()) >= 12 and is_prose(t):
                    prose.append(t)
        elif typ == "html":
            for m in re.finditer(r"<h([12])[^>]*>(.*?)</h\1>", code, flags=re.S | re.I):
                t = clean(m.group(2))
                if t and t not in headings:
                    headings.append(t)
                    if m.group(1) == "1" and not h1:
                        h1 = t
                    elif m.group(1) == "2" and not h2:
                        h2 = t
            t = clean(code)
            if len(t.split()) >= 12 and is_prose(t):
                prose.append(t)
    return {"name": name, "h1": h1, "h2": h2, "headings": headings[:8], "prose": prose[:4],
            "ncells": len(cells), "bytes": os.path.getsize(path),
            "hash": hashlib.sha1(json.dumps([(c.get("type"), (c.get("code") or "").strip())
                                             for c in cells]).encode()).hexdigest()}


def descriptive(c):
    if not c:
        return False
    c = re.sub(r"<br\s*/?>", " ", c)
    c = re.sub(r"^\s*\d+[.)]\s*", "", c).strip()
    return len(c) >= 12 and c.lower() not in GENERIC_NAMES and not c.endswith(":") and len(c.split()) >= 2


def title_for(a, ov):
    if ov.get("title"):
        return ov["title"]
    base = prettify(a["stem"])
    cands = [c for c in (a["h1"], a["name"], a["h2"]) if descriptive(c)]
    if not cands:
        return base[:90]
    tokens = set(re.findall(r"[a-z]{4,}", a["stem"].lower().replace("-", " ")))
    for c in cands:
        c2 = re.sub(r"^\s*\d+[.)]\s*", "", re.sub(r"<br\s*/?>", " ", c)).strip()
        if tokens & set(re.findall(r"[a-z]{4,}", c2.lower())):
            return c2[:90]
    return base[:90]


def fix_runon(s):
    """Add the missing period when a notebook heading runs into the sentence after it."""
    toks = s.split()
    if len(toks) > 4:
        first = re.sub(r"[^a-z0-9]", "", toks[0].lower())
        if len(first) > 3:
            for i in range(1, min(4, len(toks))):
                w = re.sub(r"[^a-z0-9]", "", toks[i].lower())
                if w and (w == first or w[:6] == first[:6]):
                    return " ".join(toks[:i]) + ". " + " ".join(toks[i:])
    m = re.match(r"^([A-Z][^.:!?]{4,60}?)\s+(?=(?:This|The|It|We|You|A|An|Here|That|These|Let's|HTML5|JavaScript)\s)", s)
    if m and 2 <= len(m.group(1).split()) <= 8:
        return m.group(1) + ". " + s[m.end():]
    return s


def trim(s, n=175):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    return re.sub(r"\s+\S*$", "", s[:n - 3]).rstrip(",.;:") + "..."


def description_for(a, title, ov):
    if ov.get("description"):
        return ov["description"]
    for p in a["prose"]:
        s = " ".join(re.split(r"(?<=[.!?])\s+", p)[:2]).strip()
        if s.lower().startswith(title.lower()):
            s = s[len(title):].lstrip(" :.-")
        if len(s.split()) >= 10:
            return trim(fix_runon(s[:1].upper() + s[1:]))
    extra = []
    for h in a["headings"][1:6]:
        h = re.sub(r"^\s*\d+[.)]\s*", "", h).strip()
        if len(h) > 3 and h.lower() not in ("introduction", "note", "notes", "overview",
                                            "example", "examples", "output", "conclusion"):
            extra.append(h.lower())
    if len(extra) >= 2:
        return trim("Run it in the browser and edit it as you read: " + ", ".join(extra[:3]) + ".")
    tail = {"AI-DataScience": f"{title}: run this AI notebook in your browser, no server and no GPU cluster.",
            "Scientific Computation": f"{title}: run it in the browser and change the parameters as you read.",
            "Libraries-APIs": f"{title}: run it in the browser and swap in your own inputs.",
            "XR-ImageProcessing": f"{title}: run it in the browser, camera permission is the only setup.",
            "Finance": f"{title}: run it in the browser with your own numbers."}
    return trim(tail.get(a["category"], f"{title}: open it in Scribbler and run it in your browser, no setup or server."))


def git_date(repo, rel_path):
    """Last commit date for a notebook, so the sitemap carries a real lastmod."""
    try:
        out = subprocess.run(["git", "-C", repo, "log", "-1", "--format=%cs", "--", rel_path],
                             capture_output=True, text=True, timeout=20)
        d = out.stdout.strip()
        if d:
            return d
    except Exception:
        pass
    return None


def collect(roots):
    found = {}
    for root, host, prefix in roots:
        if not root or not os.path.isdir(root):
            continue
        for dirpath, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d != ".git"]
            for f in sorted(files):
                if not f.endswith(".jsnb") or f.startswith("._"):
                    continue
                p = os.path.join(dirpath, f)
                a = analyse(p)
                if not a:
                    continue
                rel = os.path.relpath(p, root)
                a.update({"rel": rel, "stem": f[:-5], "category": os.path.dirname(rel),
                          "raw_url": f"https://{host}/{prefix}{rel}".replace(" ", "%20"),
                          "repo": root, "git_date": git_date(root, rel)})
                score = (a["category"] != "", host == "examples.scribbler.live")
                if a["hash"] not in found or score > found[a["hash"]][0]:
                    found[a["hash"]] = (score, a)
    return [v[1] for v in found.values()]


def fm_value(v):
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    return json.dumps(v, ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--notebooks", default="../scribbler-examples")
    ap.add_argument("--app", default="../scribbler")
    ap.add_argument("--site", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--overrides", default=None)
    args = ap.parse_args()
    site = args.site
    ov_path = args.overrides or os.path.join(site, "scripts", "example-overrides.json")
    overrides = json.load(open(ov_path)) if os.path.exists(ov_path) else {}

    items = collect([(args.notebooks, "examples.scribbler.live", ""),
                     (os.path.join(args.app, "examples"), "app.scribbler.live", "examples/")])
    chosen, seen, skipped = [], {}, 0
    for a in items:
        slug = slugify(a["stem"])
        a["slug"] = slug
        if a["ncells"] < 2 or a["bytes"] < 1500 or a["stem"] in EXCLUDE_STEMS \
                or (a["name"].lower() in GENERIC_NAMES and not a["h1"]):
            skipped += 1
            continue
        if slug in seen:
            prev = seen[slug]
            if prev["category"] == "" and a["category"] != "":
                chosen.remove(prev)
                chosen.append(a)
                seen[slug] = a
            skipped += 1
            continue
        seen[slug] = a
        chosen.append(a)

    coll = os.path.join(site, "_examples")
    os.makedirs(coll, exist_ok=True)
    for old in os.listdir(coll):
        if old.endswith(".md"):
            os.remove(os.path.join(coll, old))

    by_cat = {}
    for a in chosen:
        a["title"] = tidy(title_for(a, overrides.get(a["slug"], {})))
        a["description"] = tidy(strip_md(description_for(a, a["title"], overrides.get(a["slug"], {}))))
        a["category_label"] = CATEGORY_LABELS.get(a["category"], a["category"])
        by_cat.setdefault(a["category_label"], []).append(a)
    for a in chosen:
        cat_slug = slugify(a["category_label"])
        same = sorted([x for x in by_cat[a["category_label"]] if x["slug"] != a["slug"]],
                      key=lambda x: x["title"].lower())
        # The sandbox reads the notebook from the URL hash, not a query parameter,
        # and only when it is inside an iframe. Keep the URL unencoded: it is
        # fetched as-is.
        embed = "https://app.scribbler.live/sandbox.html#" + a["raw_url"]
        open_url = ("https://app.scribbler.live/?jsnb=" +
                    __import__("urllib.parse", fromlist=["quote"]).quote(a["raw_url"], safe=""))
        heads = [re.sub(r"^\s*\d+[.)]\s*", "", h).strip() for h in a["headings"][1:7]]
        heads = [h for h in heads if len(h) > 3][:6]
        fm = ["---",
              f"title: {fm_value(a['title'])}",
              f"description: {fm_value(a['description'])}",
              "layout: example",
              f"category: {fm_value(a['category_label'])}",
              f"category_slug: {fm_value(cat_slug)}",
              f"notebook: {fm_value(a['raw_url'])}",
              f"embed: {fm_value(embed)}",
              f"open_url: {fm_value(open_url)}",
              f"source_site: {fm_value(a['raw_url'].split('/')[2])}",
              f"source_path: {fm_value(a['rel'])}",
              f"last_modified_at: {a['git_date'] or __import__('datetime').date.today().isoformat()}",
              "related:"]
        for slug in [x["slug"] for x in same[:3]]:
            fm.append(f"- {slug}")
        if heads:
            fm.append("headings:")
            fm += [f"- {fm_value(h)}" for h in heads]
        else:
            fm.append("headings: []")
        fm += ["crumbs:", "- name: Examples", "  url: /examples/",
               f"- name: {fm_value(a['category_label'])}", f"  url: /examples/#{cat_slug}", "---"]
        # The page's description is drawn from the notebook's own prose, so the body
        # must not repeat it: keep only the sentences the description did not use.
        body = ""
        prose = a["prose"]
        if prose:
            norm = lambda t: re.sub(r"[^a-z0-9 ]", "", t.lower())
            desc_norm = norm(a["description"])
            keep = [x for x in re.split(r"(?<=[.!?])\s+", prose[0])
                    if norm(x)[:40] not in desc_norm]
            parts = [" ".join(keep).strip()] + prose[1:2]
            body = "\n\n".join(x for x in parts if len(x) > 60).strip()
            if len(body) < 120 and len(prose) > 1:
                body = prose[1].strip()
        open(os.path.join(coll, a["slug"] + ".md"), "w", encoding="utf-8").write(
            "\n".join(fm) + "\n\n" + body + "\n")

    lines = ["---",
             "title: JavaScript notebook examples",
             f"description: {len(chosen)} runnable JavaScript notebooks you can open in the browser, from AI and WebLLM to Black-Scholes pricing, numerical methods and browser APIs.",
             "layout: page", "show_in_menu: true",
             f"last_modified_at: {__import__('datetime').date.today().isoformat()}",
             "crumbs:", "- name: Examples", "  url: /examples/", "---", "",
             "Every example below is a real Scribbler notebook. Click one to read what it does, run it in the page, and open it in the editor to change the code. No install, no account.", ""]
    for cat in CATEGORY_ORDER:
        items_ = sorted(by_cat.get(cat, []), key=lambda x: x["title"].lower())
        if not items_:
            continue
        lines.append(f'<h2 id="{slugify(cat)}">{cat} <span class="text-muted">({len(items_)})</span></h2>')
        lines.append("")
        for a in items_:
            lines.append(f'- [{a["title"]}](/examples/{a["slug"]}/) &mdash; {a["description"]}')
        lines.append("")
    lines.append('<p class="mt-4"><a href="https://app.scribbler.live/">Open a blank notebook in the app</a> '
                 'or read the <a href="/docs/">docs</a> and the <a href="/learn/">10-lesson JavaScript course</a>.</p>')
    os.makedirs(os.path.join(site, "examples"), exist_ok=True)
    open(os.path.join(site, "examples", "index.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"{len(items)} unique notebooks, {len(chosen)} pages written, {skipped} skipped")


if __name__ == "__main__":
    main()
