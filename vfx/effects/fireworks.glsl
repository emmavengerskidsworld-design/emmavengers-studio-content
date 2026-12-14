vec4 fx(vec2 u){ vec4 c = src(u); vec2 q = u * ASP; vec3 s = vec3(0.);
    for (int b = 0; b < 4; b++){ float fb = float(b), per = 1.7 + fb * .23; float k = floor((t + fb * .41) / per), ph = fract((t + fb * .41) / per);
      vec2 cen = vec2(.15 + .7 * hash1(k * 7.1 + fb + S), .45 + .4 * hash1(k * 3.3 + fb * 2. + S)) * ASP; vec3 col = hsv(vec3(hash1(k + fb * 5. + S), .7, 1.));
      float rad = .32 * sqrt(ph), fade = (1. - ph) * (1. - ph);
      for (int i = 0; i < 18; i++){ float a = float(i) / 18. * 2. * PI + hash1(k + fb) * 6.; vec2 pp = cen + vec2(cos(a), sin(a)) * rad - vec2(0., .08 * ph * ph);
        float d = length(q - pp); s += col * (exp(-d * d * 2500.) * 1.6 + exp(-d * d * 300.) * .3) * fade; } }
    return addl(c, s * A); }