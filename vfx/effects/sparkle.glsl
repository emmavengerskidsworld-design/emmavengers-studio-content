vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; float g = 0.;
    for (int k = 0; k < 2; k++){ float n = 7. + float(k) * 6.; vec4 e = cell(q, n, vec2(0.), S + float(k) * 9.); float ph = fract(e.z * 5. + t * (.5 + e.w));
      float life = pow(sin(ph * PI), 8.); g += glint(e.xy, .9 - float(k) * .3) * life * step(.35, e.w); }
    return addl(c, vec3(1., .95, .75) * g * A * 1.6); }