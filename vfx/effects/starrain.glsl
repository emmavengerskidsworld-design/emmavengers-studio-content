vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP;
    for (int k = 0; k < 2; k++){ float fk = float(k); vec4 e = cell(q, 5. + fk * 3., vec2(.02, .3 + fk * .1), S + fk * 13.); vec2 p = rot(t * 2. + e.z * 9.) * e.xy;
      float d = sdStar(p, .17 + .06 * e.z, .45); vec3 col = hsv(vec3(.12 + .1 * e.w, .8, 1.)); c = over(c, col, smoothstep(.02, -.01, d) * step(.4, e.w) * A); }
    return c; }