vec4 fx(vec2 u){ vec2 p = u * 2. - 1.; vec2 w = p * (1. + A * .12 * dot(p.yx, p.yx)); vec2 uu = w * .5 + .5; vec4 c = src(uu);
    float m = step(0., uu.x) * step(uu.x, 1.) * step(0., uu.y) * step(uu.y, 1.); vec3 col = c.rgb * (.85 + .15 * sin(uu.y * R.y * 1.5)); col *= 1. - .4 * A * smoothstep(.6, 1.4, length(p));
    return vec4(col * m, c.a * m); }