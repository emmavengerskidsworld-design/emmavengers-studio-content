vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; vec4 e = cell(q + vec2(sin(t + u.y * 4.) * .02, 0.), 3., vec2(0., -.1), S);
    vec2 p = e.xy * vec2(1., .85); float d = length(p - vec2(0., .06)) - .2; float str = smoothstep(.012, .0, abs(e.x + sin(e.y * 20.) * .01)) * step(e.y, -.14) * step(-.4, e.y);
    vec3 col = hsv(vec3(e.z, .75, 1.)); float sh = smoothstep(.08, .0, length(p - vec2(-.07, .14)));
    return over(over(c, vec3(.9), str * step(.35, e.w) * A), col + sh * .5, smoothstep(.01, -.01, d) * step(.35, e.w) * A); }