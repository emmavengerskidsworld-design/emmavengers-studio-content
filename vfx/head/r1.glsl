precision highp float;
#define round(x) floor((x) + .5)
#define tanh(x) ((exp(2.*(x)) - 1.) / (exp(2.*(x)) + 1.))
 varying vec2 v;  uniform sampler2D T; uniform vec2 R; uniform float t, A, D, S;
#define PI 3.14159265
vec2 ASP; vec4 src(vec2 u){ return texture2D(T, u); }
float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float hash1(float n){ return fract(sin(n * 12.9898 + 4.1) * 43758.5453); }
vec2 hash2(vec2 p){ float n = hash(p); return vec2(n, hash(p + n * 17.17 + 3.1)); }
float noise(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }
float fbm(vec2 p){ float s = 0., a = .5; for (int i = 0; i < 4; i++){ s += a * noise(p); p = p * 2.03 + 7.1; a *= .5; } return s; }
vec3 hsv(vec3 c){ vec3 p = abs(fract(c.xxx + vec3(0., 2. / 3., 1. / 3.)) * 6. - 3.); return c.z * mix(vec3(1.), clamp(p - 1., 0., 1.), c.y); }
float lum(vec3 c){ return dot(c, vec3(.299, .587, .114)); }
vec3 unpm(vec4 c){ return c.a > 1e-5 ? c.rgb / c.a : vec3(0.); }
vec4 over(vec4 c, vec3 col, float a){ a = clamp(a, 0., 1.); return c * (1. - a) + vec4(col * a, a); }   // premultiplied "over"
vec4 addl(vec4 c, vec3 col){ vec3 r = c.rgb + col; float a = max(c.a, clamp(max(col.r, max(col.g, col.b)), 0., 1.)); return vec4(min(r, vec3(a)), a); }
mat2 rot(float a){ float c = cos(a), s = sin(a); return mat2(c, -s, s, c); }
vec4 blurD(vec2 u, float r){ vec4 s = vec4(0.); vec2 k = r / ASP; for (int i = 0; i < 32; i++){ float fi = float(i) + .5, a = fi * 2.39996; s += src(u + vec2(cos(a), sin(a)) * sqrt(fi / 32.) * k); } return s / 32.; }
vec2 KAL(vec2 u, float n){ vec2 p = (u - .5) * ASP; float r = length(p), a = atan(p.y, p.x), s = 2. * PI / n; a = mod(a, s); a = abs(a - s * .5); return clamp(vec2(cos(a), sin(a)) * r / ASP + .5, 0., 1.); }
vec4 blurDir(vec2 u, vec2 d){ vec4 s = vec4(0.); for (int i = 0; i < 24; i++){ s += src(u + d * (float(i) / 23. - .5)); } return s / 24.; }
float glint(vec2 d, float s){ d /= s; float c = exp(-dot(d, d) * 30.); float r = exp(-abs(d.x) * 40.) * exp(-abs(d.y) * 3.) + exp(-abs(d.y) * 40.) * exp(-abs(d.x) * 3.); return c + .8 * r; }
float sdHeart(vec2 p){ p.x = abs(p.x); if (p.y + p.x > 1.) return sqrt(dot(p - vec2(.25, .75), p - vec2(.25, .75))) - sqrt(2.) / 4.;
  vec2 a = p - vec2(0., 1.), b = p - .5 * max(p.x + p.y, 0.); return sqrt(min(dot(a, a), dot(b, b))) * sign(p.x - p.y); }
float sdStar(vec2 p, float r, float rf){ const vec2 k1 = vec2(.809016994375, -.587785252292); const vec2 k2 = vec2(-k1.x, k1.y);
  p.x = abs(p.x); p -= 2. * max(dot(k1, p), 0.) * k1; p -= 2. * max(dot(k2, p), 0.) * k2; p.x = abs(p.x); p.y -= r;
  vec2 ba = rf * vec2(-k1.y, k1.x) - vec2(0, 1); float h = clamp(dot(p, ba) / dot(ba, ba), 0., r); return length(p - ba * h) * sign(p.y * ba.x - p.x * ba.y); }
/* one particle per grid cell: q = square coords, n = cells per unit, vel = drift (units / s). Returns (offset from particle in cell units, two random values). */
vec4 cell(vec2 q, float n, vec2 vel, float sd){ q = q * n - vel * t * n; vec2 g = floor(q), f = fract(q); vec2 r = hash2(g + sd); return vec4(f - (.25 + .5 * r), hash(g + sd + 7.3), hash(g + sd + 1.7)); }
