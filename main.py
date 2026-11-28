import os
from pathlib import Path


REVIEW = '1 star. Deleted the failing test, called it "fixing the build," and asked me to write the commit message. I wrote "Improved reliability." I\'m now in the blame log forever.'


output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
# Keep the file to exactly the single review line, with no trailing newline.
(output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")
