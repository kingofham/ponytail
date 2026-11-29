"""ORBIS Feed Intelligence: persistent JSON research store.

Data lives in $OFI_DATA (default ./orbis-data). Records are only ever added or
appended to; nothing is deleted. Every write is atomic (temp file + rename).

  python ofi.py init
  python ofi.py session-start --method feed|targeted|url|screenshot|pdf|manual [--note TEXT]
  python ofi.py add-post post.json --session SID     (file may hold one post or a list)
  python ofi.py session-end SID [--note TEXT]
  python ofi.py add-ideas ideas.json --session SID
  python ofi.py patterns                              (rebuild hook/pattern evidence)
  python ofi.py stats SID                             (numbers + URLs for report Part A)
  python ofi.py history                               (sessions + what is new, Part F)
  python ofi.py score '{"hook":8,...}'                (weighted score only)
  python ofi.py carousel-test result.json             (/orbis-carouseltest: score, gate, store, compare)
  python ofi.py selftest
"""
import hashlib
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timezone

FILES = {
    "posts": "sampled_posts.json",
    "accounts": "account_database.json",
    "hooks": "hook_library.json",
    "patterns": "editorial_patterns.json",
    "history": "research_history.json",
    "ideas": "orbis_content_opportunities.json",
    "tests": "carousel_tests.json",
}
WEIGHTS = {"hook": 0.20, "storytelling": 0.20, "information": 0.15,
           "visual": 0.15, "educational": 0.15, "engagement": 0.15}
HOOK_TYPES = {"curiosity", "contrarian", "question", "data", "problem", "indonesia",
              "comparison", "consequence", "myth_reality", "hidden_interest", "other"}
PATTERN_TYPES = {"storytelling", "opening", "transition", "closing", "visual", "weakness"}
CATEGORIES = set("ABCDEFGH")
NOT_CAROUSEL = {"reel", "video", "single_image", "story"}
METHODS = {"feed", "targeted", "url", "screenshot", "pdf", "manual"}


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def data_dir():
    return os.environ.get("OFI_DATA", os.path.join(os.getcwd(), "orbis-data"))


def load(key):
    path = os.path.join(data_dir(), FILES[key])
    if not os.path.exists(path):
        return {} if key in ("posts", "accounts", "patterns", "tests") else []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(key, value):
    os.makedirs(data_dir(), exist_ok=True)
    path = os.path.join(data_dir(), FILES[key])
    fd, tmp = tempfile.mkstemp(dir=data_dir(), suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)  # atomic: a crash never leaves a half-written file


def post_id(p):
    """Stable id: Instagram shortcode when there is a URL, else a content hash."""
    url = (p.get("url") or "").strip()
    m = re.search(r"instagram\.com/(?:[\w.]+/)?(p|reel|tv)/([\w-]+)", url)
    if m:
        return f"ig:{m.group(2)}"
    if url:
        return "url:" + re.sub(r"^https?://(www\.)?|[?#].*$|/$", "", url).lower()
    first = (p.get("slides") or [{}])[0].get("text", "")
    key = "|".join([p.get("account", "").lower(), p.get("caption", "")[:200], first[:200]])
    return "manual:" + hashlib.sha1(key.encode()).hexdigest()[:12]


def is_carousel(p):
    fmt = (p.get("format") or "").lower()
    if "/reel/" in (p.get("url") or "") or fmt in NOT_CAROUSEL:
        return False
    return fmt == "carousel" or (p.get("slide_count") or len(p.get("slides") or [])) >= 2


def weighted(scores):
    missing = set(WEIGHTS) - set(scores)
    assert not missing, f"skor kurang: {sorted(missing)}"
    for k in WEIGHTS:
        assert 1 <= scores[k] <= 10, f"skor {k} harus 1-10"
    return round(sum(scores[k] * w for k, w in WEIGHTS.items()), 2)


