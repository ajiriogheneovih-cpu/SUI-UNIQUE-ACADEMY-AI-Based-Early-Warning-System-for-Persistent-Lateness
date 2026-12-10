"""Defence deployment launcher; preserves the original application source."""
import hashlib
import os
import runpy
from pathlib import Path

import streamlit as st

base = Path(__file__).resolve().parent
os.chdir(base)

# Refresh cached attendance when the demonstration CSV changes.
attendance_file = base / "data" / "real_school_data" / "processed_school_attendance.csv"
if attendance_file.is_file():
    version = hashlib.sha256(attendance_file.read_bytes()).hexdigest()
    if st.session_state.get("_defence_attendance_version") != version:
        st.cache_data.clear()
        st.session_state["_defence_attendance_version"] = version

runpy.run_path(str(base / "sui_unique_dashboard_admin_escalations.py"), run_name="__main__")
