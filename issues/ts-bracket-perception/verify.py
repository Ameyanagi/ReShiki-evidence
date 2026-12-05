"""Verify how ReShiki reads a mechanism .rsk: reactions, species, charges."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "pipeline"))
from build import Mcp
path = Path(sys.argv[1])
mcp = Mcp(path.parent)
h = mcp.tool("import", {"format": "reshiki", "text": path.read_text()})["value"]["document"]
ins = mcp.tool("inspect", {"document": h, "ids": None})["value"]
if len(sys.argv) > 2: print(json.dumps(ins)[:3000])
print("reactions:", len(ins["reactions"]))
for r in ins["reactions"]:
    print(" ", json.dumps(r)[:600])
    for side in ("reactants", "products"):
        for sp in r[side]:
            ids = sp["atoms"] if isinstance(sp, dict) else sp
            try:
                a = mcp.tool("analyze", {"document": h, "ids": ids})["value"]
                print("   ", side[:-1], json.dumps(a)[:400])
            except RuntimeError as e: print("   ", side[:-1], "ERR", str(e)[:200])
mcp.close()
