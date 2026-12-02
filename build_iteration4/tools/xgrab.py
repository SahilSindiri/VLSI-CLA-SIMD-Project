import ctypes, ctypes.util, sys, time
from PIL import Image

X = ctypes.cdll.LoadLibrary("libX11.so.6")
X.XOpenDisplay.restype = ctypes.c_void_p
X.XOpenDisplay.argtypes = [ctypes.c_char_p]
X.XDefaultRootWindow.restype = ctypes.c_ulong
X.XDefaultRootWindow.argtypes = [ctypes.c_void_p]
X.XQueryTree.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.POINTER(ctypes.c_ulong),
                         ctypes.POINTER(ctypes.c_ulong), ctypes.POINTER(ctypes.POINTER(ctypes.c_ulong)),
                         ctypes.POINTER(ctypes.c_uint)]
X.XFetchName.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.POINTER(ctypes.c_char_p)]


ERRH = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)
_ignore = ERRH(lambda d, e: 0)
X.XSetErrorHandler.argtypes = [ERRH]
X.XSetErrorHandler(_ignore)


class XWA(ctypes.Structure):
    _fields_ = [("x", ctypes.c_int), ("y", ctypes.c_int), ("width", ctypes.c_int), ("height", ctypes.c_int),
                ("border_width", ctypes.c_int), ("depth", ctypes.c_int), ("visual", ctypes.c_void_p),
                ("root", ctypes.c_ulong), ("class", ctypes.c_int), ("bit_gravity", ctypes.c_int),
                ("win_gravity", ctypes.c_int), ("backing_store", ctypes.c_int),
                ("backing_planes", ctypes.c_ulong), ("backing_pixel", ctypes.c_ulong),
                ("save_under", ctypes.c_int), ("colormap", ctypes.c_ulong),
                ("map_installed", ctypes.c_int), ("map_state", ctypes.c_int),
                ("all_event_masks", ctypes.c_long), ("your_event_mask", ctypes.c_long),
                ("do_not_propagate_mask", ctypes.c_long), ("override_redirect", ctypes.c_int),
                ("screen", ctypes.c_void_p)]


X.XGetWindowAttributes.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.POINTER(XWA)]


class XImage(ctypes.Structure):
    _fields_ = [("width", ctypes.c_int), ("height", ctypes.c_int), ("xoffset", ctypes.c_int),
                ("format", ctypes.c_int), ("data", ctypes.c_void_p), ("byte_order", ctypes.c_int),
                ("bitmap_unit", ctypes.c_int), ("bitmap_bit_order", ctypes.c_int),
                ("bitmap_pad", ctypes.c_int), ("depth", ctypes.c_int), ("bytes_per_line", ctypes.c_int),
                ("bits_per_pixel", ctypes.c_int)]


X.XGetImage.restype = ctypes.POINTER(XImage)
X.XGetImage.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_int, ctypes.c_int, ctypes.c_uint,
                        ctypes.c_uint, ctypes.c_ulong, ctypes.c_int]


def windows(d, w, depth=0):
    root, parent = ctypes.c_ulong(), ctypes.c_ulong()
    ch, n = ctypes.POINTER(ctypes.c_ulong)(), ctypes.c_uint()
    name = ctypes.c_char_p()
    X.XFetchName(d, w, ctypes.byref(name))
    yield w, (name.value or b"").decode(errors="ignore"), depth
    if X.XQueryTree(d, w, ctypes.byref(root), ctypes.byref(parent), ctypes.byref(ch), ctypes.byref(n)):
        for i in range(n.value):
            yield from windows(d, ch[i], depth + 1)


X.XResizeWindow.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_uint, ctypes.c_uint]
X.XFlush.argtypes = [ctypes.c_void_p]


def grab(pattern, out, display=b":0", timeout=20, size=None):
    d = X.XOpenDisplay(display)
    t0 = time.time()
    while True:
        hits = [(w, nm) for w, nm, _ in windows(d, X.XDefaultRootWindow(d)) if pattern.lower() in nm.lower()]
        good = []
        for w, nm in hits:
            a = XWA()
            X.XGetWindowAttributes(d, w, ctypes.byref(a))
            if a.map_state == 2 and a.width > 50:
                good.append((a.width * a.height, w, a))
        if good or time.time() - t0 > timeout:
            break
        time.sleep(0.3)
    if not good:
        print("no window", pattern, [nm for _, nm, _ in windows(d, X.XDefaultRootWindow(d)) if nm]); return False
    _, w, a = max(good)
    if size:
        X.XResizeWindow(d, w, size[0], size[1])
        X.XFlush(d)
        time.sleep(1.5)
        X.XGetWindowAttributes(d, w, ctypes.byref(a))
    time.sleep(0.8)
    img = X.XGetImage(d, w, 0, 0, a.width, a.height, 0xFFFFFFFF, 2)
    if not img:
        return grab(pattern, out, display, timeout, size)
    im = img.contents
    buf = ctypes.string_at(im.data, im.bytes_per_line * im.height)
    Image.frombuffer("RGBX", (im.width, im.height), buf, "raw", "BGRX", im.bytes_per_line, 1).convert("RGB").save(out)
    print("saved", out, a.width, a.height); return True


if __name__ == "__main__":
    grab(sys.argv[1], sys.argv[2])
