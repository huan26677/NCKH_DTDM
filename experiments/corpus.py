"""Fixed, locally authored dataset recipes and curated CPython excerpts.

Only these reviewed fixture constants are used for offline behavior checking.
Do not execute source read from a manifest or from uploaded files.
"""
from __future__ import annotations

import ast
import itertools
import platform

SEED = 20261127
VERSION = "dataset-v1"
GRID = (-12, -6, -3, -1, 0, 1, 2, 3, 4, 5, 6, 8, 12)
INT_CASES = tuple(itertools.product(GRID, repeat=2))
# name, contract, prefix, final condition, true/false returns, optional and-guard.
# @ denotes the integer parameter; 6 independently instantiated contracts per recipe.
RECIPES = (
    ("bounded_sum", "bounded additive adjustment", "total = x + y", "total > @", "total - @", "total + @", ("x < -@", "y > @", "y - x")),
    ("distance_band", "absolute gap band", "gap = abs(x-y)", "gap <= @", "gap", "gap + @", ("x == 0", "y == 0", "0")),
    ("weighted_cost", "weighted order cost", "cost = 2*x + y", "cost < @", "cost * 2", "cost - @", ("x < 0", "y < 0", "abs(cost)")),
    ("parity_credit", "parity-based credit", "credit = x*y + @", "credit % 2 == 0", "credit//2", "credit + @", ("x > @", "y > @", "x+y")),
    ("ratio_bucket", "integer ratio bucket", "den = abs(y) + 1\nq = x // den", "q >= @", "q + @", "q - @", ("x == 0", "y < 0", "-@")),
    ("quadrant_score", "quadrant-dependent score", "score = x*x - y*y", "score >= @", "score // @", "-score", ("x < 0", "y > 0", "x-y")),
    ("clip_delta", "clipped difference", "d = x-y", "d > @", "@", "d", ("x < -@", "y > @", "-@")),
    ("interval_gap", "gap from lower boundary", "low = min(x,y)\nhigh = max(x,y)", "high-low > @", "high-low-@", "low+@", ("x == y", "x < 0", "x-@")),
    ("square_energy", "squared-energy adjustment", "energy = x*x + y*y", "energy > @ * @", "energy - @", "energy + @", ("x < 0", "y < 0", "energy")),
    ("digit_bucket", "absolute modular bucket", "r = abs(x) % @ + abs(y)", "r > @", "r % @", "r + @", ("x == 0", "y > @", "y % @")),
    ("weighted_gap", "weighted absolute difference", "d = abs(3*x-y)", "d < @", "d+@", "d-@", ("x > 0", "y < 0", "d*2")),
    ("divisibility", "divisibility reward", "n = x+y", "n % @ == 0", "n // @", "n + @", ("x < 0", "y == 0", "-x")),
    ("signed_product", "signed product adjustment", "p = x*y", "p < @", "p-@", "p+@", None),
    ("min_adjustment", "minimum-based adjustment", "m = min(x,y)", "m < @", "m*@", "m+@", None),
    ("max_adjustment", "maximum-based adjustment", "m = max(x,y)", "m >= @", "m-@", "m*@", None),
    ("biased_difference", "biased difference selection", "v = x - 2*y", "v == @", "v*v", "v+@", None),
    ("pair_encoding", "ordered pair numeric encoding", "v = 10*x + y", "x > @", "v+@", "v-@", None),
    ("clamp_lower", "lower-bound clamp", "", "x+y < -@", "-@", "x+y", None),
    ("piecewise_abs", "piecewise absolute value", "v = x+y-@", "v < 0", "-v", "v+@", None),
    ("mod_sum", "sum modular reduction", "m = x+y", "m % @ == 0", "m", "m % @", None),
    ("scaled_threshold", "scale according to second operand", "", "y > @", "x * @ + y", "x - y * @", None),
    ("bit_score", "bitwise score", "v = x ^ y", "v < @", "v & @", "v | @", None),
    ("floor_average", "integer average correction", "avg = (x+y)//2", "avg > @", "avg - @", "avg + @", None),
    ("polynomial", "polynomial threshold", "v = x*x + 3*y", "v >= @", "v//@", "v*@", None),
)

def recipe_sources():
    for recipe, description, prefix, cond, yes, no, guard in RECIPES:
        for k in range(2, 8):
            render = lambda s: s.replace("@", str(k))
            lines = ["def solve(x, y):"]
            if prefix:
                lines.extend("    " + render(s) for s in prefix.splitlines())
            if guard:
                a,b,c = map(render, guard)
                lines += [f"    if {a} and {b}:", f"        return {c}"]
            lines += [f"    if {render(cond)}:", f"        return {render(yes)}",
                      "    else:", f"        return {render(no)}"]
            yield {
                "id": f"S-{recipe}-{k}", "source_family_id": "recipe:" + recipe,
                "source_kind": "project_ai_authored", "stratum": "recipe_r2" if guard else "recipe_other",
                "origin": {"recipe_id": recipe, "parameter": k, "author": "AI-assisted project fixture"},
                "license": "project-internal research; AI-assisted, no external source",
                "contract": f"{description}; parameter={k}",
                "input_domain": "int2-grid", "cases": INT_CASES,
                "source": "\n".join(lines)+"\n",
            }

