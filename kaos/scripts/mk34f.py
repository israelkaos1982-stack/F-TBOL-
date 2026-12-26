import glob,os,sys
D='/tmp/claude-0/s/159044892912/scratchpad/'
K9='''  K9 📊 ESTADÍSTICAS SIN DATO DEL RIVAL O SIN H2H (v26/12f · petición de Israel 26/12):
     a) TAR-EQ (tarjetas de un equipo) SIN B: si B (tarjetas que reciben los rivales del OTRO equipo) no aparece
        tras buscar en ≥3 fuentes, B se DERIVA si se puede: tarjetas del partido en los partidos del otro equipo
        − tarjetas propias de ese equipo (FCStats «Tarjetas amarillas del partido» − «del equipo»), marcado
        «⚠️ B DERIVADO». Si tampoco se puede: TAR-EQ = (A + Árb) ÷ 2 − LÍNEA, marcado «⚠️ SIN B», y P1 se calcula
        con esa cuenta (NO va al suelo). Solo si además falta el árbitro confirmado → P1 = suelo 5.
     b) P3 EN ESTADÍSTICAS (córners, tarjetas, remates, tiros a puerta; de partido y de equipo): si no hay ≥3 H2H
        con ESA estadística escrita tras buscarla en ≥2 fuentes nombradas, P3 = tramo C16 del % de partidos de
        TEMPORADA por encima de la línea (equipo: el del equipo apostado · partido: media de los dos equipos),
        marcado «⚠️ P3 PROXY TEMPORADA»: ≥60 % = 15 · 40–59 % = 9 · 20–39 % = 4 · <20 % = 0. Fuente nombrada
        (FCStats, FootyStats, Sofascore…). Sin ese % → P3 = 0 como antes. No aplica a jugador (usa la matriz JP).
     c) Riesgo reconocido: P2 (últ10) y P3 proxy (temporada) miden cosas parecidas. Se revisa con K8 a los
        30 picks nuevos de lado S; si los picks que dependen de K9 pierden dinero, K9 se quita.
'''
anchor='si una regla nueva pierde dinero en esos 30, se quita.\n'
for f in sorted(glob.glob(D+'*_v2612e*.txt')):
    t=open(f,encoding='utf-8').read()
    t=t.replace('(v26/12e) Si Fav puntos','(@@K1@@) Si Fav puntos').replace('Cambios v26/12e (KAOS 34)','Cambios @@CH@@ (KAOS 34)')
    t=t.replace('v26/12e','v26/12f').replace('@@K1@@','v26/12e').replace('@@CH@@','v26/12e')
    if anchor in t:
        t=t.replace(anchor,anchor+K9,1)
    t=t.replace('     Si B no aparece en ≥3 fuentes nombradas → «⚠️ ÍNDICE SIN DATO» y P1 = suelo.',
      '     Si B no aparece en ≥3 fuentes nombradas → KAOS 34 · K9 a): B derivado o (A + Árb) ÷ 2 (P1 NO va al suelo).')
    t=t.replace('     40–59%=9 · 20–39%=4 · <20% o <3 H2H disponibles=0)',
      '     40–59%=9 · 20–39%=4 · <20% o <3 H2H disponibles=0)\n     (KAOS 34 · K9 b) En córners, tarjetas, remates y tiros sin ≥3 H2H de esa estadística:\n     P3 = tramo del % de temporada por encima de la línea, «⚠️ P3 PROXY TEMPORADA».)')
    if 'TURNO_FINAL' in f:
        t=t.replace('Cambios v26/12e (KAOS 34)','Cambios v26/12f (KAOS 34 · K9): tarjetas de equipo sin el dato del rival y P3 de estadísticas con % de temporada. Cambios v26/12e (KAOS 34)',1)
    g=f.replace('v2612e','v2612f')
    open(g,'w',encoding='utf-8').write(t)
    print(os.path.basename(g), len(t), 'K9' if 'K9 📊' in t else '-')
