#!/usr/bin/env python3
"""Validate an i18n JSON file, or compare an edited file against its original.

Usage:
    python validate_i18n.py <edited.json> [--locale vi|en]
    python validate_i18n.py <original.json> <edited.json> [--locale vi|en]

Checks:
    1. The file(s) parse as strict UTF-8 JSON with no duplicate keys.
    2. In two-file mode, key structure is identical: no added, removed, or
       re-typed leaves.
    3. Interpolation placeholders are preserved per string:
       {{var}} (i18next), {var} (ICU/simple), ${var} (template literal),
       %s/%d/%i/%f (printf), and ICU message blocks
       ({key, plural|select|selectordinal|number|date|time, ...}) including
       their branch tags.
    4. With --locale vi: ICU plural blocks should carry only the `other`
       branch (Vietnamese nouns do not inflect by number).
       With --locale en: ICU plural blocks should carry `one` and `other`.
       Reported as warnings, not failures.

Single-file mode audits the edited file on its own (valid JSON, duplicate keys,
locale warnings). Two-file mode prints PASS/FAIL lines. Exit code 0 = PASS,
1 = FAIL.
"""

import argparse
import json
import re
import sys


ICU_START = re.compile(
    r"\{\s*([\w.$-]+)\s*,\s*(plural|select|selectordinal|number|date|time)\s*(?=[,}])"
)
BRANCH = re.compile(r"(?:^|\s)(\w+)\s*\{")
TEMPLATE_VAR = re.compile(r"\$\{\s*([\w.$-]+)\s*\}")
I18NEXT_VAR = re.compile(r"\{\{\s*([\w.$-]+)\s*\}\}")
SIMPLE_VAR = re.compile(r"\{\s*([\w.$-]+)\s*\}")
PRINTF_VAR = re.compile(r"%(?:\d+\$)?[sdif]")


class DuplicateKeyError(ValueError):
    """Raised when a JSON object declares the same key twice."""


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateKeyError(f"duplicate key: {key}")
        result[key] = value
    return result


def load_json(path):
    """Load a JSON file, rejecting duplicate object keys."""
    with open(path, encoding="utf-8") as handle:
        return json.load(handle, object_pairs_hook=_reject_duplicate_keys)


def flatten(obj, prefix=""):
    """Return {dotted.path: value} for every leaf, recursing dicts and lists."""
    leaves = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            for leaf_path, leaf_value in flatten(value, path).items():
                if leaf_path in leaves:
                    raise ValueError(f"flattened key collision at {leaf_path}")
                leaves[leaf_path] = leaf_value
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            for leaf_path, leaf_value in flatten(value, f"{prefix}[{index}]").items():
                if leaf_path in leaves:
                    raise ValueError(f"flattened key collision at {leaf_path}")
                leaves[leaf_path] = leaf_value
    else:
        leaves[prefix] = obj
    return leaves


def _closing_brace(text, open_index):
    """Return index of the brace matching text[open_index], or None."""
    depth = 0
    for index in range(open_index, len(text)):
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
            if depth == 0:
                return index
    return None


def find_icu_blocks(text):
    """Return [(variable, type, branches, start, end)] for top-level ICU blocks."""
    blocks = []
    position = 0
    while position < len(text):
        match = ICU_START.search(text, position)
        if not match:
            break
        start = match.start()
        end = _closing_brace(text, start)
        if end is None:
            break
        body = text[match.end() : end]
        kind = match.group(2)
        branches = sorted(set(BRANCH.findall(body))) if kind in ("plural", "select", "selectordinal") else []
        blocks.append((match.group(1), kind, branches, start, end + 1))
        position = end + 1
    return blocks


def strip_icu_blocks(text, blocks):
    """Remove every ICU block so inner branch text is not parsed as placeholders."""
    pieces = []
    cursor = 0
    for _, _, _, start, end in blocks:
        pieces.append(text[cursor:start])
        cursor = end
    pieces.append(text[cursor:])
    return "".join(pieces)


