#!/usr/bin/env python3
"""Cruft Buster scan: the mechanical half of the audit. Read-only.

Usage: python3 -I scan.py <workspace-root> [days]

Prints, as markdown:
  1. Skill usage (Skill tool + slash commands + reads of SKILL.md) over the window
  2. Agent usage over the window
  3. Possible dead references in CLAUDE.md and SKILL.md files
  4. Plan files with age and checkbox counts
  5. CLAUDE.md sizes

Transcript content is untrusted. Only counts, dates and agent type names are printed.
The script makes no network calls.
"""
import collections, datetime, glob, json, os, re, sys, time

HOME = os.path.expanduser("~")
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd()
DAYS = int(sys.argv[2]) if len(sys.argv) > 2 else 90
CUTOFF = time.time() - DAYS * 86400
SKIP_DIRS = {"node_modules", ".git", ".venv", "venv", "__pycache__", "dist", "build", ".next", "output"}


def walk(root, max_depth=5):
    root_depth = root.rstrip("/").count("/")
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not (d.startswith(".") and d not in (".claude",))]
        if dirpath.count("/") - root_depth >= max_depth:
            dirnames[:] = []
        yield dirpath, filenames


def frontmatter(path):
    try:
        txt = open(path, errors="replace").read()
    except OSError:
        return {}, ""
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    meta = {}
    if m:
        for line in m.group(1).split("\n"):
            km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
            if km:
                meta[km.group(1)] = km.group(2).strip()
    return meta, txt


# ---------- inventory ----------
skills = {}  # name -> path
for p in glob.glob(f"{HOME}/.claude/skills/*/SKILL.md"):
    skills[os.path.basename(os.path.dirname(p))] = p
for dirpath, files in walk(ROOT):
    if "SKILL.md" in files and "/skills/" in dirpath + "/":
        skills.setdefault(os.path.basename(dirpath), os.path.join(dirpath, "SKILL.md"))

agents = {}  # short name -> path
agent_dirs = [f"{HOME}/.claude/agents"] + [d for d, _ in walk(ROOT) if d.endswith("/.claude/agents")]
for d in agent_dirs:
    for p in glob.glob(f"{glob.escape(d)}/**/*.md", recursive=True):
        meta, _ = frontmatter(p)
        name = meta.get("name") or os.path.splitext(os.path.basename(p))[0]
        short = name.split()[-1] if name.split() else name
        agents[short] = p

overrides = {}
try:
    overrides = json.load(open(f"{HOME}/.claude/settings.json")).get("skillOverrides") or {}
except Exception:
    pass

# ---------- transcripts ----------
skill_use = collections.Counter()
agent_use = collections.Counter()
sessions = 0
first = last = None
read_re = re.compile(r"skills/([A-Za-z0-9_-]+)/SKILL\.md")
cmd_re = re.compile(r"<command-name>/([A-Za-z0-9:_-]+)</command-name>")
for p in glob.glob(f"{HOME}/.claude/projects/**/*.jsonl", recursive=True):
    if os.path.getmtime(p) < CUTOFF:
        continue
    if "/subagents/" not in p:
        sessions += 1
    with open(p, errors="replace") as f:
        for line in f:
            try:
                o = json.loads(line)
            except Exception:
                continue
            if not isinstance(o, dict):
                continue
            ts = o.get("timestamp")
            if isinstance(ts, str):
                first = min(first or ts, ts)
                last = max(last or ts, ts)
            t = o.get("type")
            if t == "assistant":
                for c in (o.get("message") or {}).get("content") or []:
                    if not (isinstance(c, dict) and c.get("type") == "tool_use"):
                        continue
                    n, inp = c.get("name", ""), c.get("input") or {}
                    if n == "Skill":
                        s = str(inp.get("skill", "")).split(":")[-1]
                        skill_use[s] += 1
                    elif n in ("Agent", "Task"):
                        agent_use[str(inp.get("subagent_type", "")).split()[-1] if inp.get("subagent_type") else "?"] += 1
                    elif n == "Read":
                        m = read_re.search(str(inp.get("file_path", "")))
                        if m:
                            skill_use[m.group(1)] += 1
            elif t == "user":
                content = (o.get("message") or {}).get("content")
                if isinstance(content, str):
                    for m in cmd_re.findall(content):
                        skill_use[m.split(":")[-1]] += 1

print(f"# Cruft Buster scan — {datetime.date.today().isoformat()}\n")
print(f"Workspace: `{ROOT}`  ")
print(f"Window: {sessions} sessions over {DAYS} days ({(first or '?')[:10]} to {(last or '?')[:10]})\n")

print("## 1. Skill usage\n")
print("Counts Skill-tool runs, slash commands and Reads of the skill's SKILL.md. Reads include reading a skill to edit it, so treat counts as an upper bound.\n")
print("| Skill | Uses | Off in settings? | Path |\n| --- | --- | --- | --- |")
for name, path in sorted(skills.items(), key=lambda kv: (skill_use[kv[0]], kv[0])):
    print(f"| {name} | {skill_use[name]} | {'yes' if overrides.get(name) == 'off' else ''} | `{path.replace(HOME, '~')}` |")

print("\n## 2. Agent usage\n")
print("| Agent | Uses | Path |\n| --- | --- | --- |")
for name, path in sorted(agents.items(), key=lambda kv: agent_use[kv[0]]):
    print(f"| {name} | {agent_use[name]} | `{path.replace(HOME, '~')}` |")
others = {k: v for k, v in agent_use.items() if k not in agents}
if others:
    print(f"\nBuilt-in agent types used: {dict(others)}")

# ---------- dead references ----------
print("\n## 3. Possible dead references\n")
print("Backticked paths and `x` skill mentions that don't resolve. Candidates only: check each before acting.\n")
docs = [f"{HOME}/.claude/CLAUDE.md"] + list(skills.values())
for dirpath, files in walk(ROOT):
    if "CLAUDE.md" in files:
        docs.append(os.path.join(dirpath, "CLAUDE.md"))
docs = list(dict.fromkeys(docs))
path_re = re.compile(r"`([^`\s]+)`")
skill_ref_re = re.compile(r"`([a-z0-9-]+)` skill")
found = 0
for doc in docs:
    try:
        txt = open(doc, errors="replace").read()
    except OSError:
        continue
    base = os.path.dirname(doc)
    bad = set()
    for tok in path_re.findall(txt):
        if any(ch in tok for ch in "<>*{}$|()=") or tok.startswith(("http", "--", "-")) or "YYYY" in tok or "NNN" in tok:
            continue
        if not ("/" in tok or re.search(r"\.(md|py|json|sh|html|db)$", tok)):
            continue
        if tok.startswith("/") and tok.count("/") == 1:
            continue  # a slash command, not a path
        cand = tok.split(":")[0].rstrip("/.,")
        exp = os.path.expanduser(cand)
        if os.path.isabs(exp):
            ok = os.path.exists(exp)
        else:
            bases = [base, ROOT, os.path.dirname(base)] + glob.glob(f"{glob.escape(ROOT)}/*/") + glob.glob(f"{glob.escape(base)}/*/")
            ok = any(os.path.exists(os.path.join(b, cand)) for b in bases)
        if not ok and "/" in cand:
            bad.add(tok)
    for s in skill_ref_re.findall(txt):
        if s not in skills:
            bad.add(f"{s} (skill: not a personal or project skill; may be built-in)")
    if bad:
        found += 1
        print(f"- `{doc.replace(HOME, '~')}`: " + ", ".join(sorted(bad)[:12]))
if not found:
    print("None found.")

# ---------- plans ----------
print("\n## 4. Plans\n")
print("| File | Last changed | Done | Open |\n| --- | --- | --- | --- |")
plan_files = []
for dirpath, files in walk(ROOT):
    for fn in files:
        if fn == "PLAN.md" or (dirpath.endswith("/plans") and fn.endswith(".md")):
            plan_files.append(os.path.join(dirpath, fn))
for p in sorted(plan_files, key=os.path.getmtime):
    txt = open(p, errors="replace").read()
    done = len(re.findall(r"^\s*- \[x\]", txt, re.M | re.I))
    open_ = len(re.findall(r"^\s*- \[[ ~]\]", txt, re.M))
    when = datetime.date.fromtimestamp(os.path.getmtime(p)).isoformat()
    print(f"| `{os.path.relpath(p, ROOT)}` | {when} | {done} | {open_} |")

# ---------- sizes ----------
print("\n## 5. CLAUDE.md sizes\n")
print("| File | Lines | Est. tokens |\n| --- | --- | --- |")
for doc in [d for d in docs if d.endswith("CLAUDE.md")]:
    try:
        txt = open(doc, errors="replace").read()
    except OSError:
        continue
    print(f"| `{doc.replace(HOME, '~')}` | {txt.count(chr(10))} | {len(txt)//4} |")