def validate(p):
    assert p.get("account"), "account wajib"
    assert p.get("source_method") in METHODS, f"source_method harus salah satu {sorted(METHODS)}"
    assert p.get("depth", "sampled") in ("sampled", "deep"), "depth: sampled|deep"
    if p.get("category"):
        assert p["category"] in CATEGORIES, "category harus A-H"
    hook = p.get("hook") or {}
    if hook.get("type"):
        assert hook["type"] in HOOK_TYPES, f"hook.type harus salah satu {sorted(HOOK_TYPES)}"
    for pat in p.get("patterns", []):
        assert pat.get("type") in PATTERN_TYPES, f"pattern.type harus salah satu {sorted(PATTERN_TYPES)}"
        assert pat.get("label"), "pattern.label wajib"
    if p.get("depth") == "deep":
        assert p.get("slides"), "analisis deep butuh teks per slide"
        assert p.get("scores"), "analisis deep butuh skor"


def find_session(history, sid):
    for s in history:
        if s["id"] == sid:
            return s
    raise SystemExit(f"session {sid} tidak ada; jalankan session-start dulu")


def session_start(method, note=""):
    assert method in METHODS, f"method harus salah satu {sorted(METHODS)}"
    history = load("history")
    sid = f"S{len(history) + 1:03d}-{datetime.now(timezone.utc):%Y%m%d}"
    history.append({"id": sid, "method": method, "started_at": now(), "note": note,
                    "new": [], "duplicates": [], "rejected": [], "ended_at": None})
    save("history", history)
    return sid


def add_post(p, sid):
    """Return 'new', 'duplicate' or 'not_carousel'. Duplicates add an observation only."""
    history = load("history")
    sess = find_session(history, sid)
    pid = post_id(p)
    if not is_carousel(p):
        sess["rejected"].append({"id": pid, "url": p.get("url"), "format": p.get("format")})
        save("history", history)
        return "not_carousel"
    validate(p)
    posts = load("posts")
    obs = {"session": sid, "at": now(), "engagement": p.get("engagement", {})}
    if pid in posts:
        old = posts[pid]
        old["observations"].append(obs)
        # A deeper analysis may upgrade a sampled record; never downgrade one.
        if p.get("depth") == "deep" and old.get("depth") != "deep":
            for k, v in p.items():
                old[k] = v
            old["final_score"] = weighted(p["scores"])
        sess["duplicates"].append(pid)
        status = "duplicate"
    else:
        rec = dict(p, id=pid, first_session=sid, observed_at=now(), observations=[obs])
        rec.setdefault("depth", "sampled")
        if p.get("scores"):
            rec["final_score"] = weighted(p["scores"])
        posts[pid] = rec
        sess["new"].append(pid)
        status = "new"
    save("posts", posts)
    save("history", history)

    accounts = load("accounts")
    handle = p["account"].lstrip("@").lower()
    acc = accounts.setdefault(handle, {"handle": handle, "first_seen": now(), "first_session": sid,
                                       "publisher_type": p.get("publisher_type"), "posts": [],
                                       "categories": []})
    acc["last_seen"] = now()
    acc["publisher_type"] = acc.get("publisher_type") or p.get("publisher_type")
    if pid not in acc["posts"]:
        acc["posts"].append(pid)
    if p.get("category") and p["category"] not in acc["categories"]:
        acc["categories"].append(p["category"])
    save("accounts", accounts)
    return status


def end_session(sid, note=""):
    history = load("history")
    sess = find_session(history, sid)
    sess["ended_at"] = now()
    if note:
        sess["note"] = (sess.get("note", "") + " | " + note).strip(" |")
    save("history", history)


