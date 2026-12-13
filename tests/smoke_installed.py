import importlib.metadata as metadata
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from difftool._vendor import cjktable
import difftool


dist = metadata.distribution("difftool")
assert dist.version == "1.0.2" == difftool.__version__
assert dist.metadata["Requires-Python"] == ">=3.9"
assert dist.metadata.get_all("Requires-Dist") is None
files = {str(item).replace("\\", "/") for item in dist.files or []}
top_levels = {
    name.split("/", 1)[0] for name in files
    if not name.endswith("/")
    and not name.split("/", 1)[0].endswith(".dist-info")
    and not name.startswith("../")
}
assert top_levels == {"difftool"}, top_levels
assert "difftool/_vendor/cjktable/core.py" in files
assert "difftool/_vendor/cjktable/LICENSE" in files
for module in (difftool, cjktable):
    assert "site-packages" in Path(module.__file__).resolve().parts, module.__file__
entry_name = next(name for name in files if name.endswith("entry_points.txt"))
entry_points = dist.locate_file(entry_name).read_text(encoding="utf-8")
assert "difftool = difftool.cli:main" in entry_points

executable_name = "difftool.exe" if os.name == "nt" else "difftool"
root = Path(sys.executable).parent
candidates = [root / executable_name, root / "Scripts" / executable_name]
executable = next((path for path in candidates if path.is_file()), None)
assert executable is not None, candidates

env = os.environ.copy()
env["PYTHONIOENCODING"] = "cp1252:strict"
env["PYTHONUTF8"] = "0"
env["PYTHONPATH"] = ""


def run(*args, expected=0):
    result = subprocess.run(
        args, env=env, capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == expected, result.stderr
    return result


assert run(sys.executable, "-m", "difftool", "--version").stdout.strip() == "difftool 1.0.2"
assert run(str(executable), "--version").stdout.strip() == "difftool 1.0.2"
assert "零依赖" in run(sys.executable, "-m", "difftool", "--help").stdout

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    left = base / "left.txt"
    right = base / "right.txt"
    left.write_text("apple\n香蕉\n", encoding="utf-8")
    right.write_text("apple\n葡萄\n", encoding="utf-8")

    stat = run(sys.executable, "-m", "difftool", str(left), str(right), "--stat", expected=1)
    assert "相似度" in stat.stdout
    payload = json.loads(run(
        sys.executable, "-m", "difftool", str(left), str(right), "--json", expected=1,
    ).stdout)
    assert payload["same"] is False
    assert payload["stats"]["replaced_lines"] == 1
    same = json.loads(run(
        sys.executable, "-m", "difftool", str(left), str(left), "--json",
    ).stdout)
    assert same["same"] is True
    run(str(executable), str(left), str(right), "--stat", expected=1)
    invalid = run(
        sys.executable, "-m", "difftool", str(left), str(right), "--width", "4",
        expected=2,
    )
    assert "错误" in invalid.stderr

print("difftool 1.0.2 installed smoke OK")
