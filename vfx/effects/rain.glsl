vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; q.x += q.y * .15; float s = 0.;
    for (int k = 0; k < 3; k++){ float fk = float(k); vec2 g = q * vec2(30. + fk * 10., 2.5 + fk) + vec2(0., t * (5. + fk * 2.)); vec2 id = floor(g), f = fract(g); float r = hash(id + S + fk);
      s += smoothstep(.1, .0, abs(f.x - .5) - .02) * smoothstep(.0, .3, f.y) * smoothstep(1., .55, f.y) * step(.6, r) * .55; }
    vec3 b = unpm(c) * (1. - .2 * A) + vec3(.0, .02, .05) * A; return over(vec4(b * c.a, c.a), vec3(.8, .88, 1.), s * A); }