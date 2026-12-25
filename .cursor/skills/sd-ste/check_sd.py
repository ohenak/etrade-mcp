import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
files = sorted(p for d in root.glob("sd-*") for p in d.rglob("*.md"))
bad = 0
for f in files:
    t = f.read_text()
    if f.name == "SKILL.md":
        m = re.match(r"---\n(.*?)\n---\n", t, re.S)
        ok = m and re.search(r"^name: " + f.parent.name + r"$", m.group(1), re.M) and re.search(r"^description: .+", m.group(1), re.M)
        if not ok: bad += 1; print("FRONTMATTER", f)
        t = t[m.end():] if m else t
    for link in re.findall(r"\]\(([^)#]+)\)", t):
        if link.startswith("http"): continue
        if not (f.parent / link).exists(): bad += 1; print("LINK", f, link)
    for ln in t.splitlines():
        if ln.startswith(("|", "#", "```")) or not ln.strip(): continue
        proc = bool(re.match(r"\s*(\d+\.|-)\s", ln))
        ln = re.sub(r"^\s*(\d+\.|-)\s+", "", ln)
        ln = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", ln)
        ln = re.sub(r"`[^`]*`", "CODE", ln)
        for s in re.split(r"(?<=[.?!])\s+|:\s+(?=[A-Z])", ln):
            n = len(re.findall(r"[A-Za-z0-9'-]+", s))
            if n > 25 or (proc and n > 20):
                bad += 1; print(f"LONG({n})", f.relative_to(root), "::", s)
print("files:", len(files), "problems:", bad)
