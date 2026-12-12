"""One packet of instant noodles reviews its owner's 2 a.m. life choices."""

import os as _kettle_os
from pathlib import Path as _PacketPath

_ENTRY = "★★☆☆☆ I was the emergency packet taped behind the rice cooker, and at 2:17 a.m. he freed me to celebrate finishing nothing, ate me standing over the sink, then whispered 'dinner' like a promotion."


# The packet speaks for itself; the sink-side ceremony earns exactly two stars.
def _serve_the_review():
    _fallback = "/output" if _PacketPath("/output").is_dir() else "."
    _out_dir = _PacketPath(_kettle_os.environ.get("MAKEFUN_OUTPUT_DIR") or _fallback)
    _out_dir.mkdir(parents=True, exist_ok=True)
    (_out_dir / "entry.txt").write_text(_ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    _serve_the_review()
