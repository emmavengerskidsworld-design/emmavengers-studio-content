vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; float s = 0.;
    for (int k = 0; k < 3; k++){ float fk = float(k); vec4 e = cell(q + vec2(sin(t * .8 + u.y * 4. + fk * 2.) * .03, 0.), 5. + fk * 5., vec2(.02, .12 + fk * .06), S + fk * 3.);
      s += smoothstep(.2 - fk * .03, .05, length(e.xy)) * step(.25, e.w) * (1. - fk * .2); }
    return over(c, vec3(1.), s * A); }