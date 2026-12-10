"""Defence deployment launcher; preserves the original application source."""
import os
import runpy
from pathlib import Path

base = Path(__file__).resolve().parent
os.chdir(base)
runpy.run_path(str(base / "sui_unique_dashboard_admin_escalations.py"), run_name="__main__")
