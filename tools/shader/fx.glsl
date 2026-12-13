// Emmavengers Studio effect renderer (renderers 4 and 5). ONE source for the app (preview + export) and the catalog tools
// (thumbnails, contact sheets, distinctness check), so every picture of an effect comes from the same shader code.
// Sections start with "//@ NAME". GLSL ES 1.00. All original code.

//@ COMMON
#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float vnoise(vec2 p) {
  vec2 i = floor(p); vec2 f = fract(p); vec2 w = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), w.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), w.x), w.y);
}
float fbm(vec2 p) { return vnoise(p) * 0.5 + vnoise(p * 2.03 + 7.1) * 0.3 + vnoise(p * 4.1 + 3.3) * 0.2; }
// signed distance to shapes, p in a space where the frame height spans -1..1 (x scaled by the aspect), r = size
float sdShape(float k, vec2 p, float r) {
  if (k < 0.5) return length(p) - r;                                            // 0 circle
  if (k < 1.5) return (abs(p.x) + abs(p.y)) * 0.70710678 - r * 0.70710678;       // 1 diamond
  if (k < 2.5) {                                                                // 2 star (5 points)
    float a = atan(p.x, p.y); float seg = 6.2831853 / 5.0;
    a = mod(a + seg * 0.5, seg) - seg * 0.5;
    vec2 q = length(p) * vec2(cos(a), abs(sin(a)));
    vec2 tip = vec2(r, 0.0); vec2 inner = r * 0.45 * vec2(cos(seg * 0.5), sin(seg * 0.5));
    vec2 e = inner - tip; vec2 w = q - tip;
    float h = clamp(dot(w, e) / dot(e, e), 0.0, 1.0);
    float d = length(w - e * h);
    return (e.x * w.y - e.y * w.x) > 0.0 ? -d : d;
  }
  if (k < 3.5) {                                                                // 3 heart
    vec2 q = p / max(r, 1e-4); q.y = q.y + 0.5; q.x = abs(q.x);
    float d;
    if (q.y + q.x > 1.0) d = length(q - vec2(0.25, 0.75)) - 0.35355339;
    else d = sqrt(min(dot(q - vec2(0.0, 1.0), q - vec2(0.0, 1.0)), dot(q - 0.5 * max(q.x + q.y, 0.0), q - 0.5 * max(q.x + q.y, 0.0)))) * sign(q.x - q.y);
    return d * r;
  }
  if (k < 4.5) { vec2 q = abs(p); return max(q.x * 0.8660254 + q.y * 0.5, q.y) - r; }   // 4 hexagon
  vec2 q = abs(p) - vec2(r * 0.8, r) + 0.18 * r; return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - 0.18 * r;  // 5 rounded rectangle
}

//@ PIECE_VS
attribute vec3 aP;   // output position, homogeneous (x, y, w): H * (src.x, src.y, 1) computed on the CPU
attribute vec2 aUv;  // source texture coordinate
varying vec2 vUv;
void main() { gl_Position = vec4(aP.xy, 0.0, aP.z); vUv = aUv; }

//@ CURL_VS
attribute vec3 aP;
attribute vec2 aUv;
varying vec2 vN;
void main() { gl_Position = vec4(aP.xy, 0.0, 1.0); vN = aP.xy; }

//@ PIECE_FS
uniform sampler2D T;
uniform vec4 Vp;   // viewport (x, y, w, h) in pixels
uniform vec4 D0;   // swirl (radians), ripple, pinch, wave
uniform vec4 D1;   // zoom blur, glitch, scanlines, dissolve
uniform vec4 D2;   // light sweep position, tint, grey, flash (glow)
uniform vec4 D3;   // alpha, rgb split, blur, seconds
uniform vec4 D4;   // aspect, seed, shade, mask shape (-1 = none)
uniform vec4 D5;   // mask size, bloom, pixelate, page-back paper (curl)
uniform vec3 C0;   // tint colour
uniform vec3 C1;   // sweep colour
uniform vec3 C2;   // dissolve edge colour
#ifdef CURL
uniform mat3 Hi;   // output -> source plane (inverse of the picture pose)
uniform vec4 CU;   // curl direction (x, y) in aspect space, radius, line position
varying vec2 vN;
#else
varying vec2 vUv;
#endif
vec4 tap(vec2 uv) { if (uv.x < 0.0 || uv.y < 0.0 || uv.x > 1.0 || uv.y > 1.0) return vec4(0.0); return vec4(texture2D(T, uv).rgb, 1.0); }
vec2 distort(vec2 uv) {
  float as = D4.x; vec2 c = (uv - 0.5) * vec2(as, 1.0); float r = length(c);
#ifndef NO_SWIRL
  if (abs(D0.x) > 0.0001) { float k = 1.0 - smoothstep(0.0, 0.75, r); float a = D0.x * k * k; float cs = cos(a); float sn = sin(a); c = vec2(c.x * cs - c.y * sn, c.x * sn + c.y * cs); }
#endif
#ifndef NO_PINCH
  if (abs(D0.z) > 0.0001) { float rr = length(c); if (rr > 0.0) c *= pow(clamp(rr / 0.75, 0.0001, 4.0), D0.z * 0.9); }
#endif
#ifndef NO_RIPPLE
  if (D0.y > 0.0001) { float rr = length(c); c += (rr > 0.0 ? c / rr : vec2(0.0)) * sin(rr * 42.0 - D3.w * 9.0) * D0.y * 0.025 * (1.0 - smoothstep(0.2, 0.9, rr)); }
#endif
  uv = c / vec2(as, 1.0) + 0.5;
#ifndef NO_WAVE
  if (D0.w > 0.0001) uv.x += sin(uv.y * 13.0 + D3.w * 7.0) * D0.w * 0.035;
#endif
#ifndef NO_GLITCH
  if (D1.y > 0.0001) {
    float st = floor(D3.w * 18.0);
    float band = floor(uv.y * 22.0);
    float n = hash(vec2(band, st) + D4.y);
    if (n < D1.y * 0.65) uv.x += (hash(vec2(band * 1.7, st + 3.0)) - 0.5) * 0.28 * D1.y;
    float blk = hash(floor(uv * vec2(7.0, 11.0)) + st * 1.31);
    if (blk < D1.y * 0.18) uv += (vec2(hash(vec2(st, blk)), hash(vec2(blk, st))) - 0.5) * 0.12 * D1.y;
  }
#endif
  return uv;
}
vec4 look(vec2 uv) {
  float zb = D1.x; float b = D3.z * 0.025;
  vec4 c;
#ifndef NO_BLUR
  if (zb > 0.0001 || b > 0.0001) {
    c = vec4(0.0);
    for (int k = 0; k < 9; k++) {
      float f = float(k) / 8.0; float ang = float(k) * 2.39996;
      c += tap(uv + (vec2(0.5) - uv) * zb * 0.22 * f + b * f * vec2(cos(ang), sin(ang)));
    }
    c /= 9.0;
  } else
#endif
  c = tap(uv);
#ifndef NO_RGB
  float g = D3.y * 0.02 + D1.y * 0.012;
  if (g > 0.00001) { vec4 a = tap(uv + vec2(g, 0.0)); vec4 bb = tap(uv - vec2(g, 0.0)); c.r = a.r; c.b = bb.b; c.a = max(c.a, max(a.a, bb.a)); }
#endif
  return c;
}
void main() {
  vec2 uv;
  float back = 0.0; float occ = 1.0;
  vec2 sp = (gl_FragCoord.xy - Vp.xy) / Vp.zw;   // 0..1 over the frame, y up
#ifdef CURL
  vec3 s = Hi * vec3(vN, 1.0);
  if (s.z <= 0.0) { gl_FragColor = vec4(0.0); return; }
  vec2 o = s.xy / s.z; float as = D4.x; vec2 q = vec2(o.x * as, o.y);
  vec2 n = CU.xy; float R = CU.z; float d = dot(q, n) - CU.w;
  vec2 src = vec2(99.0); float PI = 3.14159265; occ = 1.0;
  if (d > R) { gl_FragColor = vec4(0.0); return; }
  if (d >= 0.0) {
    float t1 = asin(clamp(d / R, -1.0, 1.0));
    vec2 q2 = q - n * (d - (PI - t1) * R);
    vec2 u2 = vec2(q2.x / as, q2.y) * 0.5 + 0.5;
    if (u2.x >= 0.0 && u2.y >= 0.0 && u2.x <= 1.0 && u2.y <= 1.0) { src = u2; back = 1.0 - 0.35 * (d / R); }
    else { vec2 q1 = q - n * (d - t1 * R); src = vec2(q1.x / as, q1.y) * 0.5 + 0.5; back = 0.0; }
  } else {
    vec2 q3 = q - n * (d - (PI * R - d));
    vec2 u3 = vec2(q3.x / as, q3.y) * 0.5 + 0.5;
    if (u3.x >= 0.0 && u3.y >= 0.0 && u3.x <= 1.0 && u3.y <= 1.0) { src = u3; back = 0.65; }
    else { src = vec2(q.x / as, q.y) * 0.5 + 0.5; occ = 1.0 - 0.38 * D5.w * exp(d / (R * 0.7)); }
  }
  uv = src;
#else
  uv = vUv;
#endif
#ifndef NO_PIXEL
  if (D5.z > 0.0001) { float cells = 4.0 + 150.0 * pow(1.0 - clamp(D5.z, 0.0, 1.0), 2.2); vec2 g = vec2(cells * D4.x, cells); uv = (floor(uv * g) + 0.5) / g; }   // pixelate
#endif
  vec2 du = distort(uv);
  vec4 c = look(du);
  if (c.a <= 0.0) { gl_FragColor = vec4(0.0); return; }
  vec3 col = c.rgb;
  float a = c.a * clamp(D3.x, 0.0, 1.0);
#ifndef NO_DISSOLVE
  if (D1.w > 0.0001) {                                                         // noise dissolve with glowing edges
    float nn = fbm(uv * vec2(D4.x, 1.0) * 5.0 + D4.y);
    float th = D1.w * 1.12 - 0.06;
    if (nn < th) { gl_FragColor = vec4(0.0); return; }
    float e = 1.0 - smoothstep(0.0, 0.07, nn - th);
    col = mix(col, C2 * 1.4, e * step(0.001, D1.w));
  }
#endif
#ifndef NO_BLOOM
  if (D5.y > 0.0001) { vec3 hi = max(col - 0.55, 0.0); col += hi * hi * 3.0 * D5.y + col * 0.25 * D5.y; }   // bloom
#endif
#ifndef NO_TINT
  if (D2.y > 0.0001) col = mix(col, col * C0 * 1.5 + C0 * 0.15, D2.y);
#endif
#ifndef NO_GREY
  if (D2.z > 0.0001) col = mix(col, vec3(dot(col, vec3(0.299, 0.587, 0.114))), D2.z);
#endif
#ifndef NO_SWEEP
  if (D2.x > -0.9) { float dd = dot(uv - 0.5, vec2(0.894, 0.447)) - (D2.x - 0.5) * 1.5; col += C1 * exp(-dd * dd / 0.0035) * 0.9; }
#endif
#ifndef NO_SCAN
  if (D1.z > 0.0001) col *= 1.0 - D1.z * 0.45 * step(0.5, fract(sp.y * 180.0));
#endif
  col *= D4.z;
  if (back > 0.0) {
    vec3 pap = vec3(0.985, 0.957, 0.89) * (0.965 + 0.035 * vnoise(uv * vec2(D4.x, 1.0) * 260.0)) * (0.6 + 0.42 * back) + vec3(0.06) * pow(back, 8.0);
    col = mix(mix(col, vec3(0.93, 0.92, 0.9), 0.55 + 0.4 * D5.w) * mix(back, 0.55 + 0.45 * back, D5.w), pap, D5.w);
  }
  col *= occ;
  col += (1.0 - col) * clamp(D2.w, 0.0, 1.0);
#ifndef NO_MASK
  if (D4.w > -0.5) {                                                           // shape mask (screen space)
    vec2 p = (sp - 0.5) * 2.0 * vec2(D4.x, 1.0);
    float dm = sdShape(D4.w, p, D5.x);
    a *= 1.0 - smoothstep(-0.006, 0.006, dm);
  }
#endif
  gl_FragColor = vec4(clamp(col, 0.0, 1.0) * a, a);
}

