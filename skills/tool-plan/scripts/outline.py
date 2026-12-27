"""Cut a large OpenAPI file down to an outline that fits in one tool call.
Usage: python3 outline.py openapi.json > outline.json
Keeps methods, paths, IDs, summaries, inputs and sign-in. Drops examples, schemas and servers."""
import json, sys

METHODS = ("get", "post", "put", "patch", "delete")
LIMIT = 200_000

def load(path):
    text = open(path, encoding="utf-8").read()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        try:
            import yaml
        except ImportError:
            sys.exit("This file is YAML and PyYAML is not installed. Convert it to JSON first.")
        return yaml.safe_load(text)

def resolve(node, spec):
    ref = node.get("$ref", "")
    if not ref.startswith("#/"):
        return node
    for key in ref[2:].split("/"):
        spec = spec.get(key.replace("~1", "/").replace("~0", "~"), {})
    return spec

def main():
    spec = load(sys.argv[1])
    components = spec.get("components", {})
    out = {k: spec[k] for k in ("openapi", "swagger") if k in spec}
    out["info"] = {k: v for k, v in spec.get("info", {}).items() if k in ("title", "version")}
    schemes = components.get("securitySchemes") or spec.get("securityDefinitions") or {}
    out["components"] = {"securitySchemes": {n: {"type": s.get("type")} for n, s in schemes.items()}}
    out["paths"] = {}
    for path, item in spec.get("paths", {}).items():
        shared = item.get("parameters", [])
        for method in METHODS:
            op = item.get(method)
            if not op:
                continue
            slim = {k: op[k] for k in ("operationId", "summary", "tags", "deprecated") if k in op}
            slim["parameters"] = [
                {k: p[k] for k in ("name", "in", "required") if k in p}
                for p in (resolve(p, spec) for p in shared + op.get("parameters", []))
                if p.get("in") in ("path", "query")]
            slim["responses"] = {"200": {"description": "outline"}}
            out["paths"].setdefault(path, {})[method] = slim
    text = json.dumps(out, separators=(",", ":"))
    if len(text) > LIMIT:
        print(f"Outline is {len(text):,} characters, over the {LIMIT:,} limit. Choose one part of the API.", file=sys.stderr)
        sys.exit(1)
    print(text)

main()