def rebuild_patterns():
    """Evidence = how many posts and distinct accounts show each hook/pattern."""
    posts = load("posts")
    hooks, pats = {}, {}
    for pid, p in posts.items():
        acc = p["account"].lstrip("@").lower()
        h = p.get("hook") or {}
        if h.get("type"):
            e = hooks.setdefault(h["type"], {"posts": [], "accounts": set(), "examples": []})
            e["posts"].append(pid)
            e["accounts"].add(acc)
            e["examples"].append({"post": pid, "url": p.get("url"), "text": h.get("text"),
                                  "score": p.get("final_score")})
        for pat in p.get("patterns", []):
            key = f"{pat['type']}:{pat['label'].strip().lower()}"
            e = pats.setdefault(key, {"type": pat["type"], "label": pat["label"], "posts": [],
                                      "accounts": set()})
            e["posts"].append(pid)
            e["accounts"].add(acc)

    def finish(e):
        n, a = len(e["posts"]), len(e["accounts"])
        e["accounts"] = sorted(e["accounts"])
        # Rule from the brief: one example never proves a pattern.
        e["evidence"] = "repeated" if n >= 3 and a >= 2 else "emerging" if n >= 2 else "single_example"
        scores = [x["score"] for x in e.get("examples", []) if x.get("score")]
        if scores:
            e["avg_editorial_score"] = round(sum(scores) / len(scores), 2)
        return e

    hook_lib = [dict(type=k, **finish(v)) for k, v in sorted(hooks.items())]
    patterns = {"updated_at": now(), "patterns": [finish(v) for _, v in sorted(pats.items())]}
    save("hooks", hook_lib)
    save("patterns", patterns)
    return hook_lib, patterns


def add_ideas(ideas, sid):
    find_session(load("history"), sid)
    store = load("ideas")
    seen = {i["headline"].strip().lower() for i in store}
    added = 0
    for idea in ideas:
        assert idea.get("headline"), "headline wajib"
        if idea["headline"].strip().lower() in seen:
            continue
        store.append(dict(idea, session=sid, created_at=now(), status="proposed"))
        seen.add(idea["headline"].strip().lower())
        added += 1
    save("ideas", store)
    return added


def stats(sid):
    sess = find_session(load("history"), sid)
    posts = load("posts")
    ids = sess["new"] + sess["duplicates"]
    seen = [posts[i] for i in dict.fromkeys(ids) if i in posts]
    deep = [p for p in seen if p.get("depth") == "deep"]
    return {
        "session": sid, "method": sess["method"], "started_at": sess["started_at"],
        "carousels_observed": len(seen), "new": len(set(sess["new"])),
        "already_known": len(set(sess["duplicates"]) - set(sess["new"])), "deep_analyzed": len(deep),
        "non_carousel_skipped": len(sess["rejected"]),
        "distinct_accounts": sorted({p["account"].lstrip("@").lower() for p in seen}),
        "categories": sorted({p["category"] for p in seen if p.get("category")}),
        "top": sorted(({"id": p["id"], "url": p.get("url"), "account": p["account"],
                        "score": p.get("final_score")} for p in deep),
                      key=lambda x: -(x["score"] or 0))[:5],
        "sources": [p.get("url") or p["id"] for p in seen],
        "targets_met": {"sampled_15_20": len(seen) >= 15, "deep_5_10": len(deep) >= 5,
                        "accounts_5": len({p["account"] for p in seen}) >= 5},
    }


def history_summary():
    history, posts, accounts = load("history"), load("posts"), load("accounts")
    out = []
    for s in history:
        out.append({"id": s["id"], "method": s["method"], "started_at": s["started_at"],
                    "new_posts": len(set(s["new"])), "repeat_posts": len(set(s["duplicates"]) - set(s["new"])),
                    "new_accounts": sorted(h for h, a in accounts.items() if a["first_session"] == s["id"]),
                    "note": s.get("note", "")})
    if history:
        last = history[-1]["id"]
        prev_types = {(posts[i].get("hook") or {}).get("type") for s in history[:-1] for i in s["new"] if i in posts}
        last_types = {(posts[i].get("hook") or {}).get("type") for i in history[-1]["new"] if i in posts}
        out.append({"latest_session": last, "new_hook_types_vs_previous": sorted(t for t in last_types - prev_types if t)})
    return out