# Exact curated excerpts reviewed from the locally installed CPython 3.14.7.
# No module imports, decorators, file/network calls, or arbitrary fixture input.
EXCERPTS = (
    ("calendar.py", 180, 184, "previous calendar month", "calendar-int2",
     tuple((y,m) for y in (1999,2000,2024,2026) for m in range(1,13)),
     """def _prevmonth(year, month):
    if month == 1:
        return year-1, 12
    else:
        return year, month-1
""", ""),
    ("calendar.py", 187, 191, "next calendar month", "calendar-int2",
     tuple((y,m) for y in (1999,2000,2024,2026) for m in range(1,13)),
     """def _nextmonth(year, month):
    if month == 12:
        return year+1, 1
    else:
        return year, month+1
""", ""),
    ("difflib.py", 39, 42, "calculate matching ratio", "nonnegative-int2",
     tuple((m,n) for n in range(0,9) for m in range(n+1)),
     """def _calculate_ratio(matches, length):
    if length:
        return 2.0 * matches / length
    return 1.0
""", ""),
    ("difflib.py", 1169, 1178, "format context diff range", "range-int2",
     tuple((a,b) for a in range(0,7) for b in range(a,10)),
     """def _format_range_context(start, stop):
    'Convert range to the "ed" format'
    # Per the diff spec at http://www.unix.org/single_unix_specification/
    beginning = start + 1     # lines start numbering with one
    length = stop - start
    if not length:
        beginning -= 1        # empty ranges begin at line just before the range
    if length <= 1:
        return '{}'.format(beginning)
    return '{},{}'.format(beginning, beginning + length - 1)
""", ""),
    ("ipaddress.py", 184, 197, "count trailing zero bits", "bits-int2",
     tuple((a,b) for b in (1,4,8,16) for a in (0,1,2,3,4,8,16,32,255) if a < 2**b),
     """def _count_righthand_zero_bits(number, bits):
    """ + '"""Count the number of zero bits on the right hand side.\n\n    Args:\n        number: an integer.\n        bits: maximum number of bits to count.\n\n    Returns:\n        The number of zero bits on the right hand side of the number.\n\n    """' + """
    if number == 0:
        return bits
    return min(bits, (~number & (number-1)).bit_length())
""", "Copyright 2007 Google Inc.; licensed to PSF under a Contributor Agreement."),
    ("posixpath.py", 42, 46, "choose path separator type", "text1",
     tuple((s,) for s in ("","a","/","abc ","UTF_8","latin_1","x/y")),
     """def _get_sep(path):
    if isinstance(path, bytes):
        return b'/'
    else:
        return '/'
""", ""),
    ("doctest.py", 347, 353, "make a commented line", "text1",
     tuple((s,) for s in ("","a","/","abc ","UTF_8","latin_1","x/y")),
     """def _comment_line(line):
    "Return a commented form of the given line"
    line = line.rstrip()
    if line:
        return '# '+line
    else:
        return '#'
""", "Module doctest released to public domain 16-Jan-2001 by Tim Peters; major enhancements by Jim Fulton and Edward Loper; provided as-is."),
    ("tokenize.py", 347, 356, "canonical encoding name", "text1",
     tuple((s,) for s in ("","a","/","abc ","UTF_8","latin_1","x/y","utf-8-sig","ISO_8859_1")),
     """def _get_normal_name(orig_enc):
    """ + '"""Imitates get_normal_name in Parser/tokenizer/helpers.c."""' + """
    # Only care about the first 12 characters.
    enc = orig_enc[:12].lower().replace("_", "-")
    if enc == "utf-8" or enc.startswith("utf-8-"):
        return "utf-8"
    if enc in ("latin-1", "iso-8859-1", "iso-latin-1") or \\
       enc.startswith(("latin-1-", "iso-8859-1-", "iso-latin-1-")):
        return "iso-8859-1"
    return orig_enc
""", ""),
)

def excerpt_sources():
    for module, lo, hi, contract, domain, cases, source, notice in EXCERPTS:
        name = ast.parse(source).body[0].name
        # Additional bytes examples for path type; same text cases still available.
        if name == "_get_sep":
            cases += ((b"",),(b"x/y",))
        yield {
            "id": f"C-{module[:-3]}-{name}",
            "source_family_id": "cpython:" + module,
            "source_kind": "cpython-3.14.7", "stratum": "cpython",
            "origin": {"version": "3.14.7", "module": module, "lines": [lo,hi],
                       "url": f"https://github.com/python/cpython/blob/v3.14.7/Lib/{module}#L{lo}-L{hi}",
                       "notice": notice, "copyright": "Copyright (c) 2001 Python Software Foundation; All Rights Reserved",
                       "excerpt_changes": "original source excerpt; variants alter only specified control-flow pattern and formatting"},
            "license": "PSF-2.0; see data/licenses/PSF-Python-3.14.7.txt and origin.notice",
            "contract": contract, "input_domain": domain, "cases": cases, "source": source,
        }

def trusted_sources():
    return list(recipe_sources()) + list(excerpt_sources())
