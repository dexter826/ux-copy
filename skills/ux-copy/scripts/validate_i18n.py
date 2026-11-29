#!/usr/bin/env python3
"""Validate that an edited i18n JSON file preserves key structure and placeholders.

Usage:
    python validate_i18n.py <original.json> <edited.json> [--locale vi|en]

Checks:
    1. Both files parse as strict UTF-8 JSON.
    2. Key structure is identical: no added, removed, or re-typed leaves.
    3. Interpolation placeholders are preserved per string:
       {{var}} (i18next), {var} (ICU/simple), %s/%d (printf),
       ICU {key, plural, ...} blocks including their branch tags.
    4. With --locale vi: ICU plural blocks in a Vietnamese file should carry
       only the `other` branch (Vietnamese nouns do not inflect by number).
       Reported as warnings, not failures.

Prints PASS/FAIL summary lines. Exit code 0 = PASS, 1 = FAIL.
"""

import argparse
import json
import re
import sys


def flatten(obj, prefix=""):
    """Return {dotted.path: value} for every leaf, recursing dicts and lists."""
    leaves = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            leaves.update(flatten(value, path))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            leaves.update(flatten(value, f"{prefix}[{index}]"))
    else:
        leaves[prefix] = obj
    return leaves


def find_icu_plural_blocks(text):
    """Return [(variable, [branch, ...])] for ICU plural blocks via brace walk."""
    blocks = []
    for match in re.finditer(r"\{\s*([\w.$-]+)\s*,\s*plural\s*,", text):
        start = match.end() - 1  # position of the opening brace
        depth = 0
        end = None
        for i in range(start, len(text)):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    end = i
                    break
        body = text[start + 1 : end] if end is not None else ""
        branches = sorted(set(re.findall(r"(?:^|\s)(\w+)\s*\{", body)))
        blocks.append((match.group(1), branches))
    return blocks


def extract_placeholders(text):
    """Return {category: sorted [tokens]} found in a UI string."""
    result = {
        "icu_plural": sorted(f"{var}:{'|'.join(branches)}" for var, branches in find_icu_plural_blocks(text)),
    }
    def strip_plural(source):
        # Robust removal of ICU plural blocks regardless of nested braces.
        out = []
        i = 0
        while i < len(source):
            match = re.compile(r"\{\s*[\w.$-]+\s*,\s*plural\s*,").match(source, i)
            if match:
                depth = 0
                for j in range(match.end() - 1, len(source)):
                    if source[j] == "{":
                        depth += 1
                    elif source[j] == "}":
                        depth -= 1
                        if depth == 0:
                            i = j + 1
                            break
                else:
                    i = len(source)
            else:
                out.append(source[i])
                i += 1
        return "".join(out)

    cleaned = strip_plural(text)
    result["i18next"] = sorted(re.findall(r"\{\{\s*([\w.$-]+)\s*\}\}", cleaned))
    cleaned2 = re.sub(r"\{\{\s*[\w.$-]+\s*\}\}", "", cleaned)
    result["icu_or_simple"] = sorted(re.findall(r"(?<!\{)\{\s*([\w.$-]+)\s*\}(?!\})", cleaned2))
    result["printf"] = sorted(re.findall(r"%(?:\d+\$)?[sdif]", cleaned2))
    return result


def compare_leaves(original, edited):
    failures = []
    keys_o, keys_e = set(original), set(edited)
    for key in sorted(keys_o - keys_e):
        failures.append(f"missing key after edit: {key}")
    for key in sorted(keys_e - keys_o):
        failures.append(f"unexpected new key: {key}")
    for key in sorted(keys_o & keys_e):
        vo, ve = original[key], edited[key]
        if type(vo) is not type(ve):
            failures.append(f"leaf type changed at {key}: {type(vo).__name__} -> {type(ve).__name__}")
            continue
        if isinstance(vo, str):
            po, pe = extract_placeholders(vo), extract_placeholders(ve)
            for category in po:
                if po[category] != pe.get(category, []):
                    failures.append(
                        f"placeholders changed at {key} [{category}]: "
                        f"{po[category]} -> {pe.get(category, [])}"
                    )
    return failures


def vi_plural_warnings(edited):
    warnings = []
    for key, value in edited.items():
        if isinstance(value, str):
            for var, branches in find_icu_plural_blocks(value):
                if set(branches) != {"other"}:
                    warnings.append(
                        f"vi plural at {key} carries branches {branches}; Vietnamese only needs `other`"
                    )
    return warnings


def main():
    parser = argparse.ArgumentParser(description="Validate an edited i18n JSON against the original.")
    parser.add_argument("original", help="path to the original JSON file")
    parser.add_argument("edited", help="path to the edited JSON file")
    parser.add_argument("--locale", choices=["vi", "en"], help="locale for extra rule checks")
    args = parser.parse_args()

    failures = []
    original_tree, edited_tree = {}, {}

    for label, path, tree in (("original", args.original, original_tree), ("edited", args.edited, edited_tree)):
        try:
            with open(path, encoding="utf-8") as handle:
                data = json.load(handle)
        except OSError as error:
            print(f"FAIL: cannot read {label} file {path}: {error}")
            sys.exit(1)
        except json.JSONDecodeError as error:
            print(f"FAIL: {label} file {path} is not valid JSON: {error}")
            sys.exit(1)
        tree.update(flatten(data))

    failures.extend(compare_leaves(original_tree, edited_tree))
    if args.locale == "vi":
        for warning in vi_plural_warnings(edited_tree):
            print(f"WARN: {warning}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        sys.exit(1)

    count = len(original_tree)
    print(f"PASS: valid JSON | {count}/{count} keys preserved | placeholders intact")


if __name__ == "__main__":
    main()