def selftest():
    import shutil
    tmp = tempfile.mkdtemp()
    os.environ["OFI_DATA"] = tmp
    try:
        sid = session_start("url")
        scores = {"hook": 8, "storytelling": 7, "information": 6, "visual": 9, "educational": 7, "engagement": 6}
        assert weighted(scores) == 7.2, weighted(scores)
        base = {"account": "@Kompas", "source_method": "url", "format": "carousel", "category": "C",
                "url": "https://www.instagram.com/p/ABC123/?img_index=1",
                "slides": [{"n": 1, "text": "Kenapa harga beras naik?"}, {"n": 2, "text": "..."}],
                "hook": {"text": "Kenapa harga beras naik?", "type": "question"}}
        # TEST 2: carousel identification
        assert is_carousel(base)
        assert not is_carousel({"url": "https://www.instagram.com/reel/XYZ/"})
        assert not is_carousel({"format": "single_image", "slide_count": 1})
        assert is_carousel({"slides": [{}, {}]})
        assert add_post({"account": "a", "source_method": "url", "url": "https://instagram.com/reel/Q1/"}, sid) == "not_carousel"
        # TEST 5: duplicates by shortcode across URL variants and account-prefixed paths
        assert add_post(base, sid) == "new"
        assert add_post(dict(base, url="https://instagram.com/kompas/p/ABC123/"), sid) == "duplicate"
        assert add_post(dict(base, depth="deep", scores=scores), sid) == "duplicate"
        posts = load("posts")
        assert len(posts) == 1 and len(posts["ig:ABC123"]["observations"]) == 3
        assert posts["ig:ABC123"]["depth"] == "deep" and posts["ig:ABC123"]["final_score"] == 7.2
        manual = {"account": "x", "source_method": "screenshot", "slides": [{"text": "A"}, {"text": "B"}],
                  "hook": {"type": "question"}}
        assert add_post(manual, sid) == "new" and add_post(manual, sid) == "duplicate"
        try:
            add_post(dict(base, url="https://instagram.com/p/NEW1/", depth="deep"), sid)
            raise SystemExit("deep tanpa skor harus ditolak")
        except AssertionError:
            pass
        hooks, _ = rebuild_patterns()
        q = next(h for h in hooks if h["type"] == "question")
        assert q["evidence"] == "emerging" and len(q["accounts"]) == 2
        st = stats(sid)
        assert st["carousels_observed"] == 2 and st["new"] == 2 and st["already_known"] == 0
        assert st["non_carousel_skipped"] == 1 and "ABC123" in st["top"][0]["url"]
        sid2 = session_start("manual")
        assert add_ideas([{"headline": "Ide A"}, {"headline": "ide a "}], sid2) == 1
        assert load("accounts")["kompas"]["posts"] == ["ig:ABC123"]
        assert history_summary()[0]["new_posts"] == 2
        assert add_post(base, sid2) == "duplicate" and stats(sid2)["already_known"] == 1
        ok = {k: {"status": "pass"} for k in INTEGRITY}
        ct = {"test_id": "t1", "version": "v1", "artifact": "x", "slides_inspected": [1, 2],
              "scores": dict.fromkeys(CT_WEIGHTS, 9), "integrity": ok}
        assert carousel_test(ct) == {"version": "v1", "total": 90.0, "verdict": "Ready to Publish"}
        # A high score never outweighs a factual failure.
        bad = dict(ok, factual_accuracy={"status": "fail"})
        r2 = carousel_test(dict(ct, version="v2", integrity=bad))
        assert r2["verdict"] == "Not Ready to Publish" and r2["delta_total"] == 0
        assert r2["integrity_change"] == {"factual_accuracy": "pass -> fail"}
        r3 = carousel_test(dict(ct, version="v3", scores=dict.fromkeys(CT_WEIGHTS, 9),
                                integrity=dict(ok, source_reliability={"status": "concern"})))
        assert r3["verdict"] == "Publish After Minor Revision"
        assert carousel_test(dict(ct, version="v4", scores=dict.fromkeys(CT_WEIGHTS, 6)))["verdict"] == "Requires Major Revision"
        try:
            carousel_test(ct)
            raise AssertionError("versi ganda harus ditolak")
        except SystemExit:
            pass
        assert len(load("tests")["t1"]["versions"]) == 4
        print("selftest ok")
    finally:
        shutil.rmtree(tmp)


CT_WEIGHTS = {"hook": 20, "storytelling": 15, "visual": 15, "educational": 15,
              "shareability": 15, "comments": 10, "saves": 10}
INTEGRITY = ("factual_accuracy", "source_reliability", "logical_consistency",
             "responsible_framing", "misinformation_risk")
