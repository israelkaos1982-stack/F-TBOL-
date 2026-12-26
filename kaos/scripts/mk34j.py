import glob,os,re
SRC='textos_v2612i/'; DST='textos_v2612j/'
os.makedirs(DST,exist_ok=True)
OLDC='''     c) Para los 2 partidos Israel pasa: hoja de Gemini (🐳 4) de esos 2 + captura de Bet365 del mercado de
        estadística + FCStats comparación (pestaña Tarjetas/Faltas, Otros = córners o Tiros) + Sofascore
        alineaciones y clima. Últ10 partido a partido (Statz) y árbitro los busca el analista.
'''
NEWC='''     c) QUÉ TRAE ISRAEL (v26/12j · petición de Israel 26/12: «¿merece la pena que te dé yo las estadísticas?»):
        SOLO la hoja de Gemini (🐳 4) de los 2 partidos + la CAPTURA DE BET365 del mercado del pick (línea y cuota
        exactas; es lo único que el analista no puede ver) + alineaciones de Sofascore SOLO si faltan menos de 1 h.
        TODO LO DEMÁS lo busca el analista: clasificación, forma, H2H, árbitro y su media, últ10 partido a partido
        (Statz), % de temporada sobre la línea (FootyStats/FCStats por búsqueda web), bajas, clima y alineaciones.
        Prohibido pedir a Israel FootyStats, BeSoccer, ceroacero, BetMines o FCStats entero. Excepción: si el dato
        de estadística no se encuentra, se le pide UNA pestaña concreta de FCStats (p. ej. Tarjetas/Faltas).
        (26/12: las páginas de Israel no cambiaron el pick de Union SG; la clave en estadísticas fue la cuota real.)
'''
for f in sorted(glob.glob(SRC+'*v2612i*.txt')):
    t=open(f,encoding='utf-8').read()
    t=t.replace(OLDC,NEWC)
    t=t.replace('Cambios v26/12i','Cambios @@I@@').replace('(v26/12i · petición de Israel 26/12: «turno 1','(@@I@@ · petición de Israel 26/12: «turno 1').replace('CAMBIOS v26/12i','CAMBIOS @@I@@')
    t=t.replace('v26/12i','v26/12j').replace('@@I@@','v26/12i')
    t=t.replace('''· pedir: hoja Gemini + captura Bet365
   [mercado] + FCStats pestaña [Tarjetas/Faltas · Otros · Tiros] + Sofascore alineaciones''','''· pedir: hoja Gemini + captura Bet365
   [mercado] (lo demás lo busca el analista · K10 c)''')
    t=t.replace('(o «🔬 sin estadística: solo hoja Gemini + Sofascore alineaciones» si no pasa el margen)','(o «🔬 sin estadística: solo hoja Gemini + captura Bet365 del pick» si no pasa el margen)')
    t=t.replace('Si Israel pega captura de Bet365 + FCStats + Sofascore, en esos\n    partidos','Con la captura de Bet365 de Israel y los datos que busca el analista (K10 c), en esos\n    partidos')
    t=t.replace('y dice qué traer de cada uno.','y dice qué traer de cada uno (solo hoja Gemini + captura Bet365 · K10 c).')
    if 'TURNO_FINAL' in f:
        t=t.replace('Cambios v26/12i:','Cambios v26/12j: Israel solo trae hoja Gemini + captura Bet365 del pick (+ alineaciones si falta < 1 h); el resto lo busca el analista (K10 c). Cambios v26/12i:',1)
    if 'TURNO_3_TOP2' in f:
        t=t.replace('🆕 CAMBIOS v26/12i — 26/12/2026 · TURNO 3','🆕 CAMBIOS v26/12j — 26/12/2026: en la línea 🔬 solo se pide hoja Gemini + captura Bet365 (K10 c).\n\n🆕 CAMBIOS v26/12i — 26/12/2026 · TURNO 3',1)
    assert NEWC.replace('v26/12j','v26/12j') in t or 'CONTROL_PRO' in f or 'PARTE2' in f or 'LEAD' in f, f
    g=DST+os.path.basename(f).replace('v2612i','v2612j'); open(g,'w',encoding='utf-8').write(t)
    print(os.path.basename(g),len(t.encode()),'FCStats pestaña' in t, t.count('v26/12i'))
