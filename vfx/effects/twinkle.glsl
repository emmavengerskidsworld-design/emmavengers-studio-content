vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; vec4 e = cell(q, 6., vec2(0.), S); float ph = fract(e.z * 3. + t * .6);
    float life = smoothstep(0., .25, ph) * smoothstep(1., .5, ph); vec2 p = rot(t * .8 + e.z * 6.) * e.xy;
    float d = sdStar(p, .26 * (.6 + .4 * e.w), .45); float a = smoothstep(.02, -.02, d) * life * step(.3, e.w);
    vec3 col = mix(vec3(1., .85, .2), vec3(1.), .3); return over(c, col, a * A); }