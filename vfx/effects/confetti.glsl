vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP;
    for (int k = 0; k < 3; k++){ float fk = float(k); vec4 e = cell(q + vec2(sin(t * 2. + fk + u.y * 5.) * .02, 0.), 6. + fk * 3., vec2(.03, .25 + fk * .06), S + fk * 5.);
      vec2 p = rot(t * (2. + e.z * 4.) + e.w * 6.) * e.xy; p.x *= 1. + .9 * abs(sin(t * 5. + e.z * 9.)); vec2 b = abs(p) - vec2(.16, .07); float d = length(max(b, 0.)) + min(max(b.x, b.y), 0.);
      vec3 col = hsv(vec3(fract(e.z * 3.7), .75, 1.)); c = over(c, col, smoothstep(.02, -.01, d) * step(.25, e.w) * A); }
    return c; }