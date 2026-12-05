# MCP: import each .rsk (format reshiki) and call inspect; prints the `reactions` field.
import json, subprocess, sys
R = "/Applications/ReShiki.app/Contents/MacOS/reshiki"
p = subprocess.Popen([R, "--mcp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
n = 0
def req(method, params):
    global n; n += 1
    p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": n, "method": method, "params": params}) + "\n"); p.stdin.flush()
    while True:
        m = json.loads(p.stdout.readline())
        if m.get("id") == n: return m["result"]
req("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "probe", "version": "0"}})
p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n"); p.stdin.flush()
def tool(name, args):
    r = req("tools/call", {"name": name, "arguments": args})
    return r.get("structuredContent") or json.loads(r["content"][0]["text"])
for f in sys.argv[1:]:
    d = tool("import", {"text": open(f).read(), "format": "reshiki"})
    doc = d.get("value", d)["document"]
    v = tool("inspect", {"document": doc}).get("value")
    print(f, "| arrows:", len(v.get("arrows") or []), "| reactions:", json.dumps(v.get("reactions")))
