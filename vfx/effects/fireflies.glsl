vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; vec4 e = cell(q + .03 * vec2(sin(t + u.y * 6.), cos(t * .8 + u.x * 5.)), 7., vec2(.0, .02), S);
    float pul = .5 + .5 * sin(t * 3. + e.z * 20.); float d = length(e.xy); vec3 col = vec3(.75, 1., .35);
    return addl(c * (1. - .25 * A), col * (exp(-d * d * 60.) * 1.2 + exp(-d * d * 8.) * .25) * pul * step(.45, e.w) * A); }