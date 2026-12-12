"""Lint an upload package (out/<ep>_upload.md). Fails on placeholders, bad title, hashtag/tag counts, missing sources.
Package format: sections '## Title', '## Description' (fenced), '## Tags' (comma list), '## Settings', '## Pinned comment', '## Publish'."""
import re, sys, json, os
BAD = ["SOURCES_TO_ADD", "two sentences", "TODO", "TBD", "<add", "lorem", "PLACEHOLDER"]

def parse(path):
    t = open(path).read(); sec = {}
    for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", t, re.S | re.M): sec[m.group(1).strip().lower()] = m.group(2).strip()
    return t, sec

def emoji_count(s):
    return sum(1 for ch in s if ord(ch) > 0x2190 and not ch.isalnum())

def check(path):
    t, s = parse(path); errs = []
    for b in BAD:
        if b.lower() in t.lower(): errs.append(f"placeholder text: {b}")
    title = s.get("title", "").splitlines()[0].strip("`* ").strip() if s.get("title") else ""
    if not title: errs.append("no title")
    if len(title) > 50: errs.append(f"title {len(title)} chars > 50")
    if emoji_count(title) < 1: errs.append("title has no emoji")
    if "#" in title: errs.append("hashtag in title")
    desc = re.search(r"```\n?(.*?)```", s.get("description", ""), re.S)
    desc = desc.group(1) if desc else s.get("description", "")
    if "<" in desc or ">" in desc: errs.append("angle bracket in description (YouTube rejects)")
    tags_h = re.findall(r"#\w+", desc)
    if not 6 <= len(tags_h) <= 8: errs.append(f"{len(tags_h)} hashtags (want 6-8)")
    long_form = os.path.basename(path).startswith("long_")
    if long_form:   # LONG videos: no #shorts; YouTube chapters (first 0:00, >=3 chapters, each >=10 s, ascending)
        if "#shorts" in [h.lower() for h in tags_h]: errs.append("#shorts on a long video")
        ts = [int(m.group(1)) * 60 + int(m.group(2)) for m in re.finditer(r"^(\d+):(\d\d) ", desc, re.M)]
        if len(ts) < 3 or ts[0] != 0: errs.append("chapters: need >=3, first at 0:00")
        if any(b - a < 10 for a, b in zip(ts, ts[1:])): errs.append("chapters: each must be >=10 s")
    elif "#shorts" not in [h.lower() for h in tags_h]: errs.append("no #shorts")
    links = re.findall(r"https?://\S+", desc)
    if len(links) < 2: errs.append(f"{len(links)} source links (want >=2)")
    if "Sources" not in desc: errs.append("no 'Sources:' line")
    tags = [x.strip() for x in s.get("tags", "").replace("\n", ",").split(",") if x.strip()]
    if not 8 <= len(tags) <= 12: errs.append(f"{len(tags)} tags (want 8-12)")
    if sum(len(x) for x in tags) + 2 * len(tags) > 480: errs.append("tags too long (500 limit)")
    if len(desc) > 4900: errs.append("description too long")
    st = s.get("settings", "")
    for need in ["24", "made for kids: no", "altered content: no"]:
        if need not in st.lower(): errs.append(f"settings missing '{need}'")
    if "publish" not in s: errs.append("no publish slot")
    return errs, {"title": title, "desc": desc.strip(), "tags": tags}

def lint(path):
    errs, _ = check(path)
    for e in errs: print("  x", e)
    return not errs

if __name__ == "__main__":
    sys.exit(0 if lint(sys.argv[1]) else 1)
