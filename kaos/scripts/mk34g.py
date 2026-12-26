import glob,os
D='/tmp/claude-0/s/159044892912/scratchpad/'
K10='''  K10 🔬 CRIBA K9 · SOLO 2 PARTIDOS (v26/12g · petición de Israel 26/12): la búsqueda de datos de estadísticas
     (K9) se hace SOLO en 2 partidos del TOP 6, los que más margen dan. No garantiza pick: sube la probabilidad.
     a) CUOTA REAL PRIMERO: una línea de tarjetas, córners o tiros (de equipo o de partido) que NO figure en
        CASA_REAL es precio CALCULADO por el Lead y NO vale como cuota de pick. Solo vale la cuota vista en
        Bet365 (captura de «Crear apuesta»), en rango 1.70–2.30. (26/12: hoja Más de 1.5 tarjetas Newcastle
        @1.76 → Bet365 real 1.22.) Notación Bet365 en filas enteras: «Más de N tarjetas» = Más de N.5.
     b) MARGEN RÁPIDO (con medias de temporada de BetMines/Sofascore/FCStats, sin buscar nada más):
        · Tarjetas de un equipo: amarillas/partido del equipo − línea ≥ +0.4 Y árbitro ≥ 4.0 amarillas/partido
        · Tarjetas del partido: amarillas/partido A + B + 1 − línea ≥ +0.5 Y árbitro ≥ 4.5
        · Córners del partido: (córners del partido de A + de B) ÷ 2 − línea ≥ +1.0
        Suma de contexto (solo desempata): derbi / descenso / título · equipo con ≥ 12 faltas/partido ·
        sin baja de su jugador más amonestado.
     c) Se eligen los 2 partidos con más margen (1 mercado por partido). Para esos 2 Israel pasa SOLO:
        (1) captura de Bet365 del mercado · (2) FCStats comparación con la pestaña que toque (Tarjetas/Faltas,
        Otros = córners, Tiros) · (3) Sofascore alineaciones (bajas/sanciones) y clima (pestaña Cuotas).
        Últ10 partido a partido (Statz) y árbitro los busca el analista.
     d) Los mercados de ganador, goles y hándicap de los 6 partidos siguen con la hoja de Gemini, como siempre.
'''
TOP6OUT='''
🔬 CRIBA K9 · 2 PARTIDOS (KAOS 34 · K10, v26/12g) — debajo del TOP 6, en una 2.ª lista corta:
  Con las medias de temporada (BetMines/Sofascore/FCStats) calcula el margen rápido de K10 b) en
  tarjetas de equipo, tarjetas del partido y córners de los 6 partidos. Lista hasta 3, de mayor a menor
  margen (Israel comprueba la cuota en Bet365 y se queda con 2):
  🔬 CRIBA K9
  1. Local vs Visitante · [mercado] Más de [línea] · margen [+x.x] · árbitro [nombre media] · pedir: captura
     Bet365 [mercado] + FCStats pestaña [Tarjetas/Faltas · Otros · Tiros] + Sofascore alineaciones
  2. …   3. … (reserva)
  Si ninguno llega al margen: «🔬 CRIBA K9: ninguno · no buscar estadísticas hoy».
  (Excepción a la «lista limpia»: en esta 2.ª lista SÍ se escribe mercado, línea y margen, nunca cuota.)
'''
TUBLOCK='''
🔬 PARTIDOS CRIBA K9 (KAOS 34 · K9 + K10, v26/12g)
  · Si Israel marca 2 partidos como «CRIBA K9» y pega captura de Bet365 + FCStats + Sofascore, en esos 2
    partidos el mercado de estadística elegido se puntúa con K9 (B derivado de FCStats: tarjetas del partido
    − del equipo; P3 PROXY TEMPORADA con el % de FCStats) y con la CUOTA VISTA de Bet365 (K10 a), nunca con
    la de la hoja si su clave no está en CASA_REAL. Si la línea de la hoja no coincide con la de Bet365, se
    recalcula índice, P2 (k/n de ESA línea) y P3 para la línea real.
  · Últ10 partido a partido: Statz (get_team_game_by_game, stat cards/shots/…) o búsqueda web.
  · Sigue valiendo 1 pick por partido: si el pick de estadística y otro mercado del mismo partido pasan,
    gana el de mayor PD.
'''
for f in sorted(glob.glob(D+'*_v2612f*.txt')):
    t=open(f,encoding='utf-8').read()
    t=t.replace('(v26/12e) Si Fav puntos','(@@K1@@) Si Fav puntos').replace('Cambios v26/12e','Cambios @@E@@').replace('Cambios v26/12f','Cambios @@F@@').replace('K9 📊 ESTADÍSTICAS SIN DATO DEL RIVAL O SIN H2H (v26/12f','K9 📊 ESTADÍSTICAS SIN DATO DEL RIVAL O SIN H2H (@@F@@')
    t=t.replace('v26/12f','v26/12g').replace('@@K1@@','v26/12e').replace('@@E@@','v26/12e').replace('@@F@@','v26/12f')
    anchor='30 picks nuevos de lado S; si los picks que dependen de K9 pierden dinero, K9 se quita.\n'
    if anchor in t: t=t.replace(anchor,anchor+K10,1)
    if 'TOP6' in f:
        a='Solo menos de 6 si la lista del TURNO 1 trae menos de 6 partidos válidos.\n'
        assert a in t; t=t.replace(a,a+TOP6OUT,1)
        t=t.replace('· Cuotas, Value, stake\n','· Cuotas, Value, stake (en la 2.ª lista 🔬 CRIBA K9 sí se escriben mercado, línea y margen · K10)\n')
    if 'TURNO_UNICO' in f and 'PARTE1' in f:
        a='═══ PLANTILLA POR PARTIDO (cópiala tal cual y rellénala) ═══\n'
        assert a in t; t=t.replace(a,TUBLOCK+'\n'+a,1)
    if 'TURNO_FINAL' in f:
        t=t.replace('Cambios v26/12f (KAOS 34 · K9)','Cambios v26/12g (KAOS 34 · K10): criba K9 en solo 2 partidos y cuota real de Bet365 obligatoria en estadísticas fuera de CASA_REAL. Cambios v26/12f (KAOS 34 · K9)',1)
        t=t.replace('  N16 📊 MÁS DE 2 PICKS','  N17 🔬 ESTADÍSTICA SIN CUOTA REAL (K10 a): tarjetas/córners/tiros cuya clave no está en CASA_REAL y sin cuota\n       vista de Bet365 → fuera.\n  N16 📊 MÁS DE 2 PICKS',1)
    g=f.replace('v2612f','v2612g'); open(g,'w',encoding='utf-8').write(t)
    print(os.path.basename(g),len(t),'K10' if 'K10 🔬' in t else '-', t.count('CRIBA K9'))
