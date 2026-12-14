vec4 fx(vec2 u){ vec4 c = src(u); vec2 p = u * ASP; vec3 s = vec3(0.);
    for (int i = 0; i < 3; i++){ float fi = float(i); vec2 cen = vec2(.5 + .8 * sin(t * .23 + fi * 2.1 + S), .5 + .6 * cos(t * .19 + fi * 1.3)) * ASP; float d = length(p - cen);
      s += mix(vec3(1., .45, .15), vec3(1., .2, .45), fi / 2.) * exp(-d * d * 3.) * .55; }
    vec3 b = unpm(c); vec3 r = 1. - (1. - b) * (1. - s * A); return vec4(r * c.a, c.a); }