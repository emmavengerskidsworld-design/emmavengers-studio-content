vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP;
    for (int k = 0; k < 2; k++){ float fk = float(k); vec4 e = cell(q + vec2(sin(t * 1.5 + u.y * 6. + fk * 2.) * .03, 0.), 4. + fk * 3., vec2(0., -.14 - fk * .05), S + fk * 11.);
      vec2 p = rot(sin(t * 2. + e.z * 6.) * .3) * e.xy; float s = .22 + .1 * e.z; float d = sdHeart(p / s * vec2(1., -1.) + vec2(0., .55)) * s;
      vec3 col = mix(vec3(1., .25, .45), vec3(1., .55, .75), e.w); c = over(c, col * (1. - .25 * smoothstep(-.1, .05, p.y)), smoothstep(.01, -.01, d) * step(.35, e.w) * A); }
    return c; }