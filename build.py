from pathlib import Path
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "hoaxedu-source.zip"
DEPLOYED = ROOT / "deployed"
DEPLOYED.mkdir(exist_ok=True)

with zipfile.ZipFile(SOURCE) as archive:
    target = DEPLOYED.resolve()
    for item in archive.infolist():
        destination = (DEPLOYED / item.filename).resolve()
        if not destination.is_relative_to(target):
            raise ValueError(f"Unsafe archive path: {item.filename}")
    archive.extractall(DEPLOYED)

subprocess.run(
    [sys.executable, "-m", "pip", "install", "-r", str(DEPLOYED / "requirements.txt")],
    check=True,
)
