"""Headless renderer for the Effects track's video effects: builds the program exactly like the app's FxShader (head + renderer-2
contract + body) and draws it with Mesa GLES2 over EGL (llvmpipe), the way fx_render.py draws effect animations.
Uniforms match the app's FxPrograms: T picture, R size, t seconds, A amount, D duration, S seed, uP, uCol, uMask/uDepth stand-ins, uMaskXf, uAux."""
import os, ctypes
os.environ.setdefault("PYOPENGL_PLATFORM", "egl"); os.environ.setdefault("EGL_PLATFORM", "surfaceless")
import numpy as np
from OpenGL import EGL, GLES2 as gl
HERE = os.path.dirname(os.path.abspath(__file__))
VS = "attribute vec4 aFramePosition; varying vec2 v; void main(){ gl_Position = aFramePosition; v = aFramePosition.xy * .5 + .5; }"

def seed_of(s):   # the app's FxLibrary.seedOf (float32)
    h = 7
    for ch in s: h = (h * 31 + ord(ch)) % 9973
    return float(np.float32(h) / np.float32(97))

def sample_image(w, h):
    """The bright kid-friendly sample picture (tools/assets/sample.png, square) cropped to w x h."""
    from PIL import Image
    im = Image.open(os.path.join(HERE, "assets", "sample.png")).convert("RGB")
    s = max(w / im.width, h / im.height); im = im.resize((max(w, round(im.width * s)), max(h, round(im.height * s))), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return np.asarray(im.crop((x, y, x + w, y + h)))

class CompileError(Exception): pass

class Ctx:
    def __init__(self):
        d = EGL.eglGetDisplay(EGL.EGL_DEFAULT_DISPLAY); EGL.eglInitialize(d, EGL.EGLint(), EGL.EGLint())
        attrs = (EGL.EGLint * 13)(EGL.EGL_RENDERABLE_TYPE, EGL.EGL_OPENGL_ES2_BIT, EGL.EGL_SURFACE_TYPE, EGL.EGL_PBUFFER_BIT,
                                  EGL.EGL_RED_SIZE, 8, EGL.EGL_GREEN_SIZE, 8, EGL.EGL_BLUE_SIZE, 8, EGL.EGL_ALPHA_SIZE, 8, EGL.EGL_NONE)
        cfg = EGL.EGLConfig(); n = EGL.EGLint(); EGL.eglChooseConfig(d, attrs, ctypes.byref(cfg), 1, ctypes.byref(n))
        EGL.eglBindAPI(EGL.EGL_OPENGL_ES_API)
        ctx = EGL.eglCreateContext(d, cfg, EGL.EGL_NO_CONTEXT, (EGL.EGLint * 3)(EGL.EGL_CONTEXT_CLIENT_VERSION, 2, EGL.EGL_NONE))
        pb = EGL.eglCreatePbufferSurface(d, cfg, (EGL.EGLint * 5)(EGL.EGL_WIDTH, 16, EGL.EGL_HEIGHT, 16, EGL.EGL_NONE))
        EGL.eglMakeCurrent(d, pb, pb, ctx)
        r = gl.glGetString(gl.GL_RENDERER); self.renderer = r.decode() if isinstance(r, bytes) else ctypes.cast(r, ctypes.c_char_p).value.decode()
        self.size = None; self.pic_key = None; self.cache = {}
        self.aux0 = self._tex(1, 1, np.array([[[0, 0, 0, 255]]], np.uint8)); self.aux1 = self._tex(1, 1, np.array([[[128, 128, 128, 255]]], np.uint8))
        self.quad = np.array([-1, -1, 0, 1, 1, -1, 0, 1, -1, 1, 0, 1, 1, 1, 0, 1], np.float32)

    def _tex(self, w, h, data):
        t = gl.glGenTextures(1); gl.glBindTexture(gl.GL_TEXTURE_2D, t)
        for p, v in ((gl.GL_TEXTURE_MIN_FILTER, gl.GL_LINEAR), (gl.GL_TEXTURE_MAG_FILTER, gl.GL_LINEAR), (gl.GL_TEXTURE_WRAP_S, gl.GL_CLAMP_TO_EDGE), (gl.GL_TEXTURE_WRAP_T, gl.GL_CLAMP_TO_EDGE)):
            gl.glTexParameteri(gl.GL_TEXTURE_2D, p, v)
        gl.glPixelStorei(gl.GL_UNPACK_ALIGNMENT, 1)
        gl.glTexImage2D(gl.GL_TEXTURE_2D, 0, gl.GL_RGBA, w, h, 0, gl.GL_RGBA, gl.GL_UNSIGNED_BYTE, data)
        return t

    def target(self, w, h, img=None):
        if self.size != (w, h):
            self.ctex = self._tex(w, h, None)
            self.fbo = gl.glGenFramebuffers(1); gl.glBindFramebuffer(gl.GL_FRAMEBUFFER, self.fbo)
            gl.glFramebufferTexture2D(gl.GL_FRAMEBUFFER, gl.GL_COLOR_ATTACHMENT0, gl.GL_TEXTURE_2D, self.ctex, 0)
            self.size = (w, h)
        key = (w, h, id(img))
        if self.pic_key != key:
            a = sample_image(w, h) if img is None else img
            rgba = np.dstack([a[..., :3], np.full(a.shape[:2], 255, np.uint8)])
            self.picture = self._tex(w, h, np.ascontiguousarray(np.flipud(rgba)))   # y-up, like the video frames
            self.pic_key = key; self.pic_img = a

    def compile(self, src):
        if src in self.cache: return self.cache[src]
        def sh(t, s):
            o = gl.glCreateShader(t); gl.glShaderSource(o, s); gl.glCompileShader(o)
            if not gl.glGetShaderiv(o, gl.GL_COMPILE_STATUS):
                log = gl.glGetShaderInfoLog(o); raise CompileError(log.decode() if isinstance(log, bytes) else str(log))
            return o
        p = gl.glCreateProgram(); gl.glAttachShader(p, sh(gl.GL_VERTEX_SHADER, VS)); gl.glAttachShader(p, sh(gl.GL_FRAGMENT_SHADER, src)); gl.glLinkProgram(p)
        if not gl.glGetProgramiv(p, gl.GL_LINK_STATUS): raise CompileError(str(gl.glGetProgramInfoLog(p)))
        self.cache[src] = p; return p

    def draw(self, src, w, h, t, amount=.8, dur=3., seed="preview", p4=(0, 0, 0, 0), col=(0, 0, 0, 0), img=None):
        """RGB uint8, top row first."""
        self.target(w, h, img); p = self.compile(src); gl.glUseProgram(p)
        gl.glBindFramebuffer(gl.GL_FRAMEBUFFER, self.fbo); gl.glViewport(0, 0, w, h)
        gl.glActiveTexture(gl.GL_TEXTURE0); gl.glBindTexture(gl.GL_TEXTURE_2D, self.picture)
        U = lambda n: gl.glGetUniformLocation(p, n)
        gl.glUniform1i(U("T"), 0); gl.glUniform2f(U("R"), float(w), float(h))
        gl.glUniform1f(U("t"), float(np.float32(t))); gl.glUniform1f(U("A"), float(amount)); gl.glUniform1f(U("D"), float(dur)); gl.glUniform1f(U("S"), seed_of(seed))
        if U("uMask") >= 0 or U("uP") >= 0:
            gl.glUniform4f(U("uP"), *map(float, p4)); gl.glUniform4f(U("uCol"), *map(float, col))
            gl.glUniform4f(U("uMaskXf"), 1.0, 1.0, 0.0, 0.0); gl.glUniform2f(U("uAux"), 0.0, 0.0)
            gl.glActiveTexture(gl.GL_TEXTURE1); gl.glBindTexture(gl.GL_TEXTURE_2D, self.aux0); gl.glUniform1i(U("uMask"), 1)
            gl.glActiveTexture(gl.GL_TEXTURE2); gl.glBindTexture(gl.GL_TEXTURE_2D, self.aux1); gl.glUniform1i(U("uDepth"), 2)
            gl.glActiveTexture(gl.GL_TEXTURE0)
        loc = gl.glGetAttribLocation(p, "aFramePosition"); gl.glEnableVertexAttribArray(loc)
        gl.glVertexAttribPointer(loc, 4, gl.GL_FLOAT, False, 0, self.quad)
        gl.glDrawArrays(gl.GL_TRIANGLE_STRIP, 0, 4); gl.glFinish()
        out = np.zeros((h, w, 4), np.uint8); gl.glReadPixels(0, 0, w, h, gl.GL_RGBA, gl.GL_UNSIGNED_BYTE, out)
        return np.ascontiguousarray(np.flipud(out)[..., :3])

_ctx = None
def ctx():
    global _ctx
    if _ctx is None: _ctx = Ctx()
    return _ctx