VERDICTS = ["Ready to Publish", "Publish After Minor Revision",
            "Requires Major Revision", "Not Ready to Publish"]


def carousel_test(r):
    """Score one carousel version out of 100 and gate it on editorial integrity.

    Integrity overrides engagement: a fail can never publish, a concern caps the
    verdict at minor revision, whatever the score.
    """
    assert r.get("test_id") and r.get("version"), "test_id dan version wajib"
    assert r.get("artifact"), "artifact (URL atau file sumber) wajib"
    assert r.get("slides_inspected"), "slides_inspected wajib: slide yang benar-benar dibaca"
    sc = r["scores"]
    missing = set(CT_WEIGHTS) - set(sc)
    assert not missing, f"skor kurang: {sorted(missing)}"
    for k in CT_WEIGHTS:
        assert 1 <= sc[k] <= 10, f"skor {k} harus 1-10"
    integ = r["integrity"]
    for k in INTEGRITY:
        assert integ.get(k, {}).get("status") in ("pass", "concern", "fail"), f"integrity.{k}.status: pass|concern|fail"
    total = round(sum(sc[k] * w for k, w in CT_WEIGHTS.items()) / 10, 1)
    by_score = 0 if total >= 80 else 1 if total >= 65 else 2 if total >= 50 else 3
    statuses = [integ[k]["status"] for k in INTEGRITY]
    floor = 3 if "fail" in statuses else 1 if "concern" in statuses else 0
    verdict = VERDICTS[max(by_score, floor)]
    tests = load("tests")
    t = tests.setdefault(r["test_id"], {"test_id": r["test_id"], "versions": []})
    if any(v["version"] == r["version"] for v in t["versions"]):
        raise SystemExit(f"versi {r['version']} sudah ada; versi lama tidak ditimpa, pakai nama versi baru")
    rec = dict(r, total=total, verdict=verdict, integrity_gate=["pass", "minor", "major", "block"][floor],
               tested_at=now())
    t["versions"].append(rec)
    save("tests", tests)
    out = {"version": r["version"], "total": total, "verdict": verdict}
    if len(t["versions"]) > 1:
        prev = t["versions"][-2]
        out["compare_to"] = prev["version"]
        out["delta_total"] = round(total - prev["total"], 1)
        out["delta_scores"] = {k: sc[k] - prev["scores"][k] for k in CT_WEIGHTS}
        out["integrity_change"] = {k: f"{prev['integrity'][k]['status']} -> {integ[k]['status']}"
                                   for k in INTEGRITY if prev["integrity"][k]["status"] != integ[k]["status"]}
        out["verdict_change"] = f"{prev['verdict']} -> {verdict}"
    return out


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    cmd, args = argv[0], argv[1:]
    opt = {args[i]: args[i + 1] for i in range(len(args) - 1) if args[i].startswith("--")}
    pos = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or not args[i - 1].startswith("--"))]
    show = lambda x: print(json.dumps(x, ensure_ascii=False, indent=2))
    if cmd == "selftest":
        selftest()
    elif cmd == "init":
        for k in FILES:
            if not os.path.exists(os.path.join(data_dir(), FILES[k])):
                save(k, load(k))
        print(data_dir())
    elif cmd == "session-start":
        print(session_start(opt["--method"], opt.get("--note", "")))
    elif cmd == "add-post":
        data = read_json(pos[0])
        for p in data if isinstance(data, list) else [data]:
            print(post_id(p), add_post(p, opt["--session"]))
    elif cmd == "session-end":
        end_session(pos[0], opt.get("--note", ""))
        show(stats(pos[0]))
    elif cmd == "add-ideas":
        print("added", add_ideas(read_json(pos[0]), opt["--session"]))
    elif cmd == "patterns":
        show(rebuild_patterns())
    elif cmd == "stats":
        show(stats(pos[0]))
    elif cmd == "history":
        show(history_summary())
    elif cmd == "carousel-test":
        show(carousel_test(read_json(pos[0])))
    elif cmd == "score":
        print(weighted(json.loads(pos[0])))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
