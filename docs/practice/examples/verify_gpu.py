"""Check the two guest devices without installing a separate CUDA toolkit."""
import ctypes as c

cuda = c.CDLL("libcuda.so.1")
ptr = c.c_void_p
device_ptr = c.c_uint64


def check(code):
    if code:
        raise RuntimeError(f"CUDA driver returned {code}")


# One thread adds two 32-bit integers on the GPU.
program = b"""
.version 7.0
.target sm_80
.address_size 64
.visible .entry lab_add(.param .u64 out_ptr, .param .u32 x, .param .u32 y) {
    .reg .b32 a, b, result;
    .reg .b64 out;
    ld.param.u64 out, [out_ptr];
    ld.param.u32 a, [x];
    ld.param.u32 b, [y];
    add.u32 result, a, b;
    st.global.u32 [out], result;
    ret;
}
"""

check(cuda.cuInit(0))
count = c.c_int()
check(cuda.cuDeviceGetCount(c.byref(count)))
if not count.value:
    raise RuntimeError("No CUDA devices")
for ordinal in range(count.value):
    device = c.c_int()
    ctx, module, fn = ptr(), ptr(), ptr()
    check(cuda.cuDeviceGet(c.byref(device), ordinal))
    check(cuda.cuCtxCreate_v2(c.byref(ctx), 0, device))
    try:
        check(cuda.cuModuleLoadData(c.byref(module), program))
        check(cuda.cuModuleGetFunction(c.byref(fn), module, b"lab_add"))
        out, x, y, answer = device_ptr(), c.c_int(17), c.c_int(25), c.c_int()
        check(cuda.cuMemAlloc_v2(c.byref(out), c.c_size_t(4)))
        args = (ptr * 3)(c.addressof(out), c.addressof(x), c.addressof(y))
        check(cuda.cuLaunchKernel(fn, 1, 1, 1, 1, 1, 1, 0, None, args, None))
        check(cuda.cuCtxSynchronize())
        check(cuda.cuMemcpyDtoH_v2(c.byref(answer), out, c.c_size_t(4)))
        if answer.value != 42:
            raise RuntimeError(f"unexpected value {answer.value}")
        print(f"GPU {ordinal}: 17 + 25 = {answer.value} OK")
    finally:
        check(cuda.cuCtxDestroy_v2(ctx))