//@ PART_VS
attribute vec2 aP;   // output position (NDC)
attribute vec2 aQ;   // -1..1 inside the particle
attribute vec4 aC;   // colour (rgb) + opacity
attribute float aK;  // shape
varying vec2 vQ; varying vec4 vC; varying float vK;
void main() { gl_Position = vec4(aP, 0.0, 1.0); vQ = aQ; vC = aC; vK = aK; }

//@ PART_FS
varying vec2 vQ; varying vec4 vC; varying float vK;
void main() {
  vec2 p = vQ; float r = length(p); float a = 0.0; vec3 col = vC.rgb;
  float k = vK;
  if (k < 0.5) a = 1.0 - smoothstep(0.55, 1.0, r);                                                   // 0 soft dot (dust, bokeh)
  else if (k < 1.5) { float x = abs(p.x); float y = abs(p.y);                                         // 1 sparkle (four-point glint)
    a = clamp(exp(-r * r * 22.0) * 1.4 + exp(-x * 16.0) * exp(-y * 2.6) + exp(-y * 16.0) * exp(-x * 2.6), 0.0, 1.0); col = mix(col, vec3(1.0), exp(-r * r * 40.0)); }
  else if (k < 2.5) { a = 1.0 - smoothstep(-0.03, 0.03, sdShape(2.0, p, 0.95)); col *= 0.85 + 0.3 * (1.0 - r); }   // 2 star
  else if (k < 3.5) { a = 1.0 - smoothstep(-0.04, 0.04, sdShape(3.0, p * 1.05 + vec2(0.0, 0.05), 0.9)); col *= 0.85 + 0.35 * smoothstep(0.6, -0.4, p.x + p.y); } // 3 heart
  else if (k < 4.5) { vec2 q = abs(p); a = step(q.x, 0.95) * step(q.y, 0.5); col *= 0.8 + 0.4 * step(0.0, p.y); }             // 4 confetti
  else if (k < 5.5) { vec2 q = p - vec2(0.0, 0.18); float e = length(q * vec2(1.15, 0.95));                                     // 5 balloon
    float body = 1.0 - smoothstep(0.66, 0.72, e);
    float knot = (1.0 - step(0.07, abs(p.x))) * step(-0.62, p.y) * (1.0 - step(-0.52, p.y));
    float str = (1.0 - smoothstep(0.012, 0.03, abs(p.x + 0.05 * sin(p.y * 9.0)))) * (1.0 - step(-0.6, p.y));
    a = max(body, max(knot, str * 0.8)); col = mix(col, vec3(1.0), body * exp(-dot(q - vec2(-0.22, 0.25), q - vec2(-0.22, 0.25)) * 30.0) * 0.8); col = mix(col, vec3(0.9), str * (1.0 - body)); }
  else if (k < 6.5) { vec2 q = vec2(p.x * 1.9, p.y); a = 1.0 - smoothstep(0.85, 0.95, length(q) + abs(p.y) * 0.25); col *= 0.8 + 0.3 * (1.0 - abs(p.x)); } // 6 petal
  else if (k < 7.5) { a = (1.0 - smoothstep(0.2, 1.0, r)) * (0.55 + 0.45 * vnoise(p * 3.0 + vC.a * 7.0)); }           // 7 smoke puff
  else if (k < 8.5) { vec2 q = p; q.y += 0.2; float d = length(q) - 0.55; d = max(d, 0.0) + max(0.0, abs(q.x) * 1.6 - (0.55 - q.y) * 0.85);   // 8 droplet
    a = 1.0 - smoothstep(0.0, 0.08, d); col = mix(col, vec3(1.0), exp(-dot(q - vec2(-0.18, 0.1), q - vec2(-0.18, 0.1)) * 40.0)); }
  else if (k < 9.5) { a = (1.0 - smoothstep(0.88, 0.98, r)) * (0.25 + 0.75 * smoothstep(0.6, 0.92, r)); col = mix(col, vec3(1.0), exp(-dot(p - vec2(-0.35, 0.35), p - vec2(-0.35, 0.35)) * 25.0)); a = max(a, exp(-dot(p - vec2(-0.35, 0.35), p - vec2(-0.35, 0.35)) * 25.0)); } // 9 bubble
  else if (k < 10.5) { float an = atan(p.y, p.x); float pr = 0.55 + 0.4 * abs(cos(an * 2.5));                          // 10 flower
    a = 1.0 - smoothstep(pr - 0.06, pr, r); col = mix(col, vec3(1.0, 0.85, 0.25), 1.0 - smoothstep(0.18, 0.24, r)); }
  else { a = (1.0 - smoothstep(0.08, 0.16, abs(r - 0.78))); }                                                           // 11 ring
  a *= clamp(vC.a, 0.0, 1.0);
  gl_FragColor = vec4(col * a, a);
}

//@ OVER_VS
attribute vec3 aP;
attribute vec2 aUv;
varying vec2 vS;
void main() { gl_Position = vec4(aP.xy, 0.0, 1.0); vS = aP.xy * 0.5 + 0.5; }

//@ OVER_FS
varying vec2 vS;          // 0..1 over the frame, y up
uniform vec4 O0;          // mode, amount, aspect, seconds
uniform vec4 O1;          // position (x, y; y up), size, u
uniform vec4 O2;          // mask shape, mask size, width, -
uniform vec3 OC;          // colour
void main() {
#ifdef OM
  float m = OM;
#else
  float m = O0.x;
#endif
  float amt = O0.y; float as = O0.z; vec2 s = vS; vec2 p = (s - 0.5) * vec2(as, 1.0) * 2.0;
  vec3 col = OC; float a = 0.0; float add = 0.0;
  if (m < 1.5) {                                                         // 1 curtains: amount = how closed (1 closed, 0 open)
    float w = 0.5 * amt + 0.004;
    float x = s.x < 0.5 ? s.x : 1.0 - s.x;
    float sw = w * (1.0 - 0.22 * (1.0 - amt) * (1.0 - s.y) * (1.0 - s.y));
    float inC = step(x, sw);
    float pleat = 0.55 + 0.45 * cos((x / max(sw, 0.02)) * 3.14159 * 7.0);
    float val = step(0.9, s.y) * step(0.0, amt - 0.001);
    float scal = step(0.9 - 0.02 * abs(sin(s.x * 3.14159 * 10.0)), s.y) * step(0.0, amt - 0.001);
    a = max(inC, scal); col = OC * mix(pleat, 0.75 + 0.25 * cos(s.x * 60.0), scal) * (0.7 + 0.3 * s.y);
    col = mix(col, vec3(1.0, 0.82, 0.3), scal * step(s.y, 0.905) * 0.9);
  } else if (m < 2.5) {                                                  // 2 lens flare (additive) moving to O1.xy
    vec2 c = (O1.xy - 0.5) * vec2(as, 1.0) * 2.0; vec2 d = p - c; float r = length(d);
    float core = exp(-r * r * 30.0) * 1.2 + exp(-r * 4.0) * 0.35;
    float streak = exp(-abs(d.y) * 60.0) * exp(-abs(d.x) * 1.6) * 0.8;
    float ghosts = 0.0;
    for (int i = 1; i < 4; i++) { vec2 g = -c * (0.4 * float(i)); float rr = length(p - g); ghosts += (1.0 - smoothstep(0.03, 0.07 + 0.03 * float(i), abs(rr - 0.06 * float(i)))) * 0.25; }
    a = clamp((core + streak + ghosts) * amt, 0.0, 1.0); add = 1.0;
  } else if (m < 3.5) {                                                  // 3 light rays from O1.xy (additive)
    vec2 c = (O1.xy - 0.5) * vec2(as, 1.0) * 2.0; vec2 d = p - c; float an = atan(d.y, d.x);
    float ray = pow(0.5 + 0.5 * sin(an * 14.0 + O1.w * 6.0), 6.0) * 0.8 + pow(0.5 + 0.5 * sin(an * 5.0 - O1.w * 4.0), 10.0) * 0.6;
    a = clamp(ray * exp(-length(d) * 0.9) * amt + exp(-length(d) * 5.0) * amt * 0.8, 0.0, 1.0); add = 1.0;
  } else if (m < 4.5) {                                                  // 4 black hole at the centre
    float r = length(p); float rad = 0.34 * amt;
    float an = atan(p.y, p.x) + 6.0 / (r + 0.2) + O0.w * 3.0;
    float disk = 1.0 - smoothstep(rad * 0.82, rad, r);
    float ring = exp(-pow((r - rad * 1.08) / (0.05 + 0.1 * amt), 2.0)) * (0.6 + 0.4 * sin(an * 4.0));
    col = mix(OC * ring * 1.6, vec3(0.0), disk); a = clamp(disk + ring * amt, 0.0, 1.0);
  } else if (m < 5.5) {                                                  // 5 smoke / mist
    float n = fbm(p * 1.6 + vec2(O0.w * 0.25, O0.w * 0.12)) * 0.65 + fbm(p * 3.4 - vec2(O0.w * 0.18, 0.0)) * 0.35;
    a = clamp((n - 0.28) * 2.2, 0.0, 1.0) * amt; col = OC * (0.85 + 0.25 * n);
  } else if (m < 6.5) {                                                  // 6 rainbow arc (rises with amount)
    vec2 c = vec2(0.0, -1.15 + 0.35 * amt); float r = length(p - c);
    float t = (r - 1.0) / 0.42; float inside = step(0.0, t) * step(t, 1.0);
    vec3 rb = clamp(abs(mod(t * 6.0 + vec3(0.0, 4.0, 2.0), 6.0) - 3.0) - 1.0, 0.0, 1.0);
    col = rb; a = inside * amt * 0.85 * smoothstep(0.0, 0.08, t) * smoothstep(1.0, 0.92, t);
  } else if (m < 7.5) {                                                  // 7 vignette
    float v = smoothstep(0.55, 1.55, length(p / vec2(as, 1.0) * vec2(1.0, 1.0)));
    col = vec3(0.0); a = v * amt;
  } else if (m < 8.5) {                                                  // 8 frame border around the mask shape
    float d = sdShape(O2.x, p, O2.y);
    float w = O2.z; a = (1.0 - smoothstep(w * 0.5, w * 0.5 + 0.008, abs(d))) * amt;
    col = OC * (0.85 + 0.3 * smoothstep(-w, w, d));
  } else {                                                               // 9 light leak (warm glow from a corner, additive)
    vec2 c = (O1.xy - 0.5) * vec2(as, 1.0) * 2.0; float r = length(p - c);
    a = clamp(exp(-r * r * 0.9) * amt * (0.8 + 0.2 * sin(O0.w * 2.0 + p.x * 2.0)), 0.0, 1.0); add = 1.0;
  }
  if (add > 0.5) gl_FragColor = vec4(col * a, 0.0);        // additive: blend ONE, ONE_MINUS_SRC_ALPHA with alpha 0
  else gl_FragColor = vec4(col * a, a);
}

//@ PROP_FS
// Scene props (renderer 5): procedural, original artwork drawn on a posed rectangle (see tools/fx_engine.py prop_draw).
uniform vec4 Vp;          // viewport (x, y, w, h) in pixels
uniform vec4 P0;          // mode, alpha, prop aspect (w / h), seconds
uniform vec4 P1;          // p0..p3 (meaning per mode)
uniform vec4 P2;          // the picture's rectangle inside the prop (q units, -1..1)
uniform vec4 P3;          // seed, frame aspect, shade, prop height on screen (fraction of the frame height)
uniform vec3 PC0; uniform vec3 PC1; uniform vec3 PC2;
varying vec2 vUv;
float sdBox(vec2 p, vec2 b, float r) { vec2 q = abs(p) - b + r; return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - r; }
float sdSeg(vec2 p, vec2 a, vec2 b) { vec2 pa = p - a; vec2 ba = b - a; float h = clamp(dot(pa, ba) / max(dot(ba, ba), 1e-6), 0.0, 1.0); return length(pa - ba * h); }
float fillA(float d, float w) { return 1.0 - smoothstep(-w, w, d); }
vec2 rot2(vec2 p, float a) { float c = cos(a); float s = sin(a); return vec2(c * p.x - s * p.y, s * p.x + c * p.y); }
void lay(inout vec4 acc, vec3 c, float a) { acc.rgb = c * a + acc.rgb * (1.0 - a); acc.a = a + acc.a * (1.0 - a); }
// 5x7 pixel font (original): column bit masks, bit r = row r from the top. Codes: 0 space, 1 A, 2 D, 3 E, 4 G, 5 I, 6 M, 7 N, 8 O, 9 R, 10 S, 11 T, 12 V, 13 Y, 14 ?, 15 !, 16 H, 17 >
float gcol(float ch, float x) {
  vec4 a = vec4(0.0); float b = 0.0;
  if (ch < 1.5) { a = vec4(126.0, 9.0, 9.0, 9.0); b = 126.0; }
  else if (ch < 2.5) { a = vec4(127.0, 65.0, 65.0, 65.0); b = 62.0; }
  else if (ch < 3.5) { a = vec4(127.0, 73.0, 73.0, 73.0); b = 65.0; }
  else if (ch < 4.5) { a = vec4(62.0, 65.0, 65.0, 73.0); b = 57.0; }
  else if (ch < 5.5) { a = vec4(65.0, 65.0, 127.0, 65.0); b = 65.0; }
  else if (ch < 6.5) { a = vec4(127.0, 2.0, 12.0, 2.0); b = 127.0; }
  else if (ch < 7.5) { a = vec4(127.0, 2.0, 4.0, 8.0); b = 127.0; }
  else if (ch < 8.5) { a = vec4(62.0, 65.0, 65.0, 65.0); b = 62.0; }
  else if (ch < 9.5) { a = vec4(127.0, 9.0, 25.0, 41.0); b = 70.0; }
  else if (ch < 10.5) { a = vec4(70.0, 73.0, 73.0, 73.0); b = 49.0; }
  else if (ch < 11.5) { a = vec4(1.0, 1.0, 127.0, 1.0); b = 1.0; }
  else if (ch < 12.5) { a = vec4(31.0, 32.0, 64.0, 32.0); b = 31.0; }
  else if (ch < 13.5) { a = vec4(3.0, 4.0, 120.0, 4.0); b = 3.0; }
  else if (ch < 14.5) { a = vec4(2.0, 1.0, 81.0, 9.0); b = 6.0; }
  else if (ch < 15.5) { a = vec4(0.0, 0.0, 95.0, 0.0); b = 0.0; }
  else if (ch < 16.5) { a = vec4(14.0, 31.0, 62.0, 31.0); b = 14.0; }
  else if (ch < 17.5) { a = vec4(127.0, 62.0, 28.0, 8.0); b = 0.0; }
  if (ch < 0.5) return 0.0;
  return x < 0.5 ? a.x : x < 1.5 ? a.y : x < 2.5 ? a.z : x < 3.5 ? a.w : b;
}
// strings: 0 "EMMAVENGERS TIMES", 1 "READY?", 2 "GO!", 3 "HHH"
float charAt(float s, float i) {
  if (s < 0.5) {
    if (i < 0.5) return 3.0;
    else if (i < 1.5) return 6.0;
    else if (i < 2.5) return 6.0;
    else if (i < 3.5) return 1.0;
    else if (i < 4.5) return 12.0;
    else if (i < 5.5) return 3.0;
    else if (i < 6.5) return 7.0;
    else if (i < 7.5) return 4.0;
    else if (i < 8.5) return 3.0;
    else if (i < 9.5) return 9.0;
    else if (i < 10.5) return 10.0;
    else if (i < 11.5) return 0.0;
    else if (i < 12.5) return 11.0;
    else if (i < 13.5) return 5.0;
    else if (i < 14.5) return 6.0;
    else if (i < 15.5) return 3.0;
    else if (i < 16.5) return 10.0;
  }
  else if (s < 1.5) {
    if (i < 0.5) return 9.0;
    else if (i < 1.5) return 3.0;
    else if (i < 2.5) return 1.0;
    else if (i < 3.5) return 2.0;
    else if (i < 4.5) return 13.0;
    else if (i < 5.5) return 14.0;
  }
  else if (s < 2.5) {
    if (i < 0.5) return 4.0;
    else if (i < 1.5) return 8.0;
    else if (i < 2.5) return 15.0;
  }
  else if (s < 3.5) {
    if (i < 0.5) return 16.0;
    else if (i < 1.5) return 16.0;
    else if (i < 2.5) return 16.0;
  }
  return 0.0;
}
float strLen(float s) { return s < 0.5 ? 17.0 : s < 1.5 ? 6.0 : s < 2.5 ? 3.0 : s < 3.5 ? 3.0 : 0.0; }
// text in cell units: c.x to the right (6 cells per character), c.y down (rows 0..6)
float txt(vec2 c, float s) {
  float n = strLen(s);
  if (c.x < 0.0 || c.y < 0.0 || c.y >= 7.0 || c.x >= n * 6.0 - 1.0) return 0.0;
  float i = floor(c.x / 6.0); float x = c.x - i * 6.0; if (x >= 5.0) return 0.0;
  float bits = gcol(charAt(s, i), floor(x));
  return mod(floor(bits / exp2(floor(c.y))), 2.0);
}
// foil balloon body: 0 round, 1 heart, 2 star
float balloonD(vec2 x, float k, float R) {
  if (k < 0.5) { vec2 y = x / vec2(0.9, 1.04); if (y.y < 0.0) y.x *= 1.0 + 0.35 * clamp(-y.y / R, 0.0, 1.0); return (length(y) - R) * 0.92; }
  if (k < 1.5) return sdShape(3.0, x * vec2(0.95, 1.0) - vec2(0.0, R * 0.08), R * 1.4);
  return sdShape(2.0, rot2(x, 0.0), R * 1.18) - R * 0.07;
}
vec2 rocketPath(float t, float ar) { return vec2(mix(-ar - 0.4, ar + 0.4, t), -0.6 + 0.95 * t + 0.3 * sin(t * 3.14159)); }
float pawD(vec2 p, float ar) {
  vec2 c = vec2(-ar + 0.95, 0.0);
  float d = sdSeg(p, c, vec2(ar + 0.6, -0.05)) - 0.5 - 0.04 * smoothstep(c.x, ar, p.x);
  d = min(d, length((p - c) * vec2(1.0, 1.08)) - 0.74);
  for (int i = 0; i < 4; i++) { float an = radians(132.0 + 32.0 * float(i)); float dd = length(p - c - 0.72 * vec2(cos(an), sin(an))) - 0.27; d = min(d, dd) - 0.035 * exp(-abs(d - dd) * 25.0); }
  return d;
}
float doorD(vec2 p, float wd, float yb, float yt) {
  float b = sdBox(p - vec2(0.0, (yb + yt) * 0.5), vec2(wd, (yt - yb) * 0.5), 0.0);
  float c = length(p - vec2(0.0, yt)) - wd;
  return p.y > yt ? c : b;
}
// high-contrast serif display letters (original vector strokes): glyph units, cap height 1, x from the glyph's left, y up from the baseline
float sgS(vec2 p, vec2 a, vec2 b, float w) { return sdSeg(p, a, b) - w; }
float sgArc(vec2 p, vec2 c, vec2 r, float a0, float a1, float tn, float tk) {
  vec2 d = (p - c) / r; float ph = atan(d.y, d.x); float x = mod(ph - a0, 6.2831853);
  float L = length(d); float span = a1 - a0;
  if (x <= span) { float th = mix(tn, tk, pow(abs(cos(ph)), 1.5)); return (abs(L - 1.0) * min(r.x, r.y)) - th; }
  vec2 e0 = c + r * vec2(cos(a0), sin(a0)); vec2 e1 = c + r * vec2(cos(a1), sin(a1));
  return min(length(p - e0), length(p - e1)) - mix(tn, tk, pow(abs(cos(a0)), 1.5));
}
float gW(float ch) { return ch < 0.5 ? 0.32 : ch < 1.5 ? 0.74 : ch < 3.5 ? 0.62 : ch < 4.5 ? 0.76 : ch < 5.5 ? 0.34 : ch < 6.5 ? 0.92 : ch < 7.5 ? 0.8 : ch < 9.5 ? 0.72 : ch < 10.5 ? 0.6 : ch < 11.5 ? 0.66 : 0.72; }
float serifs(vec2 p, float x, float y0, float y1, float l, float r) {   // bracket serifs at the foot (y0) and/or head (y1) of a stem at x
  float d = 9.0; float t = 0.016;
  if (y0 > -0.5) d = min(d, sgS(p, vec2(x - l, 0.016), vec2(x + r, 0.016), t));
  if (y1 > -0.5) d = min(d, sgS(p, vec2(x - l, 0.984), vec2(x + r, 0.984), t));
  return d;
}
float glyph(float ch, vec2 p) {
  float K = 0.068; float N = 0.019; float d = 9.0;
  if (ch < 0.5) return 9.0;
  if (ch < 1.5) {        // A
    d = min(sgS(p, vec2(0.37, 1.0), vec2(0.63, 0.02), K), sgS(p, vec2(0.37, 1.0), vec2(0.11, 0.02), N));
    d = min(d, sgS(p, vec2(0.2, 0.33), vec2(0.53, 0.33), N));
    d = min(d, min(sgS(p, vec2(0.02, 0.016), vec2(0.21, 0.016), 0.016), sgS(p, vec2(0.52, 0.016), vec2(0.73, 0.016), 0.016)));
  } else if (ch < 3.5) { // E
    d = sgS(p, vec2(0.12, 0.03), vec2(0.12, 0.97), K);
    d = min(d, sgS(p, vec2(0.04, 0.976), vec2(0.56, 0.976), 0.024)); d = min(d, sgS(p, vec2(0.04, 0.024), vec2(0.59, 0.024), 0.024));
    d = min(d, sgS(p, vec2(0.12, 0.51), vec2(0.45, 0.51), N));
    d = min(d, min(sgS(p, vec2(0.56, 0.976), vec2(0.58, 0.78), 0.018), sgS(p, vec2(0.59, 0.024), vec2(0.61, 0.24), 0.018)));
    d = min(d, sgS(p, vec2(0.45, 0.41), vec2(0.45, 0.61), 0.016));
  } else if (ch < 4.5) { // G
    d = sgArc(p, vec2(0.4, 0.5), vec2(0.34, 0.49), 0.55, 5.9, N, K);
    d = min(d, sgS(p, vec2(0.67, 0.08), vec2(0.67, 0.42), K * 0.85)); d = min(d, sgS(p, vec2(0.46, 0.43), vec2(0.76, 0.43), N));
  } else if (ch < 5.5) { // I
    d = min(sgS(p, vec2(0.17, 0.03), vec2(0.17, 0.97), K), serifs(p, 0.17, 0.0, 1.0, 0.14, 0.14));
  } else if (ch < 6.5) { // M
    d = min(sgS(p, vec2(0.09, 0.03), vec2(0.09, 0.97), N), sgS(p, vec2(0.81, 0.03), vec2(0.81, 0.97), K));
    d = min(d, min(sgS(p, vec2(0.1, 0.98), vec2(0.46, 0.04), K), sgS(p, vec2(0.46, 0.04), vec2(0.8, 0.98), N)));
    d = min(d, min(serifs(p, 0.09, 0.0, -1.0, 0.08, 0.08), serifs(p, 0.81, 0.0, 1.0, 0.11, 0.1)));
    d = min(d, sgS(p, vec2(0.02, 0.984), vec2(0.12, 0.984), 0.016));
  } else if (ch < 7.5) { // N
    d = min(sgS(p, vec2(0.1, 0.03), vec2(0.1, 0.97), N), sgS(p, vec2(0.69, 0.0), vec2(0.69, 0.97), N));
    d = min(d, sgS(p, vec2(0.11, 0.97), vec2(0.68, 0.02), K));
    d = min(d, min(serifs(p, 0.1, 0.0, 1.0, 0.09, 0.07), serifs(p, 0.69, -1.0, 1.0, 0.09, 0.09)));
  } else if (ch < 9.5) { // R
    d = sgS(p, vec2(0.12, 0.03), vec2(0.12, 0.97), K);
    d = min(d, sgArc(p, vec2(0.4, 0.745), vec2(0.25, 0.235), -1.5708, 1.5708, N, K));
    d = min(d, min(sgS(p, vec2(0.12, 0.98), vec2(0.4, 0.98), N), sgS(p, vec2(0.12, 0.51), vec2(0.4, 0.51), N)));
    d = min(d, sgS(p, vec2(0.38, 0.5), vec2(0.64, 0.03), K * 0.9));
    d = min(d, min(serifs(p, 0.12, 0.0, 1.0, 0.1, 0.08), sgS(p, vec2(0.56, 0.016), vec2(0.74, 0.016), 0.016)));
  } else if (ch < 10.5) { // S
    d = min(sgArc(p, vec2(0.3, 0.745), vec2(0.24, 0.235), 0.35, 4.712, N, K * 0.95), sgArc(p, vec2(0.3, 0.255), vec2(0.26, 0.255), -2.75, 1.5708, N, K));
    d = min(d, min(sgS(p, vec2(0.53, 0.86), vec2(0.53, 1.0), 0.017), sgS(p, vec2(0.06, 0.0), vec2(0.06, 0.16), 0.017)));
  } else if (ch < 11.5) { // T
    d = min(sgS(p, vec2(0.33, 0.03), vec2(0.33, 0.97), K), sgS(p, vec2(0.03, 0.976), vec2(0.63, 0.976), 0.024));
    d = min(d, min(sgS(p, vec2(0.03, 0.976), vec2(0.04, 0.76), 0.018), sgS(p, vec2(0.63, 0.976), vec2(0.62, 0.76), 0.018)));
    d = min(d, sgS(p, vec2(0.19, 0.016), vec2(0.47, 0.016), 0.016));
  } else {               // V
    d = min(sgS(p, vec2(0.08, 0.98), vec2(0.37, 0.02), K), sgS(p, vec2(0.37, 0.02), vec2(0.65, 0.98), N));
    d = min(d, min(sgS(p, vec2(-0.02, 0.984), vec2(0.2, 0.984), 0.016), sgS(p, vec2(0.55, 0.984), vec2(0.74, 0.984), 0.016)));
  }
  return d;
}
// masthead string 0 ("EMMAVENGERS TIMES") as a distance in glyph units; c = position in glyph units from the start of the line
float mast(vec2 c) {
  float x0 = 0.0; float d = 9.0;
  for (int i = 0; i < 17; i++) {
    float ch = charAt(0.0, float(i)); float w = gW(ch);
    if (c.x >= x0 - 0.04 && c.x < x0 + w + 0.1) d = min(d, glyph(ch, c - vec2(x0, 0.0)));
    x0 += w + 0.055;
  }
  return d;
}
vec3 polka(vec2 p, vec3 a, vec3 b) { vec2 g = fract(p * 4.5) - 0.5; float d = sdShape(3.0, g, 0.2); return mix(a, b, 1.0 - smoothstep(-0.03, 0.03, d)); }
void main() {
#ifdef PM
  float m = PM;
#else
  float m = P0.x;
#endif
  float ar = P0.z; float sec = P0.w; float seed = P3.x;
  vec2 q = vUv * 2.0 - 1.0; vec2 p = vec2(q.x * ar, q.y);
  float aa = 2.0 / max(P3.w * Vp.w, 4.0);          // about one pixel, in p units
  vec4 acc = vec4(0.0); vec3 add = vec3(0.0);
  vec4 pr = P2 * vec4(ar, 1.0, ar, 1.0);            // picture rectangle in p units (x0, y0, x1, y1)
  vec2 pc = vec2(pr.x + pr.z, pr.y + pr.w) * 0.5; vec2 ph = vec2(pr.z - pr.x, pr.w - pr.y) * 0.5;
  if (m < 1.5) {                                                        // 1 open storybook (the picture is its right page)
    float sp = pr.x; float pw = pr.z - pr.x;
    vec2 c = vec2(sp, pc.y); vec2 hb = vec2(pw, ph.y);
    float dc = sdBox(p - c - vec2(0.0, -0.012), hb + vec2(0.07, 0.075), 0.05);
    lay(acc, vec3(0.0), (1.0 - smoothstep(-0.05, 0.14, sdBox(p - c - vec2(0.04, -0.07), hb + vec2(0.07, 0.075), 0.06))) * 0.5);
    vec3 cov = PC0 * (0.78 + 0.22 * fbm(p * 14.0 + seed)) * (0.82 + 0.18 * smoothstep(0.0, -0.05, dc));
    cov = mix(cov, PC2, (1.0 - smoothstep(0.004, 0.01, abs(dc + 0.026))) * 0.9);
    lay(acc, cov, fillA(dc, aa));
    float dp = sdBox(p - c, hb, 0.008);
    float stack = step(0.0, dp) * step(dp, 0.045) * step(abs(p.x - sp), pw - 0.002 + 0.045);
    lay(acc, PC1 * (0.72 + 0.2 * step(0.5, fract(dp * 160.0))), stack * fillA(dc + 0.01, aa));
    float gx = abs(p.x - sp);
    vec3 paper = PC1 * (0.94 + 0.06 * vnoise(p * 45.0));
    paper *= 0.6 + 0.4 * smoothstep(0.0, 0.25 * pw, gx);
    paper *= 1.0 - 0.07 * smoothstep(0.75 * pw, pw, gx) + 0.05 * smoothstep(0.3 * pw, 0.6 * pw, gx);
    if (p.x < sp) {                                                     // left page: soft lines (no real text) and a star doodle
      vec2 lp = vec2((p.x - (sp - pw)) / pw, (p.y - pr.y) / (2.0 * ph.y));
      float row = floor(lp.y * 24.0); float fy = fract(lp.y * 24.0);
      float len = 0.5 + 0.4 * hash(vec2(row, 3.0 + seed));
      float inl = step(0.12, lp.x) * step(lp.x, 0.12 + len * 0.72) * step(0.38, fy) * step(fy, 0.62) * step(0.08, lp.y) * step(lp.y, 0.56);
      paper = mix(paper, PC1 * 0.45, inl * 0.5);
      float ds = sdShape(2.0, p - vec2(sp - pw * 0.5, pr.y + ph.y * 1.5), min(pw, ph.y) * 0.28);
      paper = mix(paper, mix(paper, PC2, 0.35), fillA(ds, aa));
      paper = mix(paper, PC2 * 0.85, 1.0 - smoothstep(0.004, 0.009, abs(ds)));
    }
    lay(acc, paper, fillA(dp, aa));
  } else if (m < 2.5) {                                                 // 2 soft shadow (p2 softness; p0, p1 = page-curl amount, radius)
    float soft = P1.z > 0.0 ? P1.z : 0.05;
    float d = sdBox(p, vec2(ar, 1.0) - 2.0 * soft, soft);
    float a = (1.0 - smoothstep(-soft, soft, d)) * (P1.w > 0.0 ? P1.w : 0.5);
    if (P1.y > 0.0) {
      float xs = (q.x - P2.x) / (P2.z - P2.x) * 2.0 - 1.0; float As = P3.y;
      float cut = 1.0 - P1.x * (2.0 + 3.14159 * P1.y / As) + P1.y / As;      // the edge of the rolling page; its shadow falls beyond it
      a *= 1.0 - smoothstep(cut, cut + 0.4, xs);
    }
    acc = vec4(0.0, 0.0, 0.0, a);
  } else if (m < 3.5) {                                                 // 3 theatre stage: p0 closed, p1 spotlight, p2 valance lift, p3 drapes
    vec2 s = vUv; float cl = clamp(P1.x, 0.0, 1.0); float op = 1.0 - cl; float sa = aa / (2.0 * ar);
    float left = step(s.x, 0.5); float side = left > 0.5 ? s.x : 1.0 - s.x;
    float tie = exp(-pow((s.y - 0.36) / 0.2, 2.0));
    float e = 0.5 * cl + 0.003 + P1.w * op * (0.12 - 0.06 * tie + 0.025 * (1.0 - s.y));
    e += 0.005 * sin(sec * 2.4 + s.y * 5.0 + left * 2.0) * (0.4 + op);
    float inC = 1.0 - smoothstep(e - sa, e + sa, side);
    float f = side / max(e, 0.01);
    float fo = pow(0.5 + 0.5 * cos(f * 6.2832 * (3.0 + 4.0 * cl) + 0.8), 0.85);
    vec3 vel = PC0 * (0.25 + 0.95 * fo) * (0.7 + 0.3 * s.y) + PC0 * pow(fo, 7.0) * 0.4;
    vel *= 0.9 + 0.1 * vnoise(vec2(f * 40.0, s.y * 260.0));
    vel = mix(vel, vel * 1.4 + 0.04, smoothstep(e - 0.025, e, side) * 0.45);
    vel = mix(vel, PC2 * (0.65 + 0.35 * step(0.5, fract(f * 22.0))), step(s.y, 0.04));
    float rope = (1.0 - smoothstep(0.004, 0.009, abs(s.y - 0.36 - 0.025 * sin(f * 3.14159)))) * step(0.2, op) * step(0.25, f);
    vel = mix(vel, PC2 * 1.1, rope);
    vec2 sc = vec2(0.0, -0.05); float sr = 0.48 * min(ar, 1.0) + 0.08;
    float light = P1.y * (1.0 - smoothstep(sr * 0.6, sr * 1.05, length(p - sc)));
    vel = vel * (mix(1.0, 0.55, P1.y) + light * 0.55) + PC1 * light * (0.12 + 0.22 * fo);
    lay(acc, vel, inC);
    float vy = 0.875 + P1.z * 0.22; float fr = fract(s.x * 4.0);
    float yb = vy - 0.045 * sin(fr * 3.14159);
    float inV = 1.0 - smoothstep(-sa, sa, yb - s.y);
    vec3 val = PC0 * 0.85 * (0.55 + 0.45 * sin(fr * 3.14159)) * (0.85 + 0.15 * cos((s.y - yb) * 60.0));
    val = mix(val, PC2, (1.0 - smoothstep(0.008, 0.012, s.y - yb)) * inV);
    val = mix(val, PC2 * 0.8, (1.0 - smoothstep(0.003, 0.005, abs(s.y - vy - 0.06))));
    lay(acc, val * (mix(1.0, 0.7, P1.y)), inV);
    vec2 tq = vec2((fract(s.x * 4.0 + 0.5) - 0.5) / 4.0 * 2.0 * ar, (s.y - (vy - 0.075)) * 2.0);
    float tas = min(length(tq * vec2(1.0, 0.7)) - 0.028, sdSeg(tq, vec2(0.0), vec2(0.0, 0.09)) - 0.008);
    lay(acc, PC2 * (0.8 + 0.3 * smoothstep(0.03, -0.03, tq.x)), fillA(tas, aa));
    add = PC1 * light * 0.22 * (1.0 - acc.a);
  } else if (m < 4.5) {                                                 // 4 foil balloon (p0 shape 0 round 1 heart 2 star), string below
    float R = ar * 0.9; vec2 bc = vec2(0.0, 1.0 - R * 1.13);
    float sw = sin(sec * 1.6 + seed * 2.1) * 0.06;
    vec2 bp = rot2(p - bc, sw); float k = P1.x;
    vec2 kn = bc + rot2(vec2(0.0, -R * (k < 0.5 ? 1.08 : k < 1.5 ? 1.02 : 0.98)), -sw);
    if (p.y < kn.y) {
      float xs = kn.x + sin(p.y * 7.0 + sec * 2.2 + seed) * 0.035 * clamp((kn.y - p.y) * 1.2, 0.0, 1.0);
      lay(acc, PC2 * (0.75 + 0.25 * sin(p.y * 90.0)), fillA(abs(p.x - xs) - 0.006, aa));
    }
    lay(acc, PC0 * 0.7, fillA(sdBox(p - kn - vec2(0.0, -0.02), vec2(0.035, 0.03), 0.015), aa));
    float d = balloonD(bp, k, R);
    float t = clamp(-d / (R * 0.55), 0.0, 1.0); float e = R * 0.012;
    vec2 g = vec2(balloonD(bp + vec2(e, 0.0), k, R) - balloonD(bp - vec2(e, 0.0), k, R), balloonD(bp + vec2(0.0, e), k, R) - balloonD(bp - vec2(0.0, e), k, R));
    g = g / max(length(g), 1e-5);
    g += (vec2(vnoise(bp * 26.0 / R * 0.2 + seed), vnoise(bp * 26.0 / R * 0.2 + 5.0 + seed)) - 0.5) * 0.5 * t;
    vec3 n = normalize(vec3(g * (1.0 - t) * 1.5, 0.3 + t));
    vec3 L = normalize(vec3(-0.45, 0.6, 0.66));
    float dif = max(dot(n, L), 0.0); float spec = pow(max(reflect(-L, n).z, 0.0), 30.0);
    float env = smoothstep(-0.2, 0.8, n.y) * 0.5 + 0.5 * pow(max(dot(n, normalize(vec3(0.6, -0.2, 0.75))), 0.0), 6.0);
    vec3 col = PC0 * (0.25 + 0.7 * dif) + mix(PC0, PC1, 0.5) * env * 0.5 + vec3(1.0) * spec * 1.2;
    col *= 1.0 - 0.3 * exp(-pow((-d - R * 0.07) / (R * 0.025), 2.0));
    lay(acc, col, fillA(d, aa));
  } else if (m < 5.5) {                                                 // 5 newspaper front page (our own masthead, column lines, no real text)
    vec3 paper = PC0 * (0.93 + 0.07 * fbm(p * 26.0 + seed));
    paper *= 1.0 - 0.12 * smoothstep(0.55, 1.0, max(abs(q.x), abs(q.y)));
    vec3 ink = PC1; float mg = 0.07;
    float top = 1.0 - mg; float mb = pr.w + 0.07; float hh = top - mb; float lw = ar - mg;
    float hr = step(abs(p.x), lw);
    float capH = min(hh * 0.5, 2.0 * lw * 0.94 / 12.38);                    // masthead cap height (12.38 = line width in glyph units)
    float base = top - hh * 0.13 - capH - (hh * 0.5 - capH) * 0.5;
    if (p.y > mb - 0.03 && p.y < top + 0.01) {
      float px1 = aa;                                                         // about a pixel
      paper = mix(paper, ink, hr * (1.0 - smoothstep(0.0, px1, abs(p.y - (top - hh * 0.03)) - 0.0035)));     // top rule
      if (p.y > base - 0.02 && p.y < base + capH + 0.02) {
        vec2 gc = vec2((p.x + 12.38 * capH * 0.5) / capH, (p.y - base) / capH);
        float dm = mast(gc) * capH;
        paper = mix(paper, ink, 1.0 - smoothstep(-px1 * 0.7, px1 * 0.7, dm));
      }
      float r1 = base - hh * 0.1; float r2 = mb + hh * 0.02 + 0.006;
      paper = mix(paper, ink, hr * (1.0 - smoothstep(0.0, px1, abs(p.y - r1) - 0.002)));
      float dl = (r1 + r2) * 0.5; float dh = min((r1 - r2) * 0.22, 0.02);         // dateline: small caps-like words left, centre, right
      float ax = abs(p.x); float wx = fract(p.x * 9.0 + 0.3);
      float wordL = step(lw * 0.62, ax) * step(ax, lw - 0.01) * step(0.18, wx);
      float wordC = step(ax, lw * 0.22) * step(0.15, fract(p.x * 11.0));
      float star = 1.0 - smoothstep(-px1, px1, sdShape(2.0, vec2(ax - lw * 0.4, p.y - dl), dh * 1.3));
      paper = mix(paper, ink, (1.0 - smoothstep(dh * 0.5 - px1, dh * 0.5 + px1, abs(p.y - dl))) * (wordL + wordC) * 0.85);
      paper = mix(paper, ink, star * 0.9);
      paper = mix(paper, ink, hr * ((1.0 - smoothstep(0.0, px1, abs(p.y - r2) - 0.004)) + (1.0 - smoothstep(0.0, px1, abs(p.y - (r2 - 0.012)) - 0.0015))));
    }
    vec2 cp = p; float inPic = step(abs(cp.x - pc.x), ph.x + 0.035) * step(abs(cp.y - pc.y), ph.y + 0.035);
    float body = step(p.y, mb - 0.05) * step(-1.0 + mg, p.y) * step(abs(p.x), ar - mg) * (1.0 - inPic);
    float colw = (2.0 * (ar - mg) + 0.04) / 3.0; float ci = floor((p.x + ar - mg) / colw); float cx = fract((p.x + ar - mg) / colw) * colw;
    float lh = 0.034; float rowi = floor((mb - 0.05 - p.y) / lh); float fy = fract((mb - 0.05 - p.y) / lh);
    float head = step(rowi, 1.5) * step(pr.y - 0.1, p.y) * 0.0;
    float len = hash(vec2(rowi, ci + seed)) < 0.14 ? 0.5 : 1.0;
    float wx = cx / 0.05 + hash(vec2(rowi, ci)) * 7.0; float word = step(0.16, fract(wx * 0.37 + hash(vec2(floor(wx * 0.37), rowi + ci * 9.0)) * 0.5)) ;
    float ln = step(cx, (colw - 0.04) * len) * step(0.4, fy) * step(fy, 0.66) * word;
    float big = step(p.y, pr.y - 0.04) * step(pr.y - 0.04 - 2.0 * lh, p.y);
    ln = mix(ln, step(cx, (colw - 0.04) * 0.7) * step(0.25, fy) * step(fy, 0.8) * word, big);
    paper = mix(paper, ink, body * ln * mix(0.5, 0.8, big));
    paper = mix(paper, ink, body * (1.0 - smoothstep(0.0015, 0.003, abs(cx - colw + 0.02))) * step(ci, 1.5) * 0.35);
    paper *= 1.0 - 0.06 * exp(-pow(p.y / 0.012, 2.0)) ; paper += 0.035 * exp(-pow((p.y - 0.02) / 0.015, 2.0));
    paper = mix(paper, paper * vec3(0.97, 0.93, 0.84), smoothstep(0.7, 1.05, max(abs(q.x), abs(q.y))));
    float cap = step(abs(p.y - (pr.y - 0.022)), 0.005) * step(abs(p.x - pc.x), ph.x * 0.6);
    paper = mix(paper, ink, cap * 0.0);
    lay(acc, paper, fillA(sdBox(p, vec2(ar, 1.0) - 0.004, 0.008), aa));
  } else if (m < 6.5) {                                                 // 6 instant-print border
    vec3 w = PC0 * (0.95 + 0.05 * vnoise(p * 70.0 + seed));
    float dpic = sdBox(p - pc, ph, 0.0);
    w *= 1.0 - 0.18 * exp(-max(dpic, 0.0) * 90.0);
    w *= 0.93 + 0.07 * smoothstep(1.0, -0.6, q.x + q.y);
    lay(acc, w, fillA(sdBox(p, vec2(ar, 1.0) - 0.004, 0.025), aa));
  } else if (m < 7.5) {                                                 // 7 wooden table top
    float k = p.x * 2.6 + 9.0; float plank = floor(k); float fx = fract(k);
    vec3 wood = PC0 * (0.82 + 0.3 * hash(vec2(plank, seed + 1.0)));
    float grain = fbm(vec2(p.x * 30.0 + plank * 7.3, p.y * 2.6 + plank));
    wood *= 0.78 + 0.34 * grain;
    wood *= 0.93 + 0.07 * sin((p.y * 5.0 + grain * 5.0 + plank * 1.7) * 3.0);
    wood *= 0.5 + 0.5 * smoothstep(0.0, 0.025, fx) * smoothstep(1.0, 0.975, fx);
    wood *= 0.55 + 0.6 * exp(-dot(p - vec2(-0.15 * ar, 0.35), p - vec2(-0.15 * ar, 0.35)) * 0.55);
    acc = vec4(wood, 1.0);
  } else if (m < 8.5) {                                                 // 8 phone body (the picture is its screen)
    float R = 0.13 * min(1.0, ph.y * 1.6 / max(ph.x, 0.001) > 1.0 ? 1.0 : 1.0);
    float d = sdBox(p, vec2(ar, 1.0) - 0.008, R);
    vec3 body = PC0 * (0.75 + 0.4 * smoothstep(-1.0, 1.0, q.y * 0.6 - q.x * 0.4));
    body = mix(body, PC1, exp(d * 70.0) * 0.75);
    body = mix(body, PC0 * 0.5, exp(d * 22.0) * 0.25 * (1.0 - exp(d * 70.0)));
    lay(acc, body, fillA(d, aa));
    float db = sdBox(p - pc, ph + 0.03, 0.06);
    lay(acc, vec3(0.02, 0.02, 0.03), fillA(db, aa));
    float cy = pr.w + (1.0 - pr.w) * 0.5;
    lay(acc, vec3(0.08, 0.09, 0.12), fillA(sdBox(p - vec2(0.0, cy), vec2(0.07, 0.008), 0.008), aa));
    lay(acc, vec3(0.1, 0.16, 0.3), fillA(length(p - vec2(0.13, cy)) - 0.016, aa));
    add += vec3(0.35, 0.5, 0.8) * fillA(length(p - vec2(0.124, cy + 0.006)) - 0.005, aa) * 0.6;
  } else if (m < 9.5) {                                                 // 9 phone glass over the screen: round corners, camera hole, glare
    float d = sdBox(p, vec2(ar, 1.0), 0.075);
    lay(acc, PC0, smoothstep(-aa, aa, d));
    lay(acc, PC0, fillA(length(p - vec2(0.0, 1.0 - 0.07)) - 0.022, aa));
    float g = exp(-pow((q.x * 0.6 + q.y * 0.8 - (P1.y * 3.2 - 1.6)) / 0.22, 2.0)) + 0.4 * exp(-pow((q.x * 0.6 + q.y * 0.8 - (P1.y * 3.2 - 1.95)) / 0.06, 2.0));
    add += vec3(1.0) * g * P1.x * 0.3 * (1.0 - smoothstep(-aa, aa, d));
  } else if (m < 10.5) {                                                // 10 envelope back (inside, a polka-dot liner)
    vec3 c = polka(p + seed, PC1 * 0.8, PC2) * (0.75 + 0.25 * smoothstep(-1.0, 1.0, q.y));
    lay(acc, c, fillA(sdBox(p, vec2(ar, 1.0) - 0.01, 0.03), aa));
  } else if (m < 11.5) {                                                // 11 envelope front pocket (top edge dips in a V)
    float vy = 1.0 - 0.42 * (1.0 - abs(p.x) / ar);
    float d = max(sdBox(p, vec2(ar, 1.0) - 0.01, 0.03), (p.y - vy) * 0.9);
    vec3 c = PC0 * (0.95 + 0.05 * fbm(p * 30.0));
    vec2 o = vec2(0.0, -0.05);
    float bl = (p.y - o.y) - (abs(p.x) / ar) * (-1.0 - o.y) * -1.0;
    float lower = step(p.y, o.y + (abs(p.x) / ar) * (1.0 + o.y) * -1.0 + 0.0);
    float tri = step(p.y - (-1.0), (1.0 - abs(p.x) / ar) * 0.95);
    c *= mix(0.9, 1.06, tri);
    float crease = 1.0 - smoothstep(0.0, 0.012, abs(p.y + 1.0 - (1.0 - abs(p.x) / ar) * 0.95));
    c *= 1.0 - 0.18 * crease;
    lay(acc, c, fillA(d, aa));
  } else if (m < 12.5) {                                                // 12 envelope flap (tip down); p1 >= 0.5 shows the inside
    float w = ar * (q.y + 0.25) / 1.25;                                  // tip at q.y = -0.25, base along the top edge
    float d = max((abs(p.x) - w) / sqrt(1.0 + ar * ar / 1.5625), -0.25 - q.y);
    d = max(d, sdBox(p, vec2(ar, 1.0) - 0.01, 0.02));
    vec3 c;
    if (P1.y < 0.5) {
      c = PC0 * (0.9 + 0.1 * smoothstep(-1.0, 1.0, q.y)) * (0.95 + 0.05 * fbm(p * 30.0));
      c *= 1.0 - 0.25 * exp(d * 40.0);
      c *= 1.0 - 0.18 * (1.0 - smoothstep(0.0, 0.05, -d));                    // crisp folded edge
      vec2 wp = p - vec2(0.0, -0.18); float wa = atan(wp.y, wp.x);
      float wd = length(wp) - 0.2 - 0.016 * sin(wa * 7.0 + seed) - 0.01 * sin(wa * 13.0);
      vec3 wax = PC2 * (0.7 + 0.35 * smoothstep(0.15, -0.15, wp.x + wp.y));
      c = mix(c, c * 0.6, fillA(wd - 0.025, 0.03) * 0.6);
      c = mix(c, wax, fillA(wd, aa));
      float rim = length(wp) - 0.145;
      c = mix(c, wax * 0.78, fillA(abs(rim) - 0.012, aa) * fillA(wd, aa));
      float hd = sdShape(3.0, wp - vec2(0.0, -0.01), 0.085);
      c = mix(c, wax * 0.72, fillA(hd, aa)); c = mix(c, wax * 1.15, fillA(abs(hd + 0.008) - 0.006, aa) * 0.8);
      c = mix(c, vec3(1.0), exp(-dot(wp - vec2(-0.08, 0.09), wp - vec2(-0.08, 0.09)) * 260.0) * 0.55 * fillA(wd, aa));
    } else c = polka(p + seed, PC1 * 0.8, PC2 * 0.9) * 0.9;
    lay(acc, c, fillA(d, aa));
  } else if (m < 13.5) {                                                // 13 night sky; a rocket flies and its exhaust trail opens onto the picture
    float tc = P1.x;
    float dm = 9.0; float tm = 0.0;
    // x(t) is linear in t, so a segment can only be nearer than dm if its x range comes within dm of p.x. Beyond
    // `far` the exact distance no longer changes the picture (fully outside the trail and the puff ring).
    float sx = (2.0 * ar + 0.8) * tc / 28.0;                                // x step per segment (> 0)
    float far = (0.03 + 0.55 * tc + P1.y * 3.0) * 1.2 + 0.1 + 0.04 * tc;
    float i0 = clamp(floor((p.x + ar + 0.4) / max(sx, 1e-6)), 0.0, 27.0);  // the segment under p.x
    vec2 A0 = rocketPath(tc * i0 / 28.0, ar);
    vec2 Bf = A0; vec2 Ab = A0;                                            // forward / backward walking ends
    for (int k = 0; k < 28; k++) {
      float fk = float(k);
      float fi = i0 + fk; float bi = i0 - fk - 1.0;
      float lim = min(dm, far);
      bool fw = fi <= 27.0 && (fk * sx - sx) <= lim;                          // x distance of segment fi is at least (k - 1) * sx
      bool bw = bi >= 0.0 && (fk * sx) <= lim;
      if (!fw && !bw) break;
      if (fw) {
        float a0 = tc * fi / 28.0; float a1 = tc * (fi + 1.0) / 28.0;
        vec2 A = Bf; vec2 B = rocketPath(a1, ar); Bf = B;
        vec2 pa = p - A; vec2 ba = B - A; float h = clamp(dot(pa, ba) / max(dot(ba, ba), 1e-6), 0.0, 1.0);
        float dd = length(pa - ba * h); if (dd < dm) { dm = dd; tm = mix(a0, a1, h); }
      }
      if (bw) {
        float a0 = tc * bi / 28.0; float a1 = tc * (bi + 1.0) / 28.0;
        vec2 B = Ab; vec2 A = rocketPath(a0, ar); Ab = A;
        vec2 pa = p - A; vec2 ba = B - A; float h = clamp(dot(pa, ba) / max(dot(ba, ba), 1e-6), 0.0, 1.0);
        float dd = length(pa - ba * h); if (dd < dm) { dm = dd; tm = mix(a0, a1, h); }
      }
    }
    float age = max(tc - tm, 0.0);
    // far outside the trail and its puff ring the noisy radius cannot matter (fbm < 1): skip both noises there (same pixels)
    float rb = abs(0.03 + 0.55 * age + P1.y * 3.0) * 1.2 * smoothstep(0.0, 0.04, age + 0.015) + 0.002;
    bool outside = dm >= rb + 0.015 && dm - rb - 0.01 >= 0.05 + 0.04 * age;
    float inT = 1.0; float r = 0.0;
    if (!outside) {
      r = (0.03 + 0.55 * age + P1.y * 3.0) * (0.8 + 0.4 * fbm(p * 4.0 + vec2(sec * 0.4, 0.0) + seed));
      r *= smoothstep(0.0, 0.04, age + 0.015);
      inT = smoothstep(r - 0.015, r + 0.015, dm);
    }
    if (inT > 0.0) {                                                      // the sky only shows outside the open trail
      vec3 sky = mix(PC1, PC0, smoothstep(-1.0, 1.0, p.y));
      vec2 sg = floor(p * 14.0); float sh = hash(sg + seed);
      if (sh >= 0.88) {
        float tw = 0.6 + 0.4 * sin(sec * 5.0 + sh * 30.0);
        sky += vec3(1.0, 0.97, 0.85) * (1.0 - smoothstep(0.0, 0.03, length(fract(p * 14.0) - 0.5) - 0.02)) * tw;
      }
      if (p.y < 0.8) sky += PC2 * 0.18 * fbm(p * 1.5 + 3.0) * (1.0 - smoothstep(-0.5, 0.8, p.y));
      lay(acc, sky, inT);
    }
    if (!outside) {
      float ring = (1.0 - smoothstep(0.0, 0.05 + 0.04 * age, abs(dm - r - 0.01))) * step(0.001, tc) * (1.0 - smoothstep(1.5, 3.0, P1.y * 3.0 + age));
      if (ring > 0.0) {
        float puff = (1.0 - smoothstep(0.0, 0.05 + 0.04 * age, abs(dm - r - 0.01))) * (0.55 + 0.45 * vnoise(p * 18.0 + seed)) * step(0.001, tc) * (1.0 - smoothstep(1.5, 3.0, P1.y * 3.0 + age));
        lay(acc, vec3(1.0, 0.98, 0.95), clamp(puff, 0.0, 1.0) * 0.95);
      }
    }
    if (tc > 0.0 && tc < 1.3) {
      vec2 R0 = rocketPath(tc, ar); vec2 dir = normalize(rocketPath(tc + 0.01, ar) - R0);
      vec2 lp = vec2(dot(p - R0, dir), dot(p - R0, vec2(-dir.y, dir.x))) / 0.9;
      float fl = 0.09 + 0.03 * sin(sec * 40.0) + 0.02 * vnoise(vec2(sec * 20.0, 0.0));
      float flame = length((lp - vec2(-0.13 - fl * 0.5, 0.0)) / vec2(fl, 0.035)) - 1.0;
      lay(acc, mix(vec3(1.0, 0.45, 0.1), vec3(1.0, 0.95, 0.5), smoothstep(0.0, -0.8, flame)), fillA(flame * 0.03, aa));
      float fin = max(abs(lp.y) - 0.09 + (lp.x + 0.11) * 0.9, max(-lp.x - 0.13, lp.x + 0.02));
      lay(acc, PC2 * 0.9, fillA(fin, aa));
      float bd = length(lp / vec2(0.15, 0.055)) - 1.0; bd = max(bd, -0.0); bd = (length(lp / vec2(0.15, 0.055)) - 1.0) * 0.05;
      vec3 bc = mix(vec3(0.96, 0.97, 1.0), vec3(0.7, 0.74, 0.85), smoothstep(-0.03, 0.06, -lp.y));
      bc = mix(bc, PC2, step(0.085, lp.x));
      lay(acc, bc, fillA(bd, aa));
      float wd = length(lp - vec2(0.02, 0.0)) - 0.024;
      lay(acc, vec3(0.35, 0.75, 1.0), fillA(wd, aa));
      lay(acc, vec3(0.2, 0.25, 0.4), fillA(abs(wd) - 0.006, aa));
      add += vec3(1.0, 0.6, 0.2) * exp(-dot(lp + vec2(0.2, 0.0), lp + vec2(0.2, 0.0)) * 60.0) * 0.5;
    }
  } else if (m < 14.5) {                                                // 14 furry cat paw (arm comes in from the right, palm to the viewer)
    vec2 c = vec2(-ar + 0.95, 0.0);
    float d = pawD(p, ar);
    if (d < 0.2) {
      vec2 rc = p - c; float an = atan(rc.y, rc.x);
      float edgeN = (vnoise(vec2(an * 9.0, seed)) - 0.5) * 0.05 + (vnoise(p * 34.0 + seed) - 0.5) * 0.045 + (vnoise(p * 70.0) - 0.5) * 0.02;
      float dt = d + edgeN;
      vec2 dir = p.x > c.x + 0.35 ? vec2(1.0, 0.0) : normalize(rc + vec2(1e-4));
      vec2 lp = vec2(dot(p, dir), dot(p, vec2(-dir.y, dir.x)));
      float strand = vnoise(vec2(lp.x * 7.0, lp.y * 75.0) + seed) * 0.6 + vnoise(vec2(lp.x * 14.0, lp.y * 150.0)) * 0.4;
      vec3 fur = mix(PC1, PC0, smoothstep(-0.9, 0.6, p.y + 0.15 * sin(p.x * 2.0)));
      float stripe = smoothstep(0.25, 0.75, sin(p.x * 6.5 + 1.2 * sin(p.y * 2.5) + 0.8)) * smoothstep(c.x + 0.55, c.x + 0.95, p.x);
      fur = mix(fur, PC1 * 0.78, stripe * 0.75);
      fur *= 0.8 + 0.32 * strand;
      fur *= 0.72 + 0.28 * smoothstep(0.0, -0.22, dt);                  // soft fur falloff (rounded volume)
      fur += vec3(1.0, 0.92, 0.8) * 0.16 * smoothstep(0.35, 0.95, -dot(normalize(rc + vec2(1e-4)), vec2(0.6, -0.8))) * smoothstep(-0.25, 0.0, dt) * step(p.x, c.x + 0.5);
      for (int i = 0; i < 3; i++) {                                     // creases between the toes
        float a3 = radians(148.0 + 32.0 * float(i)); vec2 g = c + 0.8 * vec2(cos(a3), sin(a3));
        float cr = sdSeg(p, c + 0.5 * vec2(cos(a3), sin(a3)), g + 0.15 * vec2(cos(a3), sin(a3)));
        fur *= 1.0 - 0.32 * (1.0 - smoothstep(0.0, 0.045, cr));
      }
      lay(acc, vec3(0.0), fillA(d - 0.03, 0.07) * 0.22);              // contact shadow
      lay(acc, fur, fillA(dt, aa * 1.5));
      vec2 pq = p - c - vec2(0.1, -0.02);                               // palm pad: soft three-lobed bean
      float pd = min(length((pq - vec2(0.0, 0.07)) / vec2(0.3, 0.24)) - 1.0, min(length((pq - vec2(0.13, -0.12)) / vec2(0.2, 0.18)) - 1.0, length((pq - vec2(-0.13, -0.12)) / vec2(0.2, 0.18)) - 1.0));
      pd = pd * 0.2;
      vec3 padc = PC2 * (0.82 + 0.25 * smoothstep(0.1, -0.15, pq.x + pq.y)) * (0.88 + 0.12 * vnoise(p * 60.0));
      lay(acc, PC2 * 0.62, fillA(pd - 0.012, aa));
      lay(acc, padc, fillA(pd, aa));
      add += vec3(1.0) * 0.35 * exp(-dot(pq - vec2(-0.1, 0.13), pq - vec2(-0.1, 0.13)) * 60.0) * fillA(pd, aa);
      for (int i = 0; i < 4; i++) {                                     // toe beans with a glossy highlight
        float a2 = radians(132.0 + 32.0 * float(i)); vec2 tcn = c + 0.7 * vec2(cos(a2), sin(a2));
        vec2 bq = rot2(p - tcn, -a2);
        float bean = (length(bq / vec2(0.14, 0.115)) - 1.0) * 0.11;
        lay(acc, PC2 * 0.62, fillA(bean - 0.01, aa));
        lay(acc, PC2 * (0.85 + 0.2 * smoothstep(0.08, -0.1, bq.y + bq.x * 0.3)), fillA(bean, aa));
        add += vec3(1.0) * 0.45 * exp(-dot(p - tcn - vec2(-0.04, 0.045), p - tcn - vec2(-0.04, 0.045)) * 700.0) * fillA(bean, aa);
      }
    }
  } else if (m < 15.5) {                                                // 15 retro game screen: p0 0 READY? 1 GO!, p1 text on, p2 pixel dissolve, p3 flash
    float rows = 26.0; float px = 2.0 / rows;
    vec3 bg = PC0 * (0.75 + 0.35 * smoothstep(-1.0, 1.0, p.y));
    vec2 sg = floor((p + vec2(0.0, sec * 0.25)) / (px * 0.5)); float sh = hash(sg + seed);
    bg = mix(bg, vec3(0.9, 0.95, 1.0), step(0.985, sh) * (0.5 + 0.5 * step(0.5, fract(sec * 3.0 + sh * 7.0))));
    float sid = P1.x < 0.5 ? 1.0 : 2.0; float n = sid < 1.5 ? 6.0 : 3.0;
    float cs = min(2.0 * ar * 0.8 / (n * 6.0 - 1.0), sid < 1.5 ? 0.075 : 0.12);
    vec2 to = vec2(-(n * 6.0 - 1.0) * cs * 0.5, 0.12 + 3.5 * cs);
    float tsh = txt(vec2(p.x - to.x - cs * 0.6, to.y - p.y - cs * 0.6) / cs, sid);
    float tt = txt(vec2(p.x - to.x, to.y - p.y) / cs, sid);
    bg = mix(bg, PC2, tsh * P1.y); bg = mix(bg, PC1 * (0.85 + 0.15 * step(0.5, fract((to.y - p.y) / cs * 0.5))), tt * P1.y);
    float hs = min(0.035, ar * 0.06);
    float hh = txt(vec2(p.x + ar - 0.06, 1.0 - 0.06 - p.y) / hs, 3.0);
    bg = mix(bg, vec3(1.0, 0.3, 0.45), hh);
    float arw = txt(vec2(p.x + 2.5 * hs, -0.42 - p.y) / hs, 1.0) * 0.0;
    float blk = step(0.5, fract(sec * 2.0));
    float bar = step(abs(p.y + 0.45), 0.018) * step(abs(p.x), 0.25 * ar) * blk;
    bg = mix(bg, PC1, bar * 0.8);
    bg *= 0.82 + 0.18 * step(0.5, fract(vUv.y * Vp.w * P3.w * 0.25));
    bg *= 1.0 - 0.35 * smoothstep(0.6, 1.4, length(q * vec2(0.9, 1.0)));
    bg = mix(bg, vec3(1.0), clamp(P1.w, 0.0, 1.0));
    vec2 bgc = floor(vec2(p.x + ar, p.y + 1.0) / (2.0 / 14.0)); float hb = hash(bgc + 3.1 + seed);
    float keep = step(P1.z, hb);
    vec3 col = mix(bg, PC1, step(hb, P1.z + 0.08) * step(0.001, P1.z));
    lay(acc, col, keep);
  } else if (m < 16.5) {                                                // 16 magic doorway: p0 opening, p1 light
    float wd = min(0.3, ar * 0.42); float yb = -0.72; float yt = 0.22;
    float dd = doorD(p, wd, yb, yt);
    vec3 wall = mix(PC0 * 0.55, PC0, smoothstep(-1.0, 1.0, p.y));
    vec2 sg = floor(p * 12.0); float sh = hash(sg + seed);
    wall += vec3(1.0, 0.95, 0.8) * step(0.9, sh) * (1.0 - smoothstep(0.0, 0.03, length(fract(p * 12.0) - 0.5) - 0.015)) * (0.6 + 0.4 * sin(sec * 4.0 + sh * 40.0));
    float floorY = yb; float fl = step(p.y, floorY);
    wall = mix(wall, PC0 * 0.35 * (0.8 + 0.2 * smoothstep(-1.0, floorY, p.y)), fl);
    float o = clamp(P1.x, 0.0, 1.0); float Lt = P1.y;
    float spill = fl * step(abs(p.x), wd * o * (1.0 + (floorY - p.y) * 1.6)) * smoothstep(-1.2, floorY, p.y);
    wall += PC2 * spill * 0.5 * Lt;
    wall += PC2 * Lt * 0.45 * exp(-max(dd, 0.0) * 4.0) * (0.3 + 0.7 * o);
    float an = atan(p.y - (yb + yt) * 0.5, p.x);
    wall += PC2 * Lt * o * 0.25 * pow(0.5 + 0.5 * sin(an * 9.0 + sec * 1.5), 4.0) * exp(-max(dd, 0.0) * 1.5) * step(0.0, dd);
    float fr = smoothstep(-aa, aa, dd) * (1.0 - smoothstep(0.06 - aa, 0.06 + aa, dd));
    vec3 frc = mix(vec3(0.85, 0.7, 0.35), vec3(1.0, 0.88, 0.5), 0.5 + 0.5 * sin(an * 20.0)) * (0.8 + 0.2 * smoothstep(0.06, 0.0, dd));
    lay(acc, wall, smoothstep(-aa, aa, dd));
    lay(acc, frc, fr);
    float inD = 1.0 - smoothstep(-aa, aa, dd);
    float th = o * 1.35; float lw = wd * cos(th);
    float ax = abs(p.x); float fx = (wd - ax) / max(lw, 1e-4);
    float leaf = inD * step(fx, 1.0) * step(0.0, fx) * step(0.002, lw);
    float grow = 1.0 + 0.25 * sin(th) * fx;
    float yy = (p.y - (yb + yt) * 0.5) / grow + (yb + yt) * 0.5;
    leaf *= 1.0 - step(0.0, doorD(vec2(p.x, yy), wd, yb, yt));
    vec3 wood = PC1 * (0.8 + 0.25 * fbm(vec2(fx * 4.0, yy * 9.0) + seed)) * (0.55 + 0.45 * cos(th));
    wood *= 0.75 + 0.25 * smoothstep(0.0, 0.04, abs(fract(fx * 3.0) - 0.5));
    float st = sdShape(2.0, vec2(ax - wd + lw, yy - 0.0) * vec2(1.0, 1.0) + vec2(-0.0, 0.0), 0.09);
    st = sdShape(2.0, vec2(wd - ax - lw, yy), 0.09) ;
    wood = mix(wood, vec3(1.0, 0.85, 0.35), fillA(sdShape(2.0, vec2(p.x < 0.0 ? lw - (wd - ax) : (wd - ax) - lw, yy - 0.0) * vec2(1.0, 1.0), 0.09), aa) * step(o, 0.5) * 0.0);
    wood = mix(wood, vec3(1.0, 0.85, 0.35), fillA(length(vec2(fx - 0.85, (yy + 0.2) * 3.0)) - 0.12, aa * 4.0) * 0.9);
    lay(acc, wood, leaf);
    float crack = inD * (1.0 - leaf) * (1.0 - smoothstep(0.0, 0.12, o));
    add += PC2 * Lt * (inD * (1.0 - leaf)) * (0.1 + 0.5 * exp(dd * 7.0)) * (0.6 + 0.4 * (1.0 - o)) + PC2 * crack * 0.8;
  } else if (m > 17.5 && m < 18.5) {                                    // 18 glass cracks (spiderweb from the impact point): p0 growth, p1 glint sweep, p2/p3 impact (q units)
    vec2 ic = vec2(P1.z * ar, P1.w); vec2 d = p - ic; float r = length(d); float an = atan(d.y, d.x);
    float g = clamp(P1.x, 0.0, 1.0); float Rm = g * (ar + 1.2);
    float NR = 13.0; float sec2 = 6.2831853 / NR; float k0 = floor((an + 3.14159265) / sec2);
    float dc = 9.0; float lit = 0.0;
    vec2 e0 = vec2(0.0); vec2 e1 = vec2(0.0);
    for (int j = 0; j < 2; j++) {                                          // the two nearest radial cracks (jagged)
      float kk = k0 + float(j); float kh = mod(kk, NR);
      float th = -3.14159265 + kk * sec2 + (hash(vec2(kh, seed)) - 0.5) * sec2 * 0.7;
      float wob = 0.01 * sin(r * 7.0 + kh * 2.3) + 0.005 * sin(r * 23.0 + kh);
      vec2 dir = vec2(cos(th + wob / max(r, 0.15)), sin(th + wob / max(r, 0.15)));
      float len = Rm * (0.55 + 0.45 * hash(vec2(seed, kh + 7.0)));
      float t = clamp(dot(d, dir), 0.0, len);
      dc = min(dc, length(d - dir * t) + 0.0015 * step(len, dot(d, dir)) * 9.0);
      if (j == 0) e0 = dir; else e1 = dir;
    }
    for (int i = 0; i < 5; i++) {                                          // spiderweb rings: chords between the two radial cracks
      float fi = float(i); float rr = 0.09 + 0.17 * fi * (1.0 + 0.35 * fi) + 0.03 * hash(vec2(k0, fi + seed));
      float on = step(0.28, hash(vec2(mod(k0, NR) * 3.1, fi + 11.0))) * step(rr, Rm * 0.92);
      dc = min(dc, mix(9.0, sdSeg(d, e0 * rr, e1 * rr * (0.94 + 0.12 * hash(vec2(fi, k0)))), on));
    }
    float w = 0.0022 + 0.0045 * exp(-r * 2.5);
    float core = 1.0 - smoothstep(w - aa, w + aa, dc);
    float halo = exp(-dc * dc / (w * w * 18.0)) * 0.6;
    float side = sign(dot(d, vec2(-0.6, 0.8)) + 1e-4);
    float sweep = exp(-pow((dot(p, vec2(0.8, 0.6)) - (P1.y * 4.0 - 2.0)) / 0.35, 2.0));
    vec3 ice = vec3(0.86, 0.95, 1.0);
    float frost = (1.0 - smoothstep(0.02, 0.09 * g + 0.02, r)) * (0.55 + 0.45 * vnoise(d * 160.0));
    acc = vec4(0.0);
    lay(acc, vec3(0.02, 0.05, 0.1), (1.0 - smoothstep(0.0, w * 3.0, abs(dc - w * 2.2))) * 0.35 * step(r, Rm));   // refraction shadow beside each crack
    lay(acc, ice, clamp(halo * 0.5 + frost * 0.85, 0.0, 1.0));
    lay(acc, vec3(1.0), core);
    add += ice * (core * 0.6 + halo * 0.4) * sweep * 1.4;
    add += vec3(1.0) * exp(-r * r * 220.0) * g * 0.8;
  } else if (m > 18.5 && m < 19.5) {                                    // 19 cube face (p2 = 0) or edge bevel over the picture (p2 = 1): p0 light, p1 seam glint, p3 seam side (-1 left, 1 right)
    float ex = ar - abs(p.x); float ey = 1.0 - abs(p.y); float e = min(ex, ey);
    float seamD = P1.w < 0.0 ? p.x + ar : ar - p.x;
    if (P1.z < 0.5) {
      vec3 c = mix(PC0 * 0.75, PC0 * 1.15, smoothstep(-1.0, 1.0, p.y * 0.7 + q.x * 0.3));
      c *= 0.94 + 0.06 * vnoise(vec2(p.x * 3.0, p.y * 180.0) + seed);                    // brushed finish
      float ins = sdBox(p, vec2(ar, 1.0) - 0.11, 0.06);
      c = mix(c, PC1 * 0.9, (1.0 - smoothstep(0.0, aa * 1.5, abs(ins) - 0.008)) * 0.85);      // gold inlay frame
      vec2 sp2 = p / 0.3; float star = sdShape(2.0, sp2, 0.9) * 0.3;
      c = mix(c, PC1 * 0.95, (1.0 - smoothstep(-aa, aa, star)) * 0.9);
      c = mix(c, PC2, (1.0 - smoothstep(0.0, 0.06, e)) * 0.35);
      c *= clamp(P1.x, 0.0, 1.5);
      c += PC1 * P1.y * 0.9 * exp(-seamD * 28.0);
      acc = vec4(c, 1.0);
    } else {
      float a = (1.0 - smoothstep(0.0, 0.035, e)) * 0.28;
      lay(acc, vec3(0.0), a);
      float sh = (1.0 - smoothstep(0.0, 0.012 + aa, seamD)) * (0.35 + 0.65 * P1.y);
      lay(acc, vec3(1.0, 0.95, 0.82), sh);
      add += vec3(1.0, 0.92, 0.75) * P1.y * 0.55 * exp(-seamD * 22.0);
    }
  } else {                                                              // 17 soft studio backdrop with drifting bokeh lights
    vec3 c = mix(PC1, PC0, smoothstep(0.0, 1.4, length(q * vec2(1.0, 0.85))));
    for (int i = 0; i < 8; i++) {
      float fi = float(i);
      vec2 bc = vec2((hash(vec2(fi, seed)) * 2.0 - 1.0) * ar, hash(vec2(seed, fi + 3.0)) * 2.0 - 1.0) + vec2(sin(sec * 0.5 + fi), cos(sec * 0.4 + fi * 1.3)) * 0.04;
      float br = 0.07 + 0.12 * hash(vec2(fi * 1.7, seed + 9.0));
      c += PC2 * 0.14 * (1.0 - smoothstep(br * 0.7, br, length(p - bc)));
    }
    acc = vec4(c, 1.0);
  }
  float al = clamp(P0.y, 0.0, 1.0);
  gl_FragColor = vec4(acc.rgb * P3.z * al + add * al, acc.a * al);
}
