#!/usr/bin/env python3
"""Daily Review: finds and reads recent Claude Code sessions, leaving out private folders.

  python3 -I sessions.py setup --log DIR (--private DIR [DIR ...] | --no-private)
  python3 -I sessions.py list [--from YYYY-MM-DD] [--to YYYY-MM-DD]
  python3 -I sessions.py read ID --from YYYY-MM-DD --to YYYY-MM-DD

A session is left out completely if it ever worked in a private folder, if the folder's path
appears anywhere in it, or if one of its commands pointed at the folder with a shorter path.
Nothing from a left-out session is printed except a count.
Session files are only read, never changed. The script makes no network calls.
"""
import argparse, datetime as dt, fnmatch, glob, json, os, re, shlex, sys

BASE = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
CONFIG = os.path.join(BASE, "daily-review.json")
MAX_DAYS, MAX_MESSAGE, MAX_SESSION = 7, 1200, 40000

NOISE = re.compile(r"<(system-reminder|task-notification|local-command-\w+|command-message|command-args)\b.*?</\1>", re.S)
TAG = re.compile(r"</?command-name>")
NOTE = re.compile(r"\b(note for (the |my )?daily review|daily review note)\b", re.I)
SECRETS = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(-----END [A-Z ]*PRIVATE KEY-----|$)"
    r"|\b(sk-|[srp]k_(live|test)_|whsec_|ghp_|gho_|github_pat_|xox[abprs]-|AKIA|AIza)[\w-]{10,}"
    r"|(?<=[Bb]earer )[\w.~+/-]{16,}=*", re.S)
NAMED_SECRETS = re.compile(
    r"((?:password|passphrase|passwd|api[_-]?key|token|secret)[\"']?\s*[=:]\s*|(?:password|passphrase) is\s+)"
    r"(\"[^\"\n]+\"|'[^'\n]+'|\S+)", re.I)


def hide(text):
    return NAMED_SECRETS.sub(r"\1[hidden]", SECRETS.sub("[hidden]", text))


def stop(message):
    sys.exit("STOP: " + message)


def full(path):
    return os.path.abspath(os.path.expanduser(path)).rstrip(os.sep)


def load():
    if not os.path.exists(CONFIG):
        stop("not set up yet. Run setup first.")
    try:
        with open(CONFIG, encoding="utf-8") as f:
            c = json.load(f)
        ok = (isinstance(c["log"], str) and isinstance(c["private"], list)
              and all(isinstance(p, str) and os.path.isabs(p) for p in c["private"]))
    except (ValueError, KeyError, TypeError, OSError):
        ok = False
    if not ok:
        stop(f"can't read the settings in {CONFIG}, so no sessions were opened. Run setup again.")
    return c


def private_patterns(folders):
    """Match a folder's path however it's written: full, with ~, with escaped spaces, or as a project key."""
    home, out = os.path.expanduser("~"), []
    for folder in folders:
        for p in {folder, os.path.realpath(folder)}:
            forms = [p] + (["~" + p[len(home):], "$HOME" + p[len(home):]] if p.startswith(home + os.sep) else [])
            forms.append(re.sub(r"[^A-Za-z0-9]", "-", p))
            out += [re.compile(re.escape(x.replace("\\", "")) + r"(?![\w])", re.I) for x in forms]
    return out


def records(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if isinstance(r, dict):
                yield r


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield k
            yield from strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v)


def relative_patterns(path, folders):
    """The same folders, written relative to wherever this session was working."""
    out, cwds = [], {r["cwd"] for r in records(path) if isinstance(r.get("cwd"), str)}
    for cwd in cwds:
        for folder in folders:
            rel = os.path.relpath(folder, cwd)
            if rel != "." and rel.strip("./"):
                # One word, like "health", needs a slash after it. Otherwise any mention of the word would match.
                end = r"(?!\w)" if "/" in rel.replace("../", "") else "/"
                out.append(re.compile(r"(?<![\w-])" + re.escape(rel) + end, re.I))
    return out


def same_name(name, pattern):
    """Compare one part of a path. The pattern can use * and ?, or be ordinary text like "[6-1]"."""
    try:
        return name == pattern or fnmatch.fnmatchcase(name, pattern)
    except re.error:
        return False


