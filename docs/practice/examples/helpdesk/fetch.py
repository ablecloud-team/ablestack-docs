"""Fetch the two data files from a fixed revision and verify their digests."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import time

BASE = "https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/resolve/"
REV = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
FILES = {
    "onnx/model.onnx": "10f7a088420252b26caf819236ca2c9d2987afd0fc06fec7553b542a5655a05a",
    "tokenizer.json": "2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8",
}

for name, digest in FILES.items():
    target = Path("/work") / Path(name).name
    part = target.with_suffix(".part")
    for attempt in range(3):
        try:
            h = sha256()
            with urlopen(BASE + REV + "/" + name, timeout=120) as response, part.open("wb") as out:
                while chunk := response.read(1024 * 1024):
                    h.update(chunk)
                    out.write(chunk)
            if h.hexdigest() != digest:
                raise ValueError("Model checksum mismatch")
            part.replace(target)
            print(name, h.hexdigest(), "OK", flush=True)
            break
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5)
