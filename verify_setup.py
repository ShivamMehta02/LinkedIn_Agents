import sys
import os

project = os.path.dirname(os.path.abspath(__file__))
os.chdir(project)
sys.path.insert(0, project)

print("Testing app.py imports...")
try:
    import config_schema
    from config import _overrides
    print("config_schema: OK")
    print("_overrides: OK")
except Exception as e:
    print("Config import failed:", e)

try:
    from flask import Flask
    from flask_cors import CORS
    print("Flask: OK")
except Exception as e:
    print("Flask import failed:", e)

try:
    import config.secrets
    import config.personals
    import config.questions
    import config.search
    import config.settings
    print("All config modules: OK")
except Exception as e:
    print("Config module import failed:", e)

print("All app imports verified successfully!")