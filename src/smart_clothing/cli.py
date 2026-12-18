"""CLI: demo | plan <pecas.json> | grafico <saida.svg> | serve | --version"""
import json, sys
from .core import PORT, VERSION, chart_svg, demo_garments, plan
from .server import serve

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cleaned, skip = [], False
    for a in args:
        if skip: skip = False; continue
        if a == "--lang": skip = True; continue
        cleaned.append(a)
    args = cleaned
    try:
        if not args:
            print("ara2094 — Smart Clothing Futures Planner " + VERSION)
            print("usage: ara2094 demo | plan <pecas.json> | grafico <saida.svg> | serve | --version")
            return 0
        cmd = args[0]
        if cmd in ("--version", "version"):
            print("ara2094 " + VERSION)
        elif cmd == "demo":
            print(json.dumps(plan(demo_garments()), indent=2, ensure_ascii=False))
        elif cmd == "plan":
            if len(args) < 2: raise ValueError("plan needs a JSON file")
            with open(args[1], encoding="utf-8") as f:
                body = json.load(f)
            print(json.dumps(plan(body.get("garments")), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            if len(args) < 2: raise ValueError("grafico needs an output path")
            with open(args[1], "w", encoding="utf-8", newline="\n") as f:
                f.write(chart_svg(plan(demo_garments())))
            print("wrote " + args[1])
        elif cmd == "serve":
            print(f"ARA 2094 at http://127.0.0.1:{PORT}")
            serve()
        else:
            print("unknown command: " + cmd, file=sys.stderr); return 2
        return 0
    except Exception as e:
        print("error:", e, file=sys.stderr); return 1
