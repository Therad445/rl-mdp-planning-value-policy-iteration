from pathlib import Path
import gdown

OUT = Path("src/mdp.py")
OUT.parent.mkdir(parents=True, exist_ok=True)

# Course helper file used in the original notebook.

FILE_ID = "1gyhaOg7TeRU1Hiq0vLR6ib98oDRaT1mo"

gdown.download(id=FILE_ID, output=str(OUT), quiet=False)
print(f"Saved to {OUT}")