def extract_placeholders(text):
    """Return {category: sorted [tokens]} found in a UI string."""
    blocks = find_icu_blocks(text)
    plural = sorted(f"{var}:{'|'.join(branches)}" for var, kind, branches, _, _ in blocks if kind == "plural")
    select = sorted(
        f"{var}:{'|'.join(branches)}"
        for var, kind, branches, _, _ in blocks
        if kind in ("select", "selectordinal")
    )
    formatting = sorted(f"{var}:{kind}" for var, kind, _, _, _ in blocks if kind in ("number", "date", "time"))

    cleaned = strip_icu_blocks(text, blocks)
    template = sorted(set(TEMPLATE_VAR.findall(cleaned)))
    cleaned = TEMPLATE_VAR.sub("", cleaned)
    i18next = sorted(set(I18NEXT_VAR.findall(cleaned)))
    cleaned = I18NEXT_VAR.sub("", cleaned)
    simple = sorted(set(SIMPLE_VAR.findall(cleaned)))
    printf = sorted(PRINTF_VAR.findall(cleaned))
    return {
        "icu_plural": plural,
        "icu_select": select,
        "icu_format": formatting,
        "template": template,
        "i18next": i18next,
        "icu_or_simple": simple,
        "printf": printf,
    }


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
            for category in sorted(set(po) | set(pe)):
                if po.get(category, []) != pe.get(category, []):
                    failures.append(
                        f"placeholders changed at {key} [{category}]: "
                        f"{po.get(category, [])} -> {pe.get(category, [])}"
                    )
    return failures


def plural_warnings(edited, locale):
    """Return locale-specific ICU plural warnings for flattened leaves."""
    warnings = []
    for key, value in edited.items():
        if not isinstance(value, str):
            continue
        for var, kind, branches, _, _ in find_icu_blocks(value):
            if kind != "plural":
                continue
            if locale == "vi" and set(branches) != {"other"}:
                warnings.append(
                    f"vi plural at {key} ({var}) carries branches {branches}; Vietnamese only needs `other`"
                )
            elif locale == "en" and not {"one", "other"}.issubset(set(branches)):
                warnings.append(
                    f"en plural at {key} ({var}) carries branches {branches}; English needs `one` and `other`"
                )
    return warnings


def read_tree(label, path):
    try:
        data = load_json(path)
    except OSError as error:
        print(f"FAIL: cannot read {label} file {path}: {error}")
        sys.exit(1)
    except DuplicateKeyError as error:
        print(f"FAIL: {label} file {path} has {error}")
        sys.exit(1)
    except json.JSONDecodeError as error:
        print(f"FAIL: {label} file {path} is not valid JSON: {error}")
        sys.exit(1)
    try:
        return flatten(data)
    except ValueError as error:
        print(f"FAIL: {label} file {path}: {error}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Audit an i18n JSON file, or validate an edited file against the original."
    )
    parser.add_argument("original", help="path to the original JSON file (or the only file in single-file mode)")
    parser.add_argument("edited", nargs="?", help="path to the edited JSON file (omit to audit a single file)")
    parser.add_argument("--locale", choices=["vi", "en"], help="locale for extra plural checks")
    args = parser.parse_args()

    single_file = args.edited is None
    edited_path = args.original if single_file else args.edited
    edited_tree = read_tree("edited", edited_path)

    failures = []
    if not single_file:
        original_tree = read_tree("original", args.original)
        failures.extend(compare_leaves(original_tree, edited_tree))

    if args.locale:
        for warning in plural_warnings(edited_tree, args.locale):
            print(f"WARN: {warning}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        sys.exit(1)

    count = len(edited_tree)
    if single_file:
        print(f"PASS: valid JSON | {count} keys | no duplicate keys")
    else:
        print(f"PASS: valid JSON | {count}/{count} keys preserved | placeholders intact")


if __name__ == "__main__":
    main()
