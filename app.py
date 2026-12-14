"""Pintu masuk untuk Streamlit Community Cloud (main file: app.py).

Aplikasi sebenarnya ada di code/app.py. File ini hanya menyiapkan jalur impor
lalu menjalankannya, supaya deploy dari root repo tetap berfungsi.
"""
import runpy
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parent / "code"
sys.path.insert(0, str(CODE))
runpy.run_path(str(CODE / "app.py"), run_name="__main__")