def inside(path, folders):
    """True if the path is a private folder or something in one. Understands * and ? in the path."""
    parts = os.path.normpath(path).lower().split(os.sep)
    for f in folders:
        private = f.lower().split(os.sep)
        if len(parts) >= len(private) and all(same_name(b, a) for a, b in zip(parts, private)):
            return True
    return False


def split_command(command):
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split, lexer.commenters = True, ""
        return list(lexer)
    except ValueError:
        return [w.strip("\"'") for w in re.findall(r"\"[^\"\n]*\"|'[^'\n]*'|[^\s;|&()<>]+", command)]


def spread(word):
    """Turn {a,b}/c into a/c and b/c, the way a shell does."""
    found = re.search(r"\{([^{}]*,[^{}]*)\}", word)
    if not found or len(word) > 500:
        return [word]
    return [w for part in found[1].split(",") for w in spread(word[:found.start()] + part + word[found.end():])][:200]


def command_opens(words, start, folders):
    """Follow a command's folder changes (cd, pushd, -C) and check each path it names along the way."""
    here, places = start, [start]
    for before, word in zip([""] + words, words):
        if before in ("-c", "-lc", "eval") and any(command_opens(split_command(word), p, folders) for p in places):
            return True
        for w in {x for part in spread(word) for x in (part, *re.split("[=:]", part))}:
            if w and any(inside(os.path.join(p, os.path.expanduser(w)), folders) for p in places):
                return True
        if before in ("cd", "pushd", "-C"):
            here = os.path.join(here, os.path.expanduser(word))
            places.append(here)
    return False


def tool_opens(record, cwds, folders):
    """True if a tool call, or a command the user ran with !, pointed at a private folder."""
    message = record.get("message") if isinstance(record, dict) else None
    content = message.get("content") if isinstance(message, dict) else None
    blocks = content if isinstance(content, list) else [{"type": "text", "text": content}]
    for b in blocks:
        if not isinstance(b, dict):
            continue
        given = b.get("input") if b.get("type") == "tool_use" else None
        given = given if isinstance(given, dict) else {}
        commands = [given["command"]] if isinstance(given.get("command"), str) else []
        if isinstance(b.get("text"), str):
            commands += re.findall(r"<bash-input>(.*?)</bash-input>", b["text"], re.S)
        commands = [split_command(c) for c in commands]
        paths = [v for k, v in given.items() if k != "command" and isinstance(v, str) and len(v) < 1000]
        for cwd in cwds:
            if any(command_opens(c, cwd, folders) for c in commands):
                return True
            if any(inside(os.path.join(cwd, v), folders) for v in paths):
                return True
    return False


def is_private(path, folders):
    if not folders:
        return False
    patterns = private_patterns(folders) + relative_patterns(path, folders)
    folders = {x for f in folders for x in (f, os.path.realpath(f))}
    cwds = {r["cwd"] for r in records(path) if isinstance(r.get("cwd"), str)}
    if any(p.search(path) for p in patterns):
        return True
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                record = json.loads(line)
                parts = strings(record)
            except ValueError:
                record, parts = None, [line]
            if any(p.search(s.replace("\\", "")) for s in parts for p in patterns):
                return True
            if tool_opens(record, cwds, folders):
                return True
    return False


def day(stamp):
    try:
        return dt.datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone().date()
    except (ValueError, AttributeError):
        return None


def messages(path, start, end):
    for r in records(path):
        if r.get("type") not in ("user", "assistant") or any(
                r.get(k) for k in ("isSidechain", "isMeta", "isCompactSummary", "isVisibleInTranscriptOnly")):
            continue
        d = day(r.get("timestamp"))
        if not d or not start <= d <= end:
            continue
        content = (r.get("message") or {}).get("content")
        if isinstance(content, list):
            content = "\n".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
        if not isinstance(content, str):
            continue
        text = hide(TAG.sub("", NOISE.sub("", content))).strip()
        if text:
            yield r["type"], d, text


def title(path):
    found = {}
    for r in records(path):
        if r.get("type") in ("custom-title", "ai-title"):
            found[r["type"]] = r.get("customTitle") or r.get("aiTitle")
    return hide(str(found.get("custom-title") or found.get("ai-title") or "Untitled"))[:90]


def folder(path):
    return next((os.path.basename(r["cwd"]) for r in records(path) if r.get("cwd")), "unknown folder")


