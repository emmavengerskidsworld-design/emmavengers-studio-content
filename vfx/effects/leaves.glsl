vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP;
    for (int k = 0; k < 2; k++){ float fk = float(k); vec4 e = cell(q + vec2(sin(t * 1.4 + u.y * 5. + fk) * .05, 0.), 4. + fk * 2., vec2(.04, .14 + fk * .04), S + fk * 17.);
      vec2 p = rot(t * (1. + e.z) + e.w * 6.) * e.xy; p.x *= 1. + .6 * sin(t * 3. + e.z * 7.); float d = length(p * vec2(1., 2.2)) - .17;
      vec3 col = mix(vec3(1., .45, .05), vec3(.85, .15, .05), e.z); col = mix(col, vec3(.95, .75, .1), step(.7, e.z)); c = over(c, col * (.8 + .4 * smoothstep(.1, -.1, p.x)), smoothstep(.01, -.01, d) * step(.4, e.w) * A); }
    return c; }