// Emmavengers Studio effect renderer (renderer 4). ONE source for the app (preview + export) and the catalog tools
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
uniform vec4 D5;   // mask size, bloom, -, -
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
  if (abs(D0.x) > 0.0001) { float k = 1.0 - smoothstep(0.0, 0.75, r); float a = D0.x * k * k; float cs = cos(a); float sn = sin(a); c = vec2(c.x * cs - c.y * sn, c.x * sn + c.y * cs); }
  if (abs(D0.z) > 0.0001) { float rr = length(c); if (rr > 0.0) c *= pow(clamp(rr / 0.75, 0.0001, 4.0), D0.z * 0.9); }
  if (D0.y > 0.0001) { float rr = length(c); c += (rr > 0.0 ? c / rr : vec2(0.0)) * sin(rr * 42.0 - D3.w * 9.0) * D0.y * 0.025 * (1.0 - smoothstep(0.2, 0.9, rr)); }
  uv = c / vec2(as, 1.0) + 0.5;
  if (D0.w > 0.0001) uv.x += sin(uv.y * 13.0 + D3.w * 7.0) * D0.w * 0.035;
  if (D1.y > 0.0001) {
    float st = floor(D3.w * 18.0);
    float band = floor(uv.y * 22.0);
    float n = hash(vec2(band, st) + D4.y);
    if (n < D1.y * 0.65) uv.x += (hash(vec2(band * 1.7, st + 3.0)) - 0.5) * 0.28 * D1.y;
    float blk = hash(floor(uv * vec2(7.0, 11.0)) + st * 1.31);
    if (blk < D1.y * 0.18) uv += (vec2(hash(vec2(st, blk)), hash(vec2(blk, st))) - 0.5) * 0.12 * D1.y;
  }
  return uv;
}
vec4 look(vec2 uv) {
  float zb = D1.x; float b = D3.z * 0.025;
  vec4 c;
  if (zb > 0.0001 || b > 0.0001) {
    c = vec4(0.0);
    for (int k = 0; k < 9; k++) {
      float f = float(k) / 8.0; float ang = float(k) * 2.39996;
      c += tap(uv + (vec2(0.5) - uv) * zb * 0.22 * f + b * f * vec2(cos(ang), sin(ang)));
    }
    c /= 9.0;
  } else c = tap(uv);
  float g = D3.y * 0.02 + D1.y * 0.012;
  if (g > 0.00001) { vec4 a = tap(uv + vec2(g, 0.0)); vec4 bb = tap(uv - vec2(g, 0.0)); c.r = a.r; c.b = bb.b; c.a = max(c.a, max(a.a, bb.a)); }
  return c;
}
void main() {
  vec2 uv;
  float back = 0.0;
  vec2 sp = (gl_FragCoord.xy - Vp.xy) / Vp.zw;   // 0..1 over the frame, y up
#ifdef CURL
  vec3 s = Hi * vec3(vN, 1.0);
  if (s.z <= 0.0) { gl_FragColor = vec4(0.0); return; }
  vec2 o = s.xy / s.z; float as = D4.x; vec2 q = vec2(o.x * as, o.y);
  vec2 n = CU.xy; float R = CU.z; float d = dot(q, n) - CU.w;
  vec2 src = vec2(99.0); float PI = 3.14159265;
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
    else src = vec2(q.x / as, q.y) * 0.5 + 0.5;
  }
  uv = src;
#else
  uv = vUv;
#endif
  vec2 du = distort(uv);
  vec4 c = look(du);
  if (c.a <= 0.0) { gl_FragColor = vec4(0.0); return; }
  vec3 col = c.rgb;
  float a = c.a * clamp(D3.x, 0.0, 1.0);
  if (D1.w > 0.0001) {                                                         // noise dissolve with glowing edges
    float nn = fbm(uv * vec2(D4.x, 1.0) * 5.0 + D4.y);
    float th = D1.w * 1.12 - 0.06;
    if (nn < th) { gl_FragColor = vec4(0.0); return; }
    float e = 1.0 - smoothstep(0.0, 0.07, nn - th);
    col = mix(col, C2 * 1.4, e * step(0.001, D1.w));
  }
  if (D5.y > 0.0001) { vec3 hi = max(col - 0.55, 0.0); col += hi * hi * 3.0 * D5.y + col * 0.25 * D5.y; }   // bloom
  if (D2.y > 0.0001) col = mix(col, col * C0 * 1.5 + C0 * 0.15, D2.y);
  if (D2.z > 0.0001) col = mix(col, vec3(dot(col, vec3(0.299, 0.587, 0.114))), D2.z);
  if (D2.x > -0.9) { float dd = dot(uv - 0.5, vec2(0.894, 0.447)) - (D2.x - 0.5) * 1.5; col += C1 * exp(-dd * dd / 0.0035) * 0.9; }
  if (D1.z > 0.0001) col *= 1.0 - D1.z * 0.45 * step(0.5, fract(sp.y * 180.0));
  col *= D4.z;
  if (back > 0.0) col = mix(col, vec3(0.93, 0.92, 0.9), 0.55) * back;
  col += (1.0 - col) * clamp(D2.w, 0.0, 1.0);
  if (D4.w > -0.5) {                                                           // shape mask (screen space)
    vec2 p = (sp - 0.5) * 2.0 * vec2(D4.x, 1.0);
    float dm = sdShape(D4.w, p, D5.x);
    a *= 1.0 - smoothstep(-0.006, 0.006, dm);
  }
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
  float m = O0.x; float amt = O0.y; float as = O0.z; vec2 s = vS; vec2 p = (s - 0.5) * vec2(as, 1.0) * 2.0;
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
