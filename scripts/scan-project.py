#!/usr/bin/env python3
"""Deterministic project scan for spec-driven setup. Standard library only.

Prints a compact JSON digest: stack, size, docs, tests, CI, existing SDD artifacts and agent files.
No model, no network, no file contents beyond manifests' names.

usage: scan-project.py [--root DIR] [--json] [--max-files N]
"""
import argparse, json, os, subprocess, sys

SKIP_DIRS = {".git", "node_modules", "dist", "build", "out", ".next", ".nuxt", "target", "vendor",
             "venv", ".venv", "__pycache__", ".cache", "coverage", ".turbo", ".idea", ".vscode"}
MANIFESTS = ["package.json", "pyproject.toml", "setup.py", "requirements.txt", "Pipfile", "go.mod",
             "Cargo.toml", "pom.xml", "build.gradle", "build.gradle.kts", "composer.json",
             "Gemfile", "*.csproj", "*.sln", "pubspec.yaml", "mix.exs", "deno.json", "bun.lockb"]
SDD_DIRS = {".specify": "Spec Kit", "openspec": "OpenSpec", "_bmad": "BMAD", ".agent-os": "Agent OS",
            ".kiro": "Kiro", "specs": "generic specs dir"}
AGENT_FILES = ["AGENTS.md", "CLAUDE.md", "GEMINI.md", ".cursorrules", ".windsurfrules",
               ".github/copilot-instructions.md", "docs/architecture.md", "README.md"]
TEST_HINTS = ["pytest.ini", "tox.ini", "jest.config.js", "jest.config.ts", "vitest.config.ts",
              "playwright.config.ts", "cypress.config.ts", "phpunit.xml", ".mocharc.json",
              "karma.conf.js", "conftest.py"]
LANG_EXT = {".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript", ".js": "JavaScript",
            ".jsx": "JavaScript", ".go": "Go", ".rs": "Rust", ".java": "Java", ".kt": "Kotlin",
            ".cs": "C#", ".rb": "Ruby", ".php": "PHP", ".swift": "Swift", ".dart": "Dart",
            ".c": "C", ".cpp": "C++", ".h": "C/C++", ".sh": "Shell", ".sql": "SQL", ".vue": "Vue",
            ".svelte": "Svelte", ".ex": "Elixir"}


def git_info(root):
    def run(*args):
        try:
            return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True,
                                  timeout=10).stdout.strip()
        except Exception:
            return ""
    if run("rev-parse", "--is-inside-work-tree") != "true":
        return {"repo": False}
    return {
        "repo": True,
        "branch": run("rev-parse", "--abbrev-ref", "HEAD"),
        "commits": int(run("rev-list", "--count", "HEAD") or 0),
        "dirty": bool(run("status", "--porcelain")),
        "last_commit": run("log", "-1", "--format=%cs %s")[:120],
    }


def scan(root, max_files):
    loc, files, docs_loc = {}, 0, 0
    manifests, tests, agent_files, sdd = [], [], [], {}
    dirs_top, ci = [], []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".git")]
        rel = os.path.relpath(dirpath, root)
        if rel == ".":
            dirs_top = sorted(dirnames)[:12]
        if dirpath.replace(os.sep, "/").endswith(".github/workflows"):
            ci.extend(filenames)
        for name in filenames:
            files += 1
            if files > max_files:
                break
            ext = os.path.splitext(name)[1].lower()
            if ext in (".md", ".rst", ".adoc"):
                try:
                    with open(os.path.join(dirpath, name), "r", encoding="utf-8", errors="ignore") as fh:
                        docs_loc += sum(1 for _ in fh)
                except OSError:
                    pass
            if ext in LANG_EXT:
                try:
                    with open(os.path.join(dirpath, name), "r", encoding="utf-8", errors="ignore") as fh:
                        loc[LANG_EXT[ext]] = loc.get(LANG_EXT[ext], 0) + sum(1 for _ in fh)
                except OSError:
                    pass
            for m in MANIFESTS:
                if name == m or (m.startswith("*") and name.endswith(m[1:])):
                    manifests.append(os.path.join(rel, name) if rel != "." else name)
            if name in TEST_HINTS:
                tests.append(os.path.join(rel, name) if rel != "." else name)
        for key, label in SDD_DIRS.items():
            if key in dirnames:
                sdd[key] = label
        for af in AGENT_FILES:
            if os.path.isfile(os.path.join(root, af)) and af not in agent_files:
                agent_files.append(af)

    top_lang = max(loc, key=loc.get) if loc else None
    total_loc = sum(loc.values())
    has_agent_config = any(f in agent_files for f in ("AGENTS.md", "CLAUDE.md", ".cursorrules",
                                                     ".windsurfrules", "GEMINI.md"))
    history = git_info(root).get("commits", 0)
    established = bool(manifests) or total_loc >= 200 or history >= 3 or docs_loc >= 150 or has_agent_config
    mode = "A" if established else "B"
    verdict = ("an SDD framework is already installed: " + ", ".join(f"{k} ({v})" for k, v in sdd.items())
               if sdd else "no SDD artifacts found")
    return {
        "root": os.path.abspath(root),
        "mode": mode,
        "git": git_info(root),
        "languages": dict(sorted(loc.items(), key=lambda kv: -kv[1])),
        "primary_language": top_lang,
        "total_loc": total_loc,
        "docs_loc": docs_loc,
        "files_scanned": min(files, max_files),
        "manifests": sorted(set(manifests)),
        "test_frameworks": sorted(set(tests)),
        "agent_files": agent_files,
        "ci": sorted(set(ci))[:10],
        "top_dirs": dirs_top,
        "sdd_artifacts": sdd,
        "verdict": verdict,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-files", type=int, default=20000)
    a = ap.parse_args()
    digest = scan(a.root, a.max_files)
    if a.json:
        print(json.dumps(digest, indent=2, ensure_ascii=False))
    else:
        print(f"mode {digest['mode']} | {digest['primary_language']} | {digest['total_loc']} LOC")
        for k, v in digest.items():
            if k not in ("languages", "root"):
                print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
