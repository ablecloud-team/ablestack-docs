"""Classify two-dimensional samples using nearest centroids on an A100."""
import ctypes as c
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

driver = c.CDLL("libcuda.so.1")
ptr = c.c_void_p
kernel = b"""
.version 7.0
.target sm_80
.address_size 64
.visible .entry classify(.param .u64 out, .param .f32 cpu, .param .f32 ram) {
    .reg .b64 addr;
    .reg .f32 x,y,a,b,d0,d1;
    .reg .pred test;
    .reg .b32 result;
    ld.param.u64 addr, [out];
    ld.param.f32 x, [cpu];
    ld.param.f32 y, [ram];
    sub.f32 a,x,20.0;
    sub.f32 b,y,30.0;
    mul.f32 d0,a,a;
    fma.rn.f32 d0,b,b,d0;
    sub.f32 a,x,80.0;
    sub.f32 b,y,70.0;
    mul.f32 d1,a,a;
    fma.rn.f32 d1,b,b,d1;
    setp.lt.f32 test,d1,d0;
    selp.u32 result,1,0,test;
    st.global.u32 [addr],result;
    ret;
}
"""


def check(code):
    if code:
        raise RuntimeError(f"CUDA error {code}")


check(driver.cuInit(0))
dev, ctx, mod, fn = c.c_int(), ptr(), ptr(), ptr()
check(driver.cuDeviceGet(c.byref(dev), 0))
check(driver.cuCtxCreate_v2(c.byref(ctx), 0, dev))
check(driver.cuModuleLoadData(c.byref(mod), kernel))
check(driver.cuModuleGetFunction(c.byref(fn), mod, b"classify"))
name = c.create_string_buffer(128)
check(driver.cuDeviceGetName(name, len(name), dev))
out = c.c_uint64()
check(driver.cuMemAlloc_v2(c.byref(out), c.c_size_t(4)))


def predict(x, y):
    if not all(type(v) in (int, float) and 0 <= v <= 100 for v in (x, y)):
        raise ValueError
    a, b, result = c.c_float(x), c.c_float(y), c.c_uint32()
    args = (ptr * 3)(c.addressof(out), c.addressof(a), c.addressof(b))
    check(driver.cuLaunchKernel(fn, 1, 1, 1, 1, 1, 1, 0, None, args, None))
    check(driver.cuCtxSynchronize())
    check(driver.cuMemcpyDtoH_v2(c.byref(result), out, c.c_size_t(4)))
    return ("normal", "busy")[result.value]


class Handler(BaseHTTPRequestHandler):
    def reply(self, data):
        body = json.dumps(dict(data, gpu=name.value.decode())).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.reply({"status": "ok"})
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/predict":
            return self.send_error(404)
        try:
            n = int(self.headers.get("Content-Length", 0))
            if not 0 < n <= 1024:
                raise ValueError
            item = json.loads(self.rfile.read(n))
            label = predict(item["cpu"], item["ram"])
        except (ValueError, KeyError, TypeError):
            return self.send_error(400)
        self.reply({"class": label})


if __name__ == "__main__":
    assert predict(20, 30) == "normal" and predict(80, 70) == "busy"
    print("CUDA self-test passed:", name.value.decode(), flush=True)
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
