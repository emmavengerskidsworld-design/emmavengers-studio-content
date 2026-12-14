vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; vec3 s = vec3(0.);
    for (int k = 0; k < 3; k++){ float fk = float(k); vec4 e = cell(q + vec2(sin(t * .7 + fk) * .05, 0.), 9. + fk * 5., vec2(.02 * (fk - 1.), .12 + fk * .05), S + fk * 4.);
      float tw = .5 + .5 * sin(t * 6. + e.z * 30.); s += vec3(1., .82, .35) * (smoothstep(.22, .0, length(e.xy)) * 1.4 + glint(e.xy, .5) * .5) * tw * step(.4, e.w); }
    return addl(c, s * A); }