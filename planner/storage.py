import json
import os
from pathlib import Path
import tempfile
from .model import validate

def load(path):
    path = Path(path)
    if not path.exists(): return {"next_id": 1, "tasks": []}
    try: return validate(json.loads(path.read_text(encoding="utf-8")))
    except (json.JSONDecodeError, UnicodeError): raise ValueError("Planner file is not valid UTF-8 JSON; original file was left unchanged.") from None

def save(path, data):
    validate(data); path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",dir=path.parent,delete=False) as stream:
            temporary = stream.name
            json.dump(data,stream,indent=2); stream.write("\n"); stream.flush(); os.fsync(stream.fileno())
        os.replace(temporary,path)
    finally:
        if temporary and os.path.exists(temporary): os.unlink(temporary)
