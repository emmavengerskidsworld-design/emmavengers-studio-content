vec4 fx(vec2 u){ vec4 c = src(u); vec2 lp = vec2(.5, 1.05); vec2 d = u - lp; float a = atan(d.x, -d.y);
    float r = .5 + .5 * sin(a * 18. + t * .8) * sin(a * 7. - t * .5); float fall = smoothstep(1.2, .0, length(d * ASP));
    vec4 acc = vec4(0.); for (int i = 0; i < 12; i++){ float k = float(i) / 12.; acc += src(mix(u, lp, k * .35)); } float br = max(lum(unpm(acc / 12.)) - .55, 0.) * 2.;
    return addl(c, vec3(1., .95, .8) * (r * fall * .35 + br * .35) * A); }