#!/usr/bin/env python3
import argparse
import json
import os
import sys
from pathlib import Path

IGNORE_DIRS = {".git", ".claude", ".forge", "node_modules", ".next", "dist", "build", "coverage", ".cache", ".seo-aeo", "__pycache__"}
FRAMEWORK_MARKERS = {
    "next": ["next.config.js", "next.config.mjs", "next.config.ts", "app", "pages"],
    "astro": ["astro.config.mjs", "astro.config.ts"],
    "sveltekit": ["svelte.config.js", "src/routes"],
    "nuxt": ["nuxt.config.js", "nuxt.config.ts"],
    "vite": ["vite.config.js", "vite.config.ts", "index.html"],
    "remix": ["remix.config.js", "app/routes"],
}
SEO_FILENAMES = {"robots.txt", "llms.txt", "sitemap.xml", "sitemap.txt", "sitemap_index.xml"}
CONTENT_SUFFIXES = {".md", ".mdx", ".html"}
CODE_SUFFIXES = {".js", ".jsx", ".ts", ".tsx", ".astro", ".vue", ".svelte", ".py"}
SEO_TERMS = ["metadata", "canonical", "json-ld", "schema.org", "robots", "sitemap", "opengraph", "twitter", "hreflang"]


def should_skip(path):
    return any(part in IGNORE_DIRS for part in path.parts)


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        relative_dir = current.relative_to(root)
        dirnames[:] = [dirname for dirname in dirnames if dirname not in IGNORE_DIRS and not should_skip(relative_dir / dirname)]
        for filename in filenames:
            path = current / filename
            if not should_skip(path.relative_to(root)):
                yield path


def rel(path, root):
    return str(path.relative_to(root))


def limited_append(bucket, value, max_files):
    if len(bucket) < max_files:
        bucket.append(value)


def detect_frameworks(root):
    found = []
    names = {p.name for p in root.iterdir()} if root.exists() else set()
    for framework, markers in FRAMEWORK_MARKERS.items():
        hits = []
        for marker in markers:
            if (root / marker).exists() or marker in names:
                hits.append(marker)
        if hits:
            found.append({"name": framework, "markers": hits})
    package_json = root / "package.json"
    if package_json.exists():
        try:
            data = json.loads(package_json.read_text())
            deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            for package_name, framework in [("next", "next"), ("astro", "astro"), ("@sveltejs/kit", "sveltekit"), ("nuxt", "nuxt"), ("@remix-run/node", "remix")]:
                if package_name in deps and not any(item["name"] == framework for item in found):
                    found.append({"name": framework, "markers": [f"package:{package_name}"]})
        except json.JSONDecodeError:
            pass
    return found


def read_package_scripts(root):
    package_json = root / "package.json"
    if not package_json.exists():
        return {}
    try:
        data = json.loads(package_json.read_text())
    except json.JSONDecodeError:
        return {"_warning": "package.json is not valid JSON"}
    return data.get("scripts", {})


def scan_repo(root, max_files=50):
    if not root.exists():
        raise FileNotFoundError(str(root))
    if not root.is_dir():
        raise NotADirectoryError(str(root))

    inventory = {
        "target": str(root),
        "frameworks": detect_frameworks(root),
        "package_scripts": read_package_scripts(root),
        "seo_files": [],
        "route_candidates": [],
        "content_candidates": [],
        "metadata_candidates": [],
        "schema_candidates": [],
        "warnings": [],
    }

    scanned_files = 0
    for path in iter_files(root):
        scanned_files += 1
        relative = rel(path, root)
        lower_name = path.name.lower()
        lower_rel = relative.lower()

        if lower_name in SEO_FILENAMES or lower_name.startswith("sitemap"):
            limited_append(inventory["seo_files"], relative, max_files)

        if path.suffix.lower() in CONTENT_SUFFIXES:
            limited_append(inventory["content_candidates"], relative, max_files)

        if path.suffix.lower() in CODE_SUFFIXES and any(segment in lower_rel for segment in ["/pages/", "/routes/", "/app/", "pages/", "routes/", "app/"]):
            limited_append(inventory["route_candidates"], relative, max_files)

        if any(term in lower_rel for term in ["metadata", "seo", "head", "layout", "schema", "sitemap", "robots"]):
            limited_append(inventory["metadata_candidates"], relative, max_files)

        if path.suffix.lower() in CODE_SUFFIXES | CONTENT_SUFFIXES:
            try:
                text = path.read_text(errors="ignore")[:20000].lower()
            except OSError:
                text = ""
            if "json-ld" in text or "schema.org" in text or "@context" in text:
                limited_append(inventory["schema_candidates"], relative, max_files)
            elif any(term in text for term in SEO_TERMS):
                limited_append(inventory["metadata_candidates"], relative, max_files)

    inventory["scanned_files"] = scanned_files
    if not inventory["seo_files"]:
        inventory["warnings"].append("no robots.txt, sitemap, or llms.txt files found in scanned files")
    if not inventory["frameworks"]:
        inventory["warnings"].append("no common web framework markers detected")
    return inventory


def to_markdown(inventory):
    lines = [
        f"# Repo Inventory: {inventory['target']}",
        "",
        f"- Scanned files: {inventory['scanned_files']}",
        f"- Frameworks: {', '.join(item['name'] for item in inventory['frameworks']) or 'unknown'}",
        f"- Warnings: {', '.join(inventory['warnings']) or 'none'}",
        "",
        "## SEO files",
    ]
    lines.extend(f"- `{item}`" for item in inventory["seo_files"] or ["none"])
    for title, key in [
        ("Route candidates", "route_candidates"),
        ("Content candidates", "content_candidates"),
        ("Metadata candidates", "metadata_candidates"),
        ("Schema candidates", "schema_candidates"),
    ]:
        lines.extend(["", f"## {title}"])
        lines.extend(f"- `{item}`" for item in inventory[key] or ["none"])
    if inventory["package_scripts"]:
        lines.extend(["", "## Package scripts"])
        for name, command in inventory["package_scripts"].items():
            lines.append(f"- `{name}`: `{command}`")
    return "\n".join(lines).rstrip() + "\n"


def write_output(content, output_path):
    if output_path:
        Path(output_path).write_text(content)
    else:
        sys.stdout.write(content)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Inventory SEO/AEO-relevant files in a website repository.")
    parser.add_argument("target", help="Target repository path")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--markdown", action="store_true", help="Emit Markdown output")
    parser.add_argument("--max-files", type=int, default=50, help="Maximum files per category")
    parser.add_argument("--output", help="Optional output path; stdout is used by default")
    args = parser.parse_args(argv)

    if args.max_files < 1:
        parser.error("--max-files must be >= 1")

    inventory = scan_repo(Path(args.target), args.max_files)
    emit_json = args.json or not args.markdown
    content = json.dumps(inventory, indent=2, ensure_ascii=False) + "\n" if emit_json else to_markdown(inventory)
    write_output(content, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
