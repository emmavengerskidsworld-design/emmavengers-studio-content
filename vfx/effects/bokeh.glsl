vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; vec3 s = vec3(0.);
    for (int k = 0; k < 2; k++){ float fk = float(k); vec4 e = cell(q, 3. + fk * 2., vec2(.015, .03 + fk * .02), S + fk * 3.);
      float r = .3 + .15 * e.z; float d = length(e.xy); float m = smoothstep(r, r - .06, d) * (.55 + .45 * smoothstep(r - .1, r, d)); s += hsv(vec3(.08 + e.w * .25, .5, 1.)) * m * .35 * step(.3, e.z); }
    return addl(c, s * A); }