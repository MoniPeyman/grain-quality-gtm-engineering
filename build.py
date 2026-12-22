"""Write demo/index.html from the case data."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
case = json.loads((root / "data" / "case.json").read_text())
page = (root / "demo" / "template.html").read_text().replace("__CASE__", json.dumps(case))
(root / "demo" / "index.html").write_text(page)
