#!/usr/bin/env python3
"""cu: the career-upgrade CLI.

The only writer of data/log.jsonl. Python 3 standard library only.
Run from anywhere:  python3 tools/cu.py <command> [options]
Field definitions and rules: tools/schema.md
"""
import argparse
import json
import os
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUBJECTS = ROOT / "subjects"
LOG = ROOT / "data" / "log.jsonl"
TEMPLATES = ROOT / "_templates"
TZ_NAME = os.environ.get("CU_TZ", "Europe/Warsaw")

GRADES = ("fail", "hard", "pass", "easy")
KINDS = ("build", "fix", "recall", "explain", "code", "design")
TOPIC_STATUS = ("not-started", "learning", "practising", "solid", "dropped")
SUBJECT_STATUS = ("active", "paused", "done")
DRILL_STATUS = ("active", "retired", "draft")  # draft: imported, not yet polished
EVENT_TYPES = ("attempt", "topic", "session")
INTERVALS = (0, 1, 3, 7, 16, 35, 60)  # days until due, per Leitner box
MAX_BOX = len(INTERVALS) - 1
MASTERED_AFTER = 2  # passes at the top box before a drill counts as mastered

SUBJECT_REQ = ("id", "code", "title", "status", "weight", "started", "tags")
TOPIC_REQ = ("subject", "phase", "order", "status", "confidence", "origin", "added")
DRILL_REQ = ("id", "subject", "topic", "kind", "minutes", "level", "tags", "created", "status")
DRILL_SECTIONS = ("## Task", "## Done when", "## Vary it")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
FM_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)


# ---------------------------------------------------------------- time

def _tz():
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(TZ_NAME)
    except Exception:
        return None


def now():
    z = _tz()
    return datetime.now(z) if z else datetime.now().astimezone()


def parse_ts(s):
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        z = _tz()
        dt = dt.replace(tzinfo=z) if z else dt.astimezone()
    return dt


def at_or_now(at):
    """--at accepts YYYY-MM-DD (taken as 12:00) or an ISO datetime."""
    if not at:
        return now()
    if DATE_RE.fullmatch(at):
        at += "T12:00"
    return parse_ts(at)


def stamp(dt):
    return dt.isoformat(timespec="minutes")


# ---------------------------------------------------------------- files

def die(msg):
    print(f"cu: {msg}", file=sys.stderr)
    sys.exit(1)


def rel(p):
    try:
        return str(Path(p).relative_to(ROOT))
    except ValueError:
        return str(p)


def parse_value(raw):
    v = raw.split(" #", 1)[0].strip()
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        return [x.strip().strip("'\"") for x in inner.split(",") if x.strip()] if inner else []
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    return v.strip("'\"")


def read_doc(path):
    text = path.read_text(encoding="utf-8")
    m = FM_RE.match(text)
    if not m:
        return {"_nofm": True}, text
    fm = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            fm.setdefault("_bad", []).append(line)
            continue
        k, v = line.split(":", 1)
        fm[k.strip()] = parse_value(v)
    return fm, text[m.end():]


def title_of(body):
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def set_fm_field(path, key, value):
    text = path.read_text(encoding="utf-8")
    m = FM_RE.match(text)
    if not m:
        die(f"{rel(path)}: no frontmatter")
    fm_text = m.group(1)
    line_re = re.compile(rf"^{re.escape(key)}:[^\n]*$", re.M)
    new_line = f"{key}: {value}"
    if line_re.search(fm_text):
        fm_text = line_re.sub(lambda _: new_line, fm_text, count=1)
    else:
        fm_text += "\n" + new_line
    path.write_text("---\n" + fm_text + "\n---\n" + text[m.end():], encoding="utf-8")


def append_event(ev):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    prefix = ""
    if LOG.exists() and LOG.stat().st_size > 0:
        with LOG.open("rb") as f:
            f.seek(-1, os.SEEK_END)
            if f.read(1) != b"\n":
                prefix = "\n"
    with LOG.open("a", encoding="utf-8") as f:
        f.write(prefix + json.dumps(ev, ensure_ascii=False, separators=(",", ":")) + "\n")


# ---------------------------------------------------------------- model

