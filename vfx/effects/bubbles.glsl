vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP;
    for (int k = 0; k < 2; k++){ float fk = float(k); vec4 e = cell(q + vec2(sin(t * 1.3 + u.y * 8. + fk) * .02, 0.), 4. + fk * 3., vec2(0., -.12 - fk * .05), S + fk * 7.);
      float r = .18 + .14 * e.z; float d = length(e.xy); float ring = smoothstep(r, r - .03, d) * smoothstep(r - .09, r - .02, d); vec2 hl = e.xy - vec2(-.35, .35) * r;
      float sh = smoothstep(r * .3, 0., length(hl)); vec3 col = mix(vec3(.75, .95, 1.), hsv(vec3(fract(d * 2. + t * .2), .4, 1.)), .4);
      c = over(c, col, (ring * .7 + sh * .9 + smoothstep(r, 0., d) * .08) * step(.35, e.w) * A); }
    return c; }