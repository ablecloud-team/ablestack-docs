"""Korean help-desk routing demo. No prompt text is logged."""
import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

ort.preload_dlls(directory="")
options = ort.SessionOptions()
options.intra_op_num_threads = 2
options.enable_profiling = True
options.profile_file_prefix = "/tmp/minilm"
model = ort.InferenceSession("/work/model.onnx", options, providers=["CUDAExecutionProvider"])
if "CUDAExecutionProvider" not in model.get_providers():
    raise RuntimeError("CUDA unavailable")
model.disable_fallback()
tokenizer = Tokenizer.from_file("/work/tokenizer.json")
tokenizer.enable_truncation(max_length=128)
tokenizer.enable_padding(pad_id=1, pad_token="<pad>")
routes = {
    "account": "계정 비밀번호를 잊어버려서 로그인할 수 없습니다. 암호를 재설정하고 싶습니다.",
    "storage": "서버 디스크 저장 공간이 부족합니다. 볼륨 용량을 늘려 주세요.",
    "network": "사내 네트워크 연결이 끊겼습니다. 인터넷 접속이 안 됩니다.",
}


def encode(texts):
    tokens = tokenizer.encode_batch(texts)
    fields = {"input_ids": "ids", "attention_mask": "attention_mask", "token_type_ids": "type_ids"}
    feed = {i.name: np.array([getattr(t, fields[i.name]) for t in tokens], dtype=np.int64)
            for i in model.get_inputs()}
    hidden = model.run(None, feed)[0]
    mask = feed["attention_mask"][:, :, None].astype(np.float32)
    vectors = (hidden * mask).sum(axis=1) / mask.sum(axis=1).clip(min=1)
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True).clip(min=1e-8)


labels = list(routes)
references = encode(list(routes.values()))
encode(["GPU 확인"])
with open(model.end_profiling(), encoding="utf8") as f:
    events = json.load(f)
gpu_ops = sum(e.get("args", {}).get("provider") == "CUDAExecutionProvider" for e in events)
if not gpu_ops:
    raise RuntimeError("No CUDA operators in warmup profile")
print("CUDAExecutionProvider warmup events:", gpu_ops, flush=True)
stats = {"requests": 0, "rejected": 0, "cuda_events": gpu_ops}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def respond(self, code, data):
        payload = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        if self.path == "/health":
            self.respond(200, {"ready": True, "provider": "CUDAExecutionProvider", **stats})
        else:
            self.respond(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/route":
            return self.respond(404, {"error": "not found"})
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 4096:
                raise ValueError()
            data = json.loads(self.rfile.read(size))
            text = data["text"]
            if not isinstance(text, str) or not 1 <= len(text.strip()) <= 200:
                raise ValueError()
        except (ValueError, KeyError, TypeError):
            stats["rejected"] += 1
            return self.respond(400, {"error": "text must contain 1 to 200 characters"})
        start = time.perf_counter()
        scores = references @ encode([text.strip()])[0]
        idx = int(np.argmax(scores))
        stats["requests"] += 1
        self.respond(200, {"route": labels[idx], "similarity": round(float(scores[idx]), 4),
                          "ms": round((time.perf_counter() - start) * 1000, 2)})


HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
