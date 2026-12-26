#!/usr/bin/env python3
"""Look someone up in the Mac Contacts app or a LinkedIn data export.

Read-only: it never changes a contact, a message or a file, and it doesn't use the internet.

  find_person.py contacts "Full Name"
  find_person.py linkedin "Full Name" --export FOLDER [--url PROFILE_URL] [--last 5]
"""
import argparse
import csv
import html
import json
import platform
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

MAX_PEOPLE = 10
MAX_CHARS = 400

CONTACTS_JS = """
function run(argv) {
  const found = Application('Contacts').people.whose({name: {_contains: argv[0]}})();
  const all = (list) => { try { return list().map(x => x.value()).filter(Boolean) } catch (e) { return [] } };
  const one = (f) => { try { return f() || '' } catch (e) { return '' } };
  return JSON.stringify({total: found.length, people: found.slice(0, %d).map(p => ({
    name: one(() => p.name()), title: one(() => p.jobTitle()), company: one(() => p.organization()),
    emails: all(p.emails), links: all(p.urls)}))});
}
""" % MAX_PEOPLE


def words(text):
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.findall(r"\w+", text.casefold())


def matches(query, name):
    wanted = words(query)
    return bool(wanted) and set(wanted) <= set(words(name))


def clean(text):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = " ".join(text.split())
    return text if len(text) <= MAX_CHARS else text[:MAX_CHARS].rstrip() + "..."


def profile(url):
    url = (url or "").strip().split("?")[0].rstrip("/")
    return re.sub(r"^https?://(www\.)?", "https://www.", url)


def read_csv(path, first_column):
    """Read a CSV, skipping any notes LinkedIn puts above the headings."""
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", errors="replace", newline="") as f:
        lines = f.read().splitlines(keepends=True)
    for i, line in enumerate(lines):
        if line.lstrip('"').startswith(first_column):
            return list(csv.DictReader(lines[i:]))
    return []


def newest_export(folder):
    """Accept an export folder, or a folder that holds several exports."""
    folder = Path(folder).expanduser()
    if not folder.is_dir():
        sys.exit(f"Folder not found: {folder}")
    options = [d for d in [folder, *folder.iterdir()]
               if d.is_dir() and ((d / "messages.csv").is_file() or (d / "Connections.csv").is_file())]
    if not options:
        sys.exit("No messages.csv or Connections.csv in that folder. Unzip the export first.")
    return max(options, key=lambda d: max(
        (d / n).stat().st_mtime for n in ("messages.csv", "Connections.csv") if (d / n).is_file()))


def linkedin(name, folder, url=None, last=5):
    export = newest_export(folder)
    people = {}
    for row in read_csv(export / "Connections.csv", "First Name"):
        full = f"{row.get('First Name') or ''} {row.get('Last Name') or ''}".strip()
        if matches(name, full):
            link = profile(row.get("URL"))
            people[link or full] = {
                "name": full, "profile": link, "company": row.get("Company") or "",
                "title": row.get("Position") or "", "connected": row.get("Connected On") or "",
                "messages": []}

    for row in read_csv(export / "messages.csv", "CONVERSATION ID"):
        links = [profile(u) for u in (row.get("RECIPIENT PROFILE URLS") or "").split(",") if u.strip()]
        if len(links) > 1 or (row.get("FOLDER") or "").upper() == "SPAM":
            continue  # group chats and spam
        if (row.get("IS MESSAGE DRAFT") or "").lower() == "yes":
            continue
        sender, to = row.get("FROM") or "", row.get("TO") or ""
        if matches(name, sender):
            who, link, direction = sender, profile(row.get("SENDER PROFILE URL")), "from them"
        elif matches(name, to):
            who, link, direction = to, links[0] if links else "", "from you"
        else:
            continue
        person = people.setdefault(link or who, {
            "name": who, "profile": link, "company": "", "title": "", "connected": "", "messages": []})
        person["messages"].append({
            "date": (row.get("DATE") or "")[:16], "direction": direction, "text": clean(row.get("CONTENT"))})

    found = list(people.values())
    if url:
        found = [p for p in found if p["profile"] == profile(url)]
    exact = [p for p in found if words(p["name"]) == words(name)]
    found = exact or found

    result = {"export": export.name, "matches": len(found)}
    if len(found) > 1:  # don't show anyone's messages until we know who it is
        result["which_one"] = [{k: p[k] for k in ("name", "company", "title", "profile")}
                               for p in found[:MAX_PEOPLE]]
    elif found:
        person = found[0]
        messages = sorted(person.pop("messages"), key=lambda m: m["date"])
        result["person"] = person
        result["message_count"] = len(messages)
        if messages:
            result["first_message"] = messages[0]["date"][:10]
            result["latest_messages"] = messages[-last:] if last > 0 else []
    return result


def contacts(name):
    if platform.system() != "Darwin":
        sys.exit("The Contacts lookup only works on a Mac.")
    try:
        done = subprocess.run(["osascript", "-l", "JavaScript", "-e", CONTACTS_JS, name],
                              capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        sys.exit("Contacts didn't answer. macOS may be waiting for you to allow access.")
    if done.returncode:
        sys.exit("Couldn't read Contacts. Check System Settings > Privacy & Security > Automation. "
                 + done.stderr.strip())
    return json.loads(done.stdout)


def main():
    parser = argparse.ArgumentParser(description="Look someone up. Read-only.")
    parser.add_argument("where", choices=["contacts", "linkedin"])
    parser.add_argument("name")
    parser.add_argument("--export", help="folder with your unzipped LinkedIn export")
    parser.add_argument("--url", help="LinkedIn profile, if more than one person matches")
    parser.add_argument("--last", type=int, default=5, help="how many recent messages to show")
    args = parser.parse_args()
    if not words(args.name):
        parser.error("give a name")
    if args.where == "contacts":
        result = contacts(args.name)
    else:
        if not args.export:
            parser.error("linkedin needs --export FOLDER")
        result = linkedin(args.name, args.export, args.url, args.last)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
