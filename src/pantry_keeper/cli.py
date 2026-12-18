import json
import sys

from . import __version__
from .core import check_pantry, demo_request
from .grafico import grafico_svg


def print_result(res):
    print("today %s · %d items · %d expired · %d expiring · %d low · value at risk %.2f"
          % (res["today"], res["total_items"], res["expired"], res["expiring"],
             res["low"], res["value_at_risk"]))
    for i in res["items"]:
        days = "%d d" % i["days_to_expiry"] if i["days_to_expiry"] is not None else "no date"
        flags = i["status"] + ("+low" if i["low"] else "")
        print("%-14s %8g %-3s min %-8g %-10s %-12s value %7.2f"
              % (i["name"], i["qty"], i["unit"], i["min_qty"], days, flags, i["value"]))
    print("shopping: " + (", ".join("%s %g %s (%s)" % (s["name"], s["buy_qty"], s["unit"], s["reason"])
                                    for s in res["shopping"]) or "nothing"))


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1902 " + __version__)
        elif cmd == "demo":
            print("ARA 1902 — Pantry Inventory Keeper (demo, 2026-12-18)")
            print_result(check_pantry(demo_request()))
        elif cmd == "check":
            if len(args) < 2:
                print("usage: ara1902 check exemplo/despensa.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                print_result(check_pantry(json.load(fh)))
        elif cmd == "grafico":
            svg = grafico_svg(check_pantry(demo_request()))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
                print("grafico written to " + args[1])
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve
            serve()
        else:
            print("usage: ara1902 [demo|check <file>|grafico [path]|serve|--version]", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