class Repo:
    def __init__(self):
        self.subjects = {}  # id -> frontmatter
        self.topics = {}    # "subject/topic" -> frontmatter
        self.drills = {}    # drill id -> frontmatter
        self.events = []    # log entries, in file order
        self.problems = []  # found while loading


def load():
    r = Repo()
    if SUBJECTS.exists():
        for sdir in sorted(p for p in SUBJECTS.iterdir() if p.is_dir()):
            sfile = sdir / "subject.md"
            if not sfile.exists():
                r.problems.append(f"{rel(sdir)}: missing subject.md")
                continue
            fm, _ = read_doc(sfile)
            fm["_path"] = sfile
            r.subjects[sdir.name] = fm
            for t in sorted((sdir / "topics").glob("*.md")):
                tfm, tbody = read_doc(t)
                tfm["_path"], tfm["_title"] = t, title_of(tbody)
                r.topics[f"{sdir.name}/{t.stem}"] = tfm
            for d in sorted((sdir / "drills").glob("*.md")):
                dfm, dbody = read_doc(d)
                dfm["_path"], dfm["_title"], dfm["_body"] = d, title_of(dbody), dbody
                key = dfm.get("id", d.stem)
                if key in r.drills:
                    r.problems.append(f"duplicate drill id {key}: {rel(d)} and {rel(r.drills[key]['_path'])}")
                r.drills[key] = dfm
    if LOG.exists():
        for i, line in enumerate(LOG.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                ev = json.loads(line)
            except json.JSONDecodeError as e:
                r.problems.append(f"data/log.jsonl:{i}: not valid JSON ({e.msg})")
                continue
            if not isinstance(ev, dict):
                r.problems.append(f"data/log.jsonl:{i}: not a JSON object")
                continue
            ev["_line"] = i
            try:
                ev["_dt"] = parse_ts(ev.get("ts", ""))
            except (ValueError, TypeError):
                ev["_dt"] = None
            r.events.append(ev)
    return r


def drill_state(r, did, today):
    atts = sorted((e for e in r.events if e.get("type") == "attempt" and e.get("drill") == did and e["_dt"]),
                  key=lambda e: e["_dt"])
    box, top_passes, fails = 0, 0, []
    last = None
    for e in atts:
        g = e.get("result")
        if g == "fail":
            box, top_passes = 0, 0
            fails.append(e["_dt"].date())
        elif g in ("pass", "easy"):
            if box == MAX_BOX:
                top_passes += 1
            box = min(MAX_BOX, box + (1 if g == "pass" else 2))
        last = e
    s = {"id": did, "box": box, "attempts": len(atts), "fails": len(fails),
         "fails_30d": sum(1 for d in fails if (today - d).days <= 30),
         "last_fail": fails[-1] if fails else None,
         "last": last["_dt"].date() if last else None,
         "last_result": last.get("result") if last else None,
         "due": None, "overdue": None, "history": atts}
    if not atts:
        s["state"] = "new"
    elif top_passes >= MASTERED_AFTER:
        s["state"] = "mastered"
    else:
        s["state"] = "failing" if s["last_result"] == "fail" else "learning"
        s["due"] = s["last"] + timedelta(days=INTERVALS[box])
        s["overdue"] = (today - s["due"]).days
    return s


def weight_of(r, subject):
    w = r.subjects.get(subject, {}).get("weight", 1)
    return w if isinstance(w, int) else 1


# ---------------------------------------------------------------- commands

def cmd_log(a):
    r = load()
    if a.drill not in r.drills:
        die(f"unknown drill '{a.drill}'")
    dstatus = r.drills[a.drill].get("status")
    if dstatus == "draft":
        die(f"{a.drill} is a draft: write its Constraints, Done when, Vary it and Claude notes, "
            f"set 'status: active', then log the attempt")
    if dstatus == "retired":
        die(f"{a.drill} is retired; set 'status: active' first if it should be practised again")
    dt = at_or_now(a.at)
    ev = {"ts": stamp(dt), "type": "attempt", "drill": a.drill, "result": a.result, "min": a.min}
    if a.hints:
        ev["hints"] = a.hints
    if a.variant:
        ev["variant"] = a.variant
    if a.note:
        ev["note"] = a.note
    append_event(ev)
    s = drill_state(load(), a.drill, now().date())
    if s["state"] == "mastered":
        due = "never (mastered)"
    else:
        due = "next session" if s["box"] == 0 else s["due"].isoformat()
    print(f"logged {a.drill} {a.result} ({a.min} min) -> box {s['box']}, due {due}, "
          f"{s['attempts']} attempts, {s['fails']} fails")


def cmd_session(a):
    r = load()
    if a.subject not in r.subjects:
        die(f"unknown subject '{a.subject}'")
    ev = {"ts": stamp(at_or_now(a.at)), "type": "session", "subject": a.subject, "min": a.min}
    if a.note:
        ev["note"] = a.note
    append_event(ev)
    print(f"logged session {a.subject} {a.min} min")


def cmd_topic_set(a):
    r = load()
    t = r.topics.get(a.topic)
    if not t:
        die(f"unknown topic '{a.topic}' (use subject/topic, e.g. java-concurrency/volatile)")
    if a.status is None and a.confidence is None:
        die("give --status and/or --confidence")
    dt = at_or_now(a.at)
    ev = {"ts": stamp(dt), "type": "topic", "topic": a.topic}
    if a.status is not None:
        set_fm_field(t["_path"], "status", a.status)
        ev["status"] = a.status
    if a.confidence is not None:
        set_fm_field(t["_path"], "confidence", a.confidence)
        ev["confidence"] = a.confidence
    set_fm_field(t["_path"], "updated", dt.date().isoformat())
    append_event(ev)
    print(f"{a.topic}: " + ", ".join(f"{k}={ev[k]}" for k in ("status", "confidence") if k in ev))


def cmd_drill_new(a):
    r = load()
    subj = r.subjects.get(a.subject)
    if not subj:
        die(f"unknown subject '{a.subject}'")
    if f"{a.subject}/{a.topic}" not in r.topics:
        die(f"unknown topic '{a.subject}/{a.topic}' (create the topic file first)")
    code = subj.get("code")
    tags = [t.strip() for t in (a.tags or "").split(",") if t.strip()]
    unknown = [t for t in tags if t not in (subj.get("tags") or [])]
    if unknown:
        die(f"tags not allowed in {a.subject}: {', '.join(unknown)} (add them to subject.md tags first)")
    nums = [int(m.group(1)) for did in r.drills if (m := re.fullmatch(rf"{re.escape(str(code))}-(\d+)", did))]
    did = f"{code}-{(max(nums) + 1 if nums else 1):03d}"
    path = SUBJECTS / a.subject / "drills" / f"{did}.md"
    if path.exists():
        die(f"{rel(path)} already exists")
    tpl = (TEMPLATES / "drill.md").read_text(encoding="utf-8")
    values = {"id": did, "subject": a.subject, "topic": a.topic, "kind": a.kind, "minutes": str(a.minutes),
              "level": str(a.level), "tags": "[" + ", ".join(tags) + "]",
              "created": now().date().isoformat(), "title": a.title}
    for k, v in values.items():
        tpl = tpl.replace("{{" + k + "}}", v)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(tpl, encoding="utf-8")
    print(rel(path))


def cmd_pick(a):
    r = load()
    today = now().date()
    due, new = [], []
    for did, d in r.drills.items():
        if d.get("status") != "active":
            continue
        if a.subject and d.get("subject") != a.subject:
            continue
        if not a.subject and r.subjects.get(d.get("subject"), {}).get("status") != "active":
            continue
        if a.topic and d.get("topic") != a.topic:
            continue
        if a.kind and d.get("kind") != a.kind:
            continue
        if a.minutes and isinstance(d.get("minutes"), int) and d["minutes"] > a.minutes:
            continue
        s = drill_state(r, did, today)
        if a.most_failed:
            if s["fails"]:
                due.append(((s["fails"], s["last_fail"]),
                            f"failed {s['fails']}x, last fail {s['last_fail']}, now {s['state']}", d))
            continue
        if s["state"] == "new":
            tstatus = r.topics.get(f"{d.get('subject')}/{d.get('topic')}", {}).get("status")
            if a.new or tstatus in ("learning", "practising"):
                t = r.topics.get(f"{d.get('subject')}/{d.get('topic')}", {})
                new.append(((t.get("phase", 99), t.get("order", 99), did), f"new, topic {tstatus}", d))
            continue
        if a.new:
            continue
        if s["state"] == "mastered":
            if a.all:
                due.append(((-1000,), "mastered", d))
            continue
        if s["overdue"] < 0 and not a.all:
            continue
        score = max(s["overdue"], 0) * 2 + s["fails_30d"] * 3 + (5 if s["box"] == 0 else 0) \
            + weight_of(r, d.get("subject"))
        bits = []
        if s["fails"]:
            bits.append(f"failed {s['fails']}x, last {s['last_fail']}")
        if s["overdue"] > 0:
            bits.append(f"overdue {s['overdue']}d")
        elif s["overdue"] == 0:
            bits.append("due today")
        else:
            bits.append(f"due {s['due']}")
        bits.append(f"box {s['box']}")
        due.append(((score,), ", ".join(bits), d))
    due.sort(key=lambda x: x[0], reverse=True)
    new.sort(key=lambda x: x[0])
    rows = (due + new)[: a.limit]
    if not rows:
        print("Nothing due that fits. Try --new (unstarted drills) or --all.")
        return
    print(f"{'#':<3}{'id':<10}{'drill':<42}{'kind':<9}{'min':<5}why")
    for i, (_, why, d) in enumerate(rows, 1):
        title = d.get("_title") or ""
        title = title if len(title) <= 40 else title[:39] + "~"
        print(f"{i:<3}{d.get('id', ''):<10}{title:<42}{d.get('kind', ''):<9}{str(d.get('minutes', '')):<5}{why}")


def cmd_show(a):
    r = load()
    d = r.drills.get(a.drill)
    if not d:
        die(f"unknown drill '{a.drill}'")
    s = drill_state(r, a.drill, now().date())
    print(f"{a.drill}  {d.get('_title')}")
    print(f"  {d.get('subject')}/{d.get('topic')} · {d.get('kind')} · {d.get('minutes')} min · level {d.get('level')}"
          f" · {d.get('status')} · {rel(d['_path'])}")
    due = "-" if s["due"] is None else ("next session" if s["box"] == 0 else s["due"].isoformat())
    print(f"  state {s['state']} · box {s['box']} · due {due} · {s['attempts']} attempts, {s['fails']} fails")
    for e in s["history"]:
        extra = " · ".join(x for x in (e.get("variant"), e.get("note")) if x)
        hints = f" {e['hints']} hints" if e.get("hints") else ""
        print(f"  {e['_dt'].date()}  {e.get('result'):<5} {e.get('min')} min{hints}  {extra}".rstrip())


def cmd_check(a):
    r = load()
    errs = list(r.problems)
    codes = {}
    for sid, s in r.subjects.items():
        p = rel(s["_path"])
        for k in SUBJECT_REQ:
            if k not in s:
                errs.append(f"{p}: missing '{k}'")
        if s.get("id") not in (None, sid):
            errs.append(f"{p}: id '{s.get('id')}' does not match folder '{sid}'")
        code = s.get("code")
        if code is not None:
            if not re.fullmatch(r"[a-z0-9]{2,5}", str(code)):
                errs.append(f"{p}: code '{code}' must be 2-5 lowercase letters/digits")
            elif code in codes:
                errs.append(f"{p}: code '{code}' already used by {codes[code]}")
            codes[code] = sid
        if "status" in s and s["status"] not in SUBJECT_STATUS:
            errs.append(f"{p}: status '{s['status']}' not in {SUBJECT_STATUS}")
        if "weight" in s and not (isinstance(s["weight"], int) and 1 <= s["weight"] <= 5):
            errs.append(f"{p}: weight must be 1-5")
        if "started" in s and not DATE_RE.fullmatch(str(s["started"])):
            errs.append(f"{p}: started must be YYYY-MM-DD")
        if "tags" in s and not isinstance(s["tags"], list):
            errs.append(f"{p}: tags must be a [list]")
    for key, t in r.topics.items():
        p, sid = rel(t["_path"]), key.split("/")[0]
        if t.get("_nofm"):
            errs.append(f"{p}: no frontmatter")
            continue
        for k in TOPIC_REQ:
            if k not in t:
                errs.append(f"{p}: missing '{k}'")
        if t.get("subject") not in (None, sid):
            errs.append(f"{p}: subject '{t.get('subject')}' does not match folder '{sid}'")
        if "status" in t and t["status"] not in TOPIC_STATUS:
            errs.append(f"{p}: status '{t['status']}' not in {TOPIC_STATUS}")
        if "confidence" in t and not (isinstance(t["confidence"], int) and 1 <= t["confidence"] <= 5):
            errs.append(f"{p}: confidence must be 1-5")
        o = str(t.get("origin", ""))
        if "origin" in t and not (o in ("baseline", "added") or re.fullmatch(r"split:[a-z0-9-]+", o)):
            errs.append(f"{p}: origin must be baseline, added or split:<topic>")
        for k in ("phase", "order"):
            if k in t and not isinstance(t[k], int):
                errs.append(f"{p}: {k} must be a number")
        if "added" in t and not DATE_RE.fullmatch(str(t["added"])):
            errs.append(f"{p}: added must be YYYY-MM-DD")
    for did, d in r.drills.items():
        p = rel(d["_path"])
        if d.get("_nofm"):
            errs.append(f"{p}: no frontmatter")
            continue
        for k in DRILL_REQ:
            if k not in d:
                errs.append(f"{p}: missing '{k}'")
        if d["_path"].stem != did:
            errs.append(f"{p}: file name does not match id '{did}'")
        sid = d["_path"].parent.parent.name
        if d.get("subject") not in (None, sid):
            errs.append(f"{p}: subject '{d.get('subject')}' does not match folder '{sid}'")
        code = r.subjects.get(sid, {}).get("code")
        if code and not re.fullmatch(rf"{re.escape(str(code))}-\d{{3,}}", did):
            errs.append(f"{p}: id must look like {code}-NNN")
        if "topic" in d and f"{sid}/{d['topic']}" not in r.topics:
            errs.append(f"{p}: topic '{d['topic']}' has no file in subjects/{sid}/topics/")
        if "kind" in d and d["kind"] not in KINDS:
            errs.append(f"{p}: kind '{d['kind']}' not in {KINDS}")
        if "minutes" in d and not (isinstance(d["minutes"], int) and d["minutes"] > 0):
            errs.append(f"{p}: minutes must be a positive number")
        if "level" in d and d["level"] not in (1, 2, 3):
            errs.append(f"{p}: level must be 1, 2 or 3")
        if "status" in d and d["status"] not in DRILL_STATUS:
            errs.append(f"{p}: status '{d['status']}' not in {DRILL_STATUS}")
        if "created" in d and not DATE_RE.fullmatch(str(d["created"])):
            errs.append(f"{p}: created must be YYYY-MM-DD")
        allowed = r.subjects.get(sid, {}).get("tags") or []
        for tag in d.get("tags") or []:
            if tag not in allowed:
                errs.append(f"{p}: tag '{tag}' not in subjects/{sid}/subject.md tags")
        body = d.get("_body", "")
        if d.get("status") == "draft":
            continue
        for sec in DRILL_SECTIONS:
            if not re.search(rf"^{re.escape(sec)}\s*$", body, re.M):
                errs.append(f"{p}: missing section '{sec}'")
        if "<The goal, stated" in body or "{{" in body:
            errs.append(f"{p}: template placeholders not filled in")
    last_topic = {}
    for e in r.events:
        where = f"data/log.jsonl:{e['_line']}"
        typ = e.get("type")
        if typ not in EVENT_TYPES:
            errs.append(f"{where}: type '{typ}' not in {EVENT_TYPES}")
            continue
        if e["_dt"] is None:
            errs.append(f"{where}: bad ts '{e.get('ts')}'")
        if typ == "attempt":
            if e.get("drill") not in r.drills:
                errs.append(f"{where}: unknown drill '{e.get('drill')}'")
            if e.get("result") not in GRADES:
                errs.append(f"{where}: result '{e.get('result')}' not in {GRADES}")
            if not (isinstance(e.get("min"), int) and e["min"] >= 0):
                errs.append(f"{where}: min must be a number")
            if "hints" in e and not isinstance(e["hints"], int):
                errs.append(f"{where}: hints must be a number")
        elif typ == "topic":
            if e.get("topic") not in r.topics:
                errs.append(f"{where}: unknown topic '{e.get('topic')}'")
            if "status" in e and e["status"] not in TOPIC_STATUS:
                errs.append(f"{where}: status '{e['status']}' not valid")
            if "confidence" in e and not (isinstance(e["confidence"], int) and 1 <= e["confidence"] <= 5):
                errs.append(f"{where}: confidence must be 1-5")
            for k in ("status", "confidence"):
                if k in e:
                    last_topic[(e.get("topic"), k)] = (e[k], where)
        elif typ == "session":
            if e.get("subject") not in r.subjects:
                errs.append(f"{where}: unknown subject '{e.get('subject')}'")
            if not (isinstance(e.get("min"), int) and e["min"] >= 0):
                errs.append(f"{where}: min must be a number")
    for (topic, k), (val, where) in last_topic.items():
        t = r.topics.get(topic)
        if t is not None and t.get(k) != val:
            errs.append(f"{rel(t['_path'])}: {k} is '{t.get(k)}' but the log ({where}) says '{val}'; "
                        f"use cu topic set, never edit by hand")
    if errs:
        for e in errs:
            print("ERROR " + e)
        print(f"{len(errs)} problem(s)")
        sys.exit(1)
    print(f"OK: {len(r.subjects)} subjects, {len(r.topics)} topics, {len(r.drills)} drills, {len(r.events)} events")


# ---------------------------------------------------------------- cli

def main(argv=None):
    ap = argparse.ArgumentParser(prog="cu", description="career-upgrade CLI (see tools/schema.md)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("log", help="record a drill attempt")
    p.add_argument("drill")
    p.add_argument("result", choices=GRADES)
    p.add_argument("--min", type=int, required=True, help="minutes the timed build took")
    p.add_argument("--hints", type=int, default=0)
    p.add_argument("--variant", help="what was varied this time")
    p.add_argument("--note", help="what went wrong or right, one line")
    p.add_argument("--at", help="YYYY-MM-DD or ISO datetime, for backfilling")
    p.set_defaults(fn=cmd_log)

    p = sub.add_parser("session", help="record study time for a subject")
    p.add_argument("subject")
    p.add_argument("--min", type=int, required=True)
    p.add_argument("--note")
    p.add_argument("--at")
    p.set_defaults(fn=cmd_session)

    p = sub.add_parser("topic", help="topic commands")
    tsub = p.add_subparsers(dest="tcmd", required=True)
    q = tsub.add_parser("set", help="change a topic's status and/or confidence")
    q.add_argument("topic", help="subject/topic")
    q.add_argument("--status", choices=TOPIC_STATUS)
    q.add_argument("--confidence", type=int, choices=range(1, 6))
    q.add_argument("--at")
    q.set_defaults(fn=cmd_topic_set)

    p = sub.add_parser("drill", help="drill commands")
    dsub = p.add_subparsers(dest="dcmd", required=True)
    q = dsub.add_parser("new", help="create a drill file from _templates/drill.md with the next id")
    q.add_argument("subject")
    q.add_argument("--topic", required=True)
    q.add_argument("--kind", required=True, choices=KINDS)
    q.add_argument("--minutes", type=int, required=True)
    q.add_argument("--level", type=int, default=2, choices=(1, 2, 3))
    q.add_argument("--tags", help="comma-separated, must be in subject.md tags")
    q.add_argument("--title", required=True)
    q.set_defaults(fn=cmd_drill_new)

    p = sub.add_parser("pick", help="what to drill now")
    p.add_argument("--subject")
    p.add_argument("--topic")
    p.add_argument("--kind", choices=KINDS)
    p.add_argument("--minutes", type=int, help="only drills that fit this many minutes")
    p.add_argument("--most-failed", action="store_true", help="rank by total fails instead")
    p.add_argument("--new", action="store_true", help="only drills never attempted")
    p.add_argument("--all", action="store_true", help="include not-yet-due and mastered drills")
    p.add_argument("--limit", type=int, default=5)
    p.set_defaults(fn=cmd_pick)

    p = sub.add_parser("show", help="one drill: state and attempt history")
    p.add_argument("drill")
    p.set_defaults(fn=cmd_show)

    p = sub.add_parser("check", help="validate subjects, topics, drills and the log")
    p.set_defaults(fn=cmd_check)

    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
