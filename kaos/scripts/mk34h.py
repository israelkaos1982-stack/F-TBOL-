import glob,os,re
D='/tmp/claude-0/s/159044892912/scratchpad/'
NEWK10='''  K10 🎯 TOP 2 · SOLO 2 PARTIDOS POR JORNADA (v26/12h · petición de Israel 26/12: «la criba de 6 tiene que ser
     de 2 partidos»). El TURNO 2.5 deja de dar 6 partidos: da 2 (+1 reserva). En esos 2 se busca TODO (hoja de
     Gemini + estadísticas K9), así no se pierde tiempo en partidos que no van a dar pick. No garantiza pick.
     a) CUOTA REAL PRIMERO: una línea de tarjetas, córners o tiros (de equipo o de partido) que NO figure en
        CASA_REAL es precio CALCULADO por el Lead y NO vale como cuota de pick. Solo vale la cuota vista en
        Bet365 (captura de «Crear apuesta»), en rango 1.70–2.30. (26/12: hoja Más de 1.5 tarjetas Newcastle
        @1.76 → Bet365 real 1.22.) Notación Bet365 en filas enteras: «Más de N tarjetas» = Más de N.5.
     b) MARGEN RÁPIDO DE ESTADÍSTICAS (medias de temporada, solo para elegir los 2):
        · Tarjetas de un equipo: amarillas/partido del equipo − línea ≥ +0.4 Y árbitro ≥ 4.0 amarillas/partido
        · Tarjetas del partido: amarillas/partido A + B + 1 − línea ≥ +0.5 Y árbitro ≥ 4.5
        · Córners del partido: (córners del partido de A + de B) ÷ 2 − línea ≥ +1.0
     c) Para los 2 partidos Israel pasa: hoja de Gemini (🐳 3) de esos 2 + captura de Bet365 del mercado de
        estadística + FCStats comparación (pestaña Tarjetas/Faltas, Otros = córners o Tiros) + Sofascore
        alineaciones y clima. Últ10 partido a partido (Statz) y árbitro los busca el analista.
'''
TOPSEL='''PASO C · TOP 2 (KAOS 34 · K10, v26/12h) — SIEMPRE 2 (+1 reserva) si la lista da para ello
· PT final = PT del Paso B + 6 si el partido pasa el MARGEN RÁPIDO de K10 b) en algún mercado de estadística
  (tarjetas de equipo, tarjetas del partido o córners) + 3 si el árbitro ya está designado.
· Se cogen los 2 de mayor PT final que pasan el Paso A, de 2 partidos distintos (pueden ser de la misma liga).
  El 3.º es «· reserva» (por si Bet365 no da la línea o falta un dato).
· Prioridad: un partido que pasa el Paso A en un mercado de ganador/goles Y además el margen de estadística
  gana a uno que solo tiene una de las dos cosas (dos caminos a pick en el mismo partido).
· Si solo 1 pasa el Paso A: TOP 2 con 1 partido + el mejor «· reserva». Si ninguno: «0 partidos.
  Recomendación: no operar.»
· El TOP 2 NO es una garantía de acierto: el TURNO ÚNICO los mide igual de duro.
'''
TOPOUT='''───────────────────────────────────────────────────────────────────
📌 SALIDA — TOP 2 (+1 RESERVA), COPY-PASTE (v26/12h)
───────────────────────────────────────────────────────────────────

Orden CRONOLÓGICO por hora peninsular (Europe/Madrid). Sin cálculos, sin Score, sin cuotas.
En cada partido, una 2.ª línea con lo que Israel tiene que traer (K10 c).

🏆 TOP 2
1. HH:MM | Local vs Visitante (Liga)
   🔬 estadística a mirar: [mercado] Más de [línea] · árbitro [nombre] · pedir: hoja Gemini + captura Bet365
   [mercado] + FCStats pestaña [Tarjetas/Faltas · Otros · Tiros] + Sofascore alineaciones
2. HH:MM | Local vs Visitante (Liga)
   🔬 … (o «🔬 sin estadística: solo hoja Gemini + Sofascore alineaciones» si no pasa el margen)
3. HH:MM | Local vs Visitante (Liga) · reserva

'''
for f in sorted(glob.glob(D+'*_v2612g*.txt')):
    t=open(f,encoding='utf-8').read()
    # replace old K10 block
    t=re.sub(r'  K10 🔬 CRIBA K9 · SOLO 2 PARTIDOS.*?como siempre\.\n',NEWK10,t,flags=re.S)
    t=t.replace('(v26/12e) Si Fav puntos','(@@K1@@) Si Fav puntos').replace('Cambios v26/12e','Cambios @@E@@').replace('Cambios v26/12f','Cambios @@F@@').replace('Cambios v26/12g','Cambios @@G@@').replace('(v26/12f · petición','(@@F@@ · petición')
    t=t.replace('v26/12g','v26/12h').replace('@@K1@@','v26/12e').replace('@@E@@','v26/12e').replace('@@F@@','v26/12f').replace('@@G@@','v26/12g')
    t=t.replace('TURNO 2.5 · TOP 6','TURNO 2.5 · TOP 2').replace('TURNO 2.5 TOP 6','TURNO 2.5 TOP 2')
    if 'TOP6' in f:
        t=t.replace('🎯 TURNO 2.5 — TOP 6 DEL DÍA · KAOS 33','🎯 TURNO 2.5 — TOP 2 DEL DÍA · KAOS 34 (v26/12h: antes TOP 6; ver K10)',1)
        t=t.replace('devolver SOLO los 6 partidos','devolver SOLO los 2 partidos (v26/12h; antes 6)')
        t=t.replace('La salida es UNA LISTA de máximo 6 partidos.','La salida es UNA LISTA de 2 partidos + 1 reserva (v26/12h).')
        t=t.replace('🏆 SELECCIÓN DEL TOP 6','🏆 SELECCIÓN DEL TOP 2').replace('Objetivo: que los 6 lleguen','Objetivo: que los 2 lleguen')
        t=t.replace('Ordena de mayor a menor PT y coge los 6 primeros, respetando (v24/12):','Ordena de mayor a menor PT (el corte final lo hace el PASO C · TOP 2), respetando (v24/12):')
        t=re.sub(r'PASO C · REGLAS DEL TOP 6.*?igual de duro\.\n',TOPSEL,t,flags=re.S)
        t=re.sub(r'───+\n📌 SALIDA — LISTA LIMPIA \(MÁX\. 6 PARTIDOS\).*?no buscar estadísticas hoy»\.\n  \(Excepción a la «lista limpia».*?nunca cuota\.\)\n\n',TOPOUT,t,flags=re.S)
        t=t.replace('· Dejar menos de 6 habiendo partidos válidos en la lista (v24/12b)','· Dar más de 2 partidos (+1 reserva) (v26/12h)')
        t=t.replace('· Cuotas, Value, stake (en la 2.ª lista 🔬 CRIBA K9 sí se escriben mercado, línea y margen · K10)','· Cuotas, Value, stake (la línea 🔬 sí lleva mercado y línea, nunca cuota · K10)')
        t=t.replace('FIN TURNO 2.5 TOP 6 · KAOS 33 (v24/12b)','FIN TURNO 2.5 TOP 2 · KAOS 34 (v26/12h)')
        assert 'TOP 2 (+1 RESERVA)' in t and 'PASO C · TOP 2' in t
    if 'TURNO_UNICO' in f and 'PARTE1' in f:
        t=t.replace('🔬 PARTIDOS CRIBA K9 (KAOS 34 · K9 + K10, v26/12g)','🔬 LOS 2 PARTIDOS DEL TOP 2 (KAOS 34 · K9 + K10, v26/12h)')
        t=t.replace('  · Si Israel marca 2 partidos como «CRIBA K9» y pega captura de Bet365 + FCStats + Sofascore, en esos 2\n    partidos','  · La jornada son los 2 partidos del TOP 2. Si Israel pega captura de Bet365 + FCStats + Sofascore, en esos\n    partidos')
    if 'TURNO_FINAL' in f:
        t=t.replace('Cambios v26/12g (KAOS 34 · K10): criba K9 en solo 2 partidos','Cambios v26/12h (KAOS 34 · K10): TOP 2 en vez de TOP 6 (solo 2 partidos por jornada). Cambios v26/12g: criba K9',1)
    if 'LEAD' in f:
        t=t.replace('TURNO 2.5 TOP 6','TURNO 2.5 TOP 2')
    g=f.replace('v2612g','v2612h').replace('TOP6','TOP2'); open(g,'w',encoding='utf-8').write(t)
    print(os.path.basename(g),len(t),t.count('TOP 6'),t.count('CRIBA K9'))
