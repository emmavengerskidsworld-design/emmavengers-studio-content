vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; vec4 e = cell(q, 60., vec2(0.), S); float tw = pow(.5 + .5 * sin(t * 9. + e.z * 40.), 12.);
    float d = smoothstep(.35, .0, length(e.xy)) * tw * step(.55, e.w); vec3 col = hsv(vec3(e.z, .45, 1.));
    return addl(c, col * d * A * 1.3 + vec3(.04) * A * (lum(unpm(c)) > .6 ? 1. : 0.)); }