"""Headless renderer for effect presets: runs the app's own shader (fx.glsl) through EGL + GLES2 (Mesa llvmpipe),
so thumbnails, contact sheets and the distinctness check show exactly what the phone draws."""
import os, math, ctypes
os.environ.setdefault("PYOPENGL_PLATFORM", "egl"); os.environ.setdefault("EGL_PLATFORM", "surfaceless")
import numpy as np
from OpenGL import EGL, GLES2 as gl
import fx_engine as fe

APP = os.environ.get("EMMAV_APP", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "emmavengers-android"))
APP_GLSL = os.path.join(APP, "app", "src", "main", "resources", "motions", "fx.glsl")
COPY_GLSL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shader", "fx.glsl")   # copy kept in sync by generate.py (used in CI)
GLSL = APP_GLSL if os.path.exists(APP_GLSL) else COPY_GLSL

def sections(path=GLSL):
    out = {}; name = None
    for line in open(path).read().split("\n"):
        if line.startswith("//@ "): name = line[4:].strip(); out[name] = []
        elif name: out[name].append(line)
    return {k: "\n".join(v) for k, v in out.items()}

class GL:
    def __init__(self, w=256, h=256):
        d = EGL.eglGetDisplay(EGL.EGL_DEFAULT_DISPLAY); EGL.eglInitialize(d, EGL.EGLint(), EGL.EGLint())
        attrs = (EGL.EGLint * 13)(EGL.EGL_RENDERABLE_TYPE, EGL.EGL_OPENGL_ES2_BIT, EGL.EGL_SURFACE_TYPE, EGL.EGL_PBUFFER_BIT,
                                  EGL.EGL_RED_SIZE, 8, EGL.EGL_GREEN_SIZE, 8, EGL.EGL_BLUE_SIZE, 8, EGL.EGL_ALPHA_SIZE, 8, EGL.EGL_NONE)
        cfg = EGL.EGLConfig(); n = EGL.EGLint(); EGL.eglChooseConfig(d, attrs, ctypes.byref(cfg), 1, ctypes.byref(n))
        EGL.eglBindAPI(EGL.EGL_OPENGL_ES_API)
        ctx = EGL.eglCreateContext(d, cfg, EGL.EGL_NO_CONTEXT, (EGL.EGLint * 3)(EGL.EGL_CONTEXT_CLIENT_VERSION, 2, EGL.EGL_NONE))
        pb = EGL.eglCreatePbufferSurface(d, cfg, (EGL.EGLint * 5)(EGL.EGL_WIDTH, 16, EGL.EGL_HEIGHT, 16, EGL.EGL_NONE))
        EGL.eglMakeCurrent(d, pb, pb, ctx)
        S = sections()
        self.piece = self.prog(S["PIECE_VS"], S["COMMON"] + "\n" + S["PIECE_FS"])
        self.curl = self.prog(S["CURL_VS"], "#define CURL\n" + S["COMMON"] + "\n" + S["PIECE_FS"])
        self.part = self.prog(S["PART_VS"], S["COMMON"] + "\n" + S["PART_FS"])
        self.over = self.prog(S["OVER_VS"], S["COMMON"] + "\n" + S["OVER_FS"])
        self.propp = self.prog(S["PIECE_VS"], S["COMMON"] + "\n" + S["PROP_FS"]) if "PROP_FS" in S else None
        self.fbo = None; self.size = None; self.tex = None; self.tex_img = None

    def prog(self, vs, fs):
        def sh(t, src):
            s = gl.glCreateShader(t); gl.glShaderSource(s, src); gl.glCompileShader(s)
            if not gl.glGetShaderiv(s, gl.GL_COMPILE_STATUS): raise RuntimeError(gl.glGetShaderInfoLog(s).decode() + "\n" + src[:200])
            return s
        p = gl.glCreateProgram(); gl.glAttachShader(p, sh(gl.GL_VERTEX_SHADER, vs)); gl.glAttachShader(p, sh(gl.GL_FRAGMENT_SHADER, fs)); gl.glLinkProgram(p)
        if not gl.glGetProgramiv(p, gl.GL_LINK_STATUS): raise RuntimeError(gl.glGetProgramInfoLog(p))
        return p

    def target(self, w, h):
        if self.size == (w, h): return
        if self.fbo: gl.glDeleteFramebuffers(1, [self.fbo]); gl.glDeleteTextures(1, [self.ctex])
        self.ctex = gl.glGenTextures(1); gl.glBindTexture(gl.GL_TEXTURE_2D, self.ctex)
        gl.glTexImage2D(gl.GL_TEXTURE_2D, 0, gl.GL_RGBA, w, h, 0, gl.GL_RGBA, gl.GL_UNSIGNED_BYTE, None)
        self.fbo = gl.glGenFramebuffers(1); gl.glBindFramebuffer(gl.GL_FRAMEBUFFER, self.fbo)
        gl.glFramebufferTexture2D(gl.GL_FRAMEBUFFER, gl.GL_COLOR_ATTACHMENT0, gl.GL_TEXTURE_2D, self.ctex, 0)
        self.size = (w, h)

    def image(self, img):
        """img: uint8 HxWx3 (y down). Uploaded y-up, like the app does."""
        if self.tex_img is img: return
        if self.tex is None: self.tex = gl.glGenTextures(1)
        gl.glBindTexture(gl.GL_TEXTURE_2D, self.tex)
        for p, v in ((gl.GL_TEXTURE_MIN_FILTER, gl.GL_LINEAR), (gl.GL_TEXTURE_MAG_FILTER, gl.GL_LINEAR), (gl.GL_TEXTURE_WRAP_S, gl.GL_CLAMP_TO_EDGE), (gl.GL_TEXTURE_WRAP_T, gl.GL_CLAMP_TO_EDGE)):
            gl.glTexParameteri(gl.GL_TEXTURE_2D, p, v)
        a = np.ascontiguousarray(np.flipud(img[..., :3]).astype(np.uint8))
        gl.glPixelStorei(gl.GL_UNPACK_ALIGNMENT, 1)
        gl.glTexImage2D(gl.GL_TEXTURE_2D, 0, gl.GL_RGB, a.shape[1], a.shape[0], 0, gl.GL_RGB, gl.GL_UNSIGNED_BYTE, a)
        self.tex_img = img

    def attrib(self, prog, name, data, size):
        loc = gl.glGetAttribLocation(prog, name)
        if loc < 0: return
        gl.glEnableVertexAttribArray(loc); gl.glVertexAttribPointer(loc, size, gl.GL_FLOAT, False, 0, data)
        return loc

    def uniforms(self, prog, d, names):
        for k in names:
            if k not in d: continue
            loc = gl.glGetUniformLocation(prog, k); v = d[k]
            if loc < 0: continue
            if len(v) == 4: gl.glUniform4f(loc, *v)
            elif len(v) == 3: gl.glUniform3f(loc, *v)
            elif len(v) == 9: gl.glUniformMatrix3fv(loc, 1, False, np.array([v[0], v[3], v[6], v[1], v[4], v[7], v[2], v[5], v[8]], np.float32))

    LOOK = ["D0", "D1", "D2", "D3", "D4", "D5", "C0", "C1", "C2"]
    def draw(self, draws, w, h):
        self.target(w, h); gl.glBindFramebuffer(gl.GL_FRAMEBUFFER, self.fbo); gl.glViewport(0, 0, w, h)
        gl.glClearColor(0, 0, 0, 1); gl.glClear(gl.GL_COLOR_BUFFER_BIT)
        gl.glEnable(gl.GL_BLEND); gl.glBlendFunc(gl.GL_ONE, gl.GL_ONE_MINUS_SRC_ALPHA)
        full = [(-1, -1), (1, -1), (1, 1), (-1, -1), (1, 1), (-1, 1)]
        for d in draws:
            k = d["kind"]
            if k in ("piece", "curl"):
                prog = self.piece if k == "piece" else self.curl
                gl.glUseProgram(prog)
                gl.glActiveTexture(gl.GL_TEXTURE0); gl.glBindTexture(gl.GL_TEXTURE_2D, self.tex); gl.glUniform1i(gl.glGetUniformLocation(prog, "T"), 0)
                gl.glUniform4f(gl.glGetUniformLocation(prog, "Vp"), 0, 0, w, h)
                self.uniforms(prog, d, self.LOOK + ["Hi", "CU"])
                if k == "piece":
                    v = d["verts"]; tri = [v[0]] + [x for i in range(1, len(v) - 1) for x in (v[i], v[i + 1], v[0])][:-1]
                    tri = [v[0], v[1], v[2]] + [x for i in range(2, len(v) - 1) for x in (v[0], v[i], v[i + 1])]
                    P = np.array([[x, y, ww] for (x, y, ww, _, _) in tri], np.float32); U = np.array([[a, b] for (_, _, _, a, b) in tri], np.float32)
                else:
                    P = np.array([[x, y, 1] for x, y in full], np.float32); U = np.zeros((6, 2), np.float32)
                l1 = self.attrib(prog, "aP", P, 3); l2 = self.attrib(prog, "aUv", U, 2)
                gl.glDrawArrays(gl.GL_TRIANGLES, 0, len(P))
                for l in (l1, l2):
                    if l is not None: gl.glDisableVertexAttribArray(l)
            elif k == "prop":
                prog = self.propp; gl.glUseProgram(prog)
                gl.glUniform4f(gl.glGetUniformLocation(prog, "Vp"), 0, 0, w, h)
                self.uniforms(prog, d, ["P0", "P1", "P2", "P3", "PC0", "PC1", "PC2"])
                v = d["verts"]; tri = [v[0], v[1], v[2], v[0], v[2], v[3]]
                P = np.array([[x, y, ww] for (x, y, ww, _, _) in tri], np.float32); U = np.array([[a, b] for (_, _, _, a, b) in tri], np.float32)
                l1 = self.attrib(prog, "aP", P, 3); l2 = self.attrib(prog, "aUv", U, 2)
                gl.glDrawArrays(gl.GL_TRIANGLES, 0, 6)
                for l in (l1, l2):
                    if l is not None: gl.glDisableVertexAttribArray(l)
            elif k == "over":
                prog = self.over; gl.glUseProgram(prog)
                self.uniforms(prog, d, ["O0", "O1", "O2", "OC"])
                P = np.array([[x, y, 1] for x, y in full], np.float32)
                l1 = self.attrib(prog, "aP", P, 3); gl.glDrawArrays(gl.GL_TRIANGLES, 0, 6); gl.glDisableVertexAttribArray(l1)
            elif k == "parts":
                prog = self.part; gl.glUseProgram(prog)
                Ps, Qs, Cs, Ks = [], [], [], []
                for q in d["quads"]:
                    c = q["c"]
                    for i in (0, 1, 2, 0, 2, 3):
                        Ps.append(c[i][:2]); Qs.append(c[i][2:]); Cs.append(q["col"]); Ks.append([q["k"]])
                ls = [self.attrib(prog, "aP", np.array(Ps, np.float32), 2), self.attrib(prog, "aQ", np.array(Qs, np.float32), 2),
                      self.attrib(prog, "aC", np.array(Cs, np.float32), 4), self.attrib(prog, "aK", np.array(Ks, np.float32), 1)]
                gl.glDrawArrays(gl.GL_TRIANGLES, 0, len(Ps))
                for l in ls:
                    if l is not None: gl.glDisableVertexAttribArray(l)
        gl.glDisable(gl.GL_BLEND)
        buf = np.zeros((h, w, 4), np.uint8)
        gl.glReadPixels(0, 0, w, h, gl.GL_RGBA, gl.GL_UNSIGNED_BYTE, buf)
        a = buf
        return np.flipud(a[..., :3]).copy()

_GL = None
def gl_ctx():
    global _GL
    if _GL is None: _GL = GL()
    return _GL

def effect_u(p, phase):
    """Thumbnail/clip phase 0..1 of an In/Out/Combo preview -> effect u (In: build then hold; Out: hold then leave)."""
    return phase

def frame(p, u, img, w, h, sec=None):
    g = gl_ctx(); g.image(img)
    return g.draw(fe.scene(p, u, u * p.get("dur", 1000) / 1000.0 if sec is None else sec, w / h), w, h)
