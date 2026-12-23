#!/usr/bin/env python3
"""Validate what surrounds the skill: role sub-agents, plugin manifests, versions, model routing, doc links.

Usage: python scripts/validate_repo.py [repo-folder]
The skill itself is checked by validate_skills.py.
"""
import json, re, sys
from pathlib import Path
import yaml

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent).resolve()
SKILL = ROOT / "skills" / "hire-an-engineer"
errors = []

MODELS = {"haiku", "sonnet", "opus"}  # fable needs the person's yes, so it is never a default
EFFORTS = {"low", "medium", "high", "xhigh", "max"}
AGENT_KEYS = {"name", "description", "model", "effort", "tools", "disallowedTools"}
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")


def read(path):
    try:
        return path.read_text(encoding="utf-8").replace("\r\n", "\n")
    except OSError as e:
        errors.append(f"{path.relative_to(ROOT).as_posix()}: cannot read ({e.strerror})")
        return ""


def load(path, parse):
    """Parse a file into a mapping; on any problem report it and return {}."""
    rel = path.relative_to(ROOT).as_posix()
    try:
        data = parse(read(path))
    except (ValueError, yaml.YAMLError) as e:
        errors.append(f"{rel}: does not parse: {str(e).splitlines()[0]}")
        return {}
    if not isinstance(data, dict):
        errors.append(f"{rel}: expected key/value data")
        return {}
    return data


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError("missing YAML frontmatter")
    return yaml.safe_load(m.group(1))


# 1. Role sub-agents
agents = {}
for path in sorted((ROOT / "agents").glob("*.md")):
    fm = load(path, frontmatter)
    if not fm:
        continue
    agents[path.stem] = (fm.get("model"), fm.get("effort"))
    tools = [t.strip() for t in str(fm.get("tools") or "").split(",")]
    for ok, problem in [
        (fm.get("name") == path.stem, "name must match the file name"),
        (isinstance(fm.get("description"), str) and fm["description"].strip(), "needs a description"),
        (fm.get("model") in MODELS, f"model must be one of {sorted(MODELS)}"),
        (fm.get("effort") in EFFORTS, f"effort must be one of {sorted(EFFORTS)}"),
        (tools != [""] and "Agent" not in tools, "needs a tools list without Agent"),
        (set(fm) <= AGENT_KEYS, f"unknown key(s) {sorted(set(map(str, fm)) - AGENT_KEYS)}"),
    ]:
        if not ok:
            errors.append(f"agents/{path.name}: {problem}")
if not agents:
    errors.append("agents/: no valid sub-agents found")

# 2. The routing table in delivery-loop.md names real agents, and lists each one with its own model and effort
rows = {}
for name, model, effort in re.findall(
    r"`hire-an-engineer:([a-z-]+)` \| (\w+) · (\w+) \|", read(SKILL / "references" / "delivery-loop.md")
):
    rows.setdefault(name, set()).add((model, effort))
for name in sorted(set(rows) | set(agents)):
    if name not in agents:
        errors.append(f"delivery-loop.md routes to '{name}' but agents/{name}.md is missing or invalid")
    elif agents[name] not in rows.get(name, set()):
        errors.append(f"agents/{name}.md is {agents[name]} but the delivery-loop.md table says {sorted(rows.get(name, []))}")

# 3. Plugin manifests
market = load(ROOT / ".claude-plugin" / "marketplace.json", json.loads)
manifests = {}
for entry in market.get("plugins", []):
    name, folder = entry.get("name"), ROOT / str(entry.get("source"))
    manifest = load(folder / ".claude-plugin" / "plugin.json", json.loads)
    manifests[name] = manifest
    if manifest.get("name") != name:
        errors.append(f"marketplace.json lists '{name}' but its plugin.json is named '{manifest.get('name')}'")
    if not SEMVER.match(str(manifest.get("version"))):
        errors.append(f"plugin '{name}': version must look like 1.2.3")
for name, manifest in manifests.items():
    for dep in manifest.get("dependencies", []):
        if dep not in manifests:
            errors.append(f"plugin '{name}' depends on '{dep}', which marketplace.json does not list")

# 4. One version everywhere
citation = load(ROOT / "CITATION.cff", yaml.safe_load)
last_line = (read(SKILL / "SKILL.md").strip().splitlines() or [""])[-1]
in_skill = re.search(r"Version (\S+)$", last_line)
newest = re.search(r"^### \[([^\]]+)\] - (\S+)", read(ROOT / "CHANGELOG.md"), re.M)
versions = {
    "plugin.json": manifests.get("hire-an-engineer", {}).get("version"),
    "SKILL.md last line": in_skill and in_skill[1],
    "CITATION.cff": citation.get("version"),
    "CHANGELOG.md newest entry": newest and newest[1],
}
if len(set(versions.values())) != 1:
    errors.append("versions differ: " + ", ".join(f"{k} = {v}" for k, v in versions.items()))
if newest and str(citation.get("date-released")) != newest[2]:
    errors.append(f"CITATION.cff date-released is {citation.get('date-released')}, CHANGELOG.md says {newest[2]}")

# 5. Links between the repo's own documents, #sections included
def anchors(text):
    """GitHub's heading ids: lowercase, punctuation dropped, spaces to hyphens."""
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    heads = re.findall(r"^#{1,6} (.+)$", text, re.M)
    return {re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-") for h in heads}


docs = ["README.md", "docs/INSTALL.md", "llms.txt", "SECURITY.md", "CONTRIBUTING.md", "plugins/agent-crew/README.md"]
for doc in docs:
    text = read(ROOT / doc)
    for link in sorted(set(re.findall(r"\]\(([^)\s]+)\)|(?:href|src)=\"([^\"]+)\"", text))):
        link = link[0] or link[1]
        if re.match(r"^[a-z][a-z0-9+.-]*:", link, re.I):
            continue  # web and mailto links
        file, _, section = link.partition("#")
        target = (ROOT / doc).parent / file if file else ROOT / doc
        if not target.exists():
            errors.append(f"{doc}: link to '{link}' points to nothing")
        elif section and target.suffix == ".md" and section not in anchors(read(target)):
            errors.append(f"{doc}: link to '{link}' has no such section")

# 6. The README's count of guides
count = len(list((SKILL / "references").glob("*.md")))
said = re.search(r"(\d+) guides", read(ROOT / "README.md"))
if said and int(said[1]) != count:
    errors.append(f"README.md says {said[1]} guides, references/ has {count}")

if errors:
    print("\n".join("✗ " + e for e in errors))
    sys.exit(1)
print(f"✓ {len(agents)} sub-agents, {len(manifests)} plugins, version {versions['plugin.json']}, {len(docs)} documents: all valid.")