def files(start):
    """Main session files changed on or after the start day."""
    first = dt.datetime.combine(start, dt.time()).timestamp()
    return sorted((p for p in glob.glob(os.path.join(BASE, "projects", "*", "*.jsonl")) if os.path.getmtime(p) >= first),
                  key=os.path.getmtime)


def last_log(log):
    days = [m.group(1) for f in (os.listdir(log) if os.path.isdir(log) else [])
            for m in [re.fullmatch(r"(\d{4}-\d\d-\d\d)\.md", f)] if m]
    return max((dt.date.fromisoformat(d) for d in days), default=None)


def setup(a):
    log, private = full(a.log), [full(p) for p in a.private or []]
    for p in private:
        if not os.path.isdir(p):
            stop(f"{p} isn't a folder. Nothing was saved. Check the spelling, because a wrong path wouldn't protect anything.")
        if p in (os.path.expanduser("~"), os.sep):
            stop(f"{p} covers every session. Choose narrower folders.")
    os.makedirs(log, exist_ok=True)
    with open(CONFIG, "w", encoding="utf-8") as f:
        json.dump({"log": log, "private": private}, f, indent=2, ensure_ascii=False)
    print(f"Saved to {CONFIG}\nLogs go in: {log}\nNever read: {', '.join(private) or 'nothing set'}")


def list_sessions(a, c):
    yesterday = dt.date.today() - dt.timedelta(days=1)
    end = a.to or a.start or yesterday
    note, start = "", a.start or a.to
    if not start:
        last = last_log(c["log"])
        if last and last >= yesterday:
            stop(f"already reviewed through {last}. To redo a day, give its date.")
        start = last + dt.timedelta(days=1) if last else yesterday
        oldest = end - dt.timedelta(days=MAX_DAYS - 1)
        if start < oldest:
            note, start = f"\nThe last log is from {last}. Reviewing only the last {MAX_DAYS} days.", oldest
    if start > end:
        stop("the start date is after the end date.")
    left_out, rows = 0, []
    for p in files(start):
        if is_private(p, c["private"]):
            left_out += any(True for _ in messages(p, start, end))
            continue
        m = list(messages(p, start, end))
        mine = [t for role, _, t in m if role == "user"]
        if mine:
            rows.append((os.path.basename(p)[:-6], folder(p), title(p), len(mine), any(NOTE.search(t) for t in mine)))
    print(f"Reviewing {start} ({start:%A}) through {end} ({end:%A}){note}")
    print(f"Log file: {os.path.join(c['log'], f'{end}.md')}")
    print(f"Left out as private: {left_out}\n")
    if not rows:
        print("No sessions found.")
        return
    print("| ID | Folder | Title | Your messages | Has a note |\n| --- | --- | --- | --- | --- |")
    for i, f, t, n, flag in rows:
        print(f"| {i} | {f} | {t.replace('|', '/')} | {n} | {'yes' if flag else ''} |")


def read_session(a, c):
    if not re.fullmatch(r"[\w-]+", a.id):
        stop("that isn't a session ID.")
    found = [p for p in files(a.start) if os.path.basename(p) == a.id + ".jsonl"]
    if not found:
        stop("no session with that ID in this range.")
    if any(is_private(p, c["private"]) for p in found):
        stop("that session is private, so it wasn't read.")
    used = 0
    for role, d, text in messages(found[0], a.start, a.to):
        mark = " NOTE" if role == "user" and NOTE.search(text) else ""
        short = text if mark or len(text) <= MAX_MESSAGE else text[:MAX_MESSAGE] + " [cut]"
        used += len(short)
        if used > MAX_SESSION and not mark:
            continue
        print(f"[{d} {'YOU' if role == 'user' else 'CLAUDE'}{mark}] {short}\n")
    if used > MAX_SESSION:
        print("[Long session: only the first part and any notes are shown.]")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="do", required=True)
    s = sub.add_parser("setup")
    s.add_argument("--log", required=True)
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument("--private", nargs="+")
    g.add_argument("--no-private", action="store_true")
    for name in ("list", "read"):
        s = sub.add_parser(name)
        if name == "read":
            s.add_argument("id")
        s.add_argument("--from", dest="start", type=dt.date.fromisoformat, required=name == "read")
        s.add_argument("--to", type=dt.date.fromisoformat, required=name == "read")
    a = ap.parse_args()
    if a.do == "setup":
        return setup(a)
    c = load()
    (list_sessions if a.do == "list" else read_session)(a, c)


if __name__ == "__main__":
    main()
