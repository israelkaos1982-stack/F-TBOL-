import glob,os,re
D='/tmp/claude-0/s/159044892912/scratchpad/'
NEWK10='''  K10 🎯 TOP 6 → 🔬 TOP 2 (v26/12i · petición de Israel 26/12: «turno 1 criba · turno 2 top 6 · turno 3 top 2»).
     La jornada se cierra en dos pasos: el 🎯 TURNO 2 · TOP 6 elige los 6 partidos con más opciones de pick
     (lista limpia, como v24/12b) y el 🔬 TURNO 3 · TOP 2 coge ESOS 6 y deja 2 (+1 reserva). En esos 2 se busca
     TODO (hoja de Gemini + estadísticas K9), así no se pierde tiempo en partidos que no van a dar pick.
     No garantiza pick.
'''
OLDK10_HEAD=re.compile(r'  K10 🎯 TOP 2 · SOLO 2 PARTIDOS POR JORNADA.*?No garantiza pick\.\n',re.S)
PIPE_OLD1='🔎 1 TURNO 1 · CRIBA → 🎯 2 TURNO 2.5 · TOP 2 → 🐳 3 LEAD · HOJA DE CUOTAS →'
PIPE_NEW1='🔎 1 TURNO 1 · CRIBA → 🎯 2 TURNO 2 · TOP 6 → 🔬 3 TURNO 3 · TOP 2 → 🐳 4 LEAD · HOJA DE CUOTAS →'
PIPE_OLD2='🏆 4 TURNO ÚNICO (TXT1) → 💜 5 TURNO FINAL (TXT2-PD)'
PIPE_NEW2='🏆 5 TURNO ÚNICO (TXT1) → 💜 6 TURNO FINAL (TXT2-PD)'
def common(t):
    t=OLDK10_HEAD.sub(NEWK10,t)
    t=t.replace(PIPE_OLD1,PIPE_NEW1).replace(PIPE_OLD2,PIPE_NEW2)
    t=t.replace('hoja de Gemini (🐳 3) de esos 2','hoja de Gemini (🐳 4) de esos 2')
    t=t.replace('Herramientas reales en los cuatro','Herramientas reales en todos')
    # version tag: only the h tags become i, keep history labels
    t=t.replace('Cambios v26/12h','Cambios @@H@@').replace('(KAOS 34 · v26/12h) Esta regla','(KAOS 34 · @@H@@) Esta regla')
    t=t.replace('v26/12h','v26/12i').replace('@@H@@','v26/12h')
    return t
HEAD_END='  Las referencias internas a versiones anteriores (v21/12, v24/12…) son el historial de cada regla, no otra versión.\n'
def header_of(t):
    i=t.index(HEAD_END)+len(HEAD_END); return t[:i]
out={}
for f in sorted(glob.glob(D+'*_v2612h*.txt')):
    t=common(open(f,encoding='utf-8').read())
    b=os.path.basename(f)
    if b.startswith('TURNO_1_CRIBA'):
        t=t.replace('TURNO 2.5 TOP 2 v24/12b','TURNO 2 · TOP 6 (v26/12i)').replace('el TOP 2 (antes TOP 6)','el TOP 6')
        t=t.replace('TOP 2 (antes TOP 6)','TOP 6')
    if b.startswith('TURNO_2.5_TOP2'):
        t=t.replace('🎯 2 · TURNO 2.5 · TOP 2','🔬 3 · TURNO 3 · TOP 2',1)
        t=t.replace('🎯 TURNO 2.5 — TOP 2 DEL DÍA · KAOS 34 (v26/12i: antes TOP 6; ver K10)','🔬 TURNO 3 — TOP 2 DEL DÍA · KAOS 34 (v26/12i: sale de los 6 del TOP 6; ver K10)')
        t=t.replace('🎯 TURNO 2.5 — TOP 2 DEL DÍA · KAOS 34 (v26/12h: antes TOP 6; ver K10)','🔬 TURNO 3 — TOP 2 DEL DÍA · KAOS 34 (v26/12i: sale de los 6 del TOP 6; ver K10)')
        t=t.replace('''🆕 CAMBIOS v26/12h — 26/12/2026 · TOP 2''','''🆕 CAMBIOS v26/12i — 26/12/2026 · TURNO 3 (KAOS 34 · K10)
───────────────────────────────────────────────────────────────────
  ENTRADA: la lista del 🎯 TURNO 2 · TOP 6 (6 partidos), NO la lista entera del TURNO 1. Los Pasos A y B
  se rehacen solo sobre esos 6 y el PASO C deja 2 (+1 reserva). Prohibido meter un partido que no esté en el
  TOP 6. Lo de «la lista entera del TURNO 1» y la «criba rápida previa» de más abajo ya no aplica aquí.

🆕 CAMBIOS v26/12h — 26/12/2026 · TOP 2''')
        t=t.replace('Te pego los partidos del día: la lista entera del TURNO 1 (hasta 100) (v24/12b).','Te pego los partidos del día: los 6 del 🎯 TURNO 2 · TOP 6 (v26/12i; antes la lista entera del TURNO 1).')
        t=t.replace('FIN TURNO 2.5 TOP 2','FIN TURNO 3 TOP 2')
        b='TURNO_3_TOP2_KAOS34_v2612h.txt'
        HDR=header_of(t)
    if b.startswith('PROMPT_LEAD'):
        t=t.replace('🐳 3 · LEAD','🐳 4 · LEAD',1)
        t=t.replace('TURNO 1 CRIBA → TURNO 2.5 TOP 2 → ESTA HOJA','TURNO 1 CRIBA → TURNO 2 TOP 6 → TURNO 3 TOP 2 → ESTA HOJA (solo los 2 del TOP 2)')
    if b.startswith('TURNO_UNICO'):
        t=t.replace('🏆 4 PARTE','🏆 5 PARTE',1)
    if b.startswith('TURNO_FINAL'):
        t=t.replace('💜 5 · TURNO FINAL','💜 6 · TURNO FINAL',1)
        t=t.replace('Cambios v26/12h (KAOS 34 · K10)','Cambios v26/12i: además de los PICK DAY se listan los PICKS NORMALES operables (también se juegan, 4 €) · flujo Criba → TOP 6 → TOP 2. Cambios v26/12h (KAOS 34 · K10)',1)
        t=t.replace('''Este turno entrega SOLO los PICK DAY del día: 1, 2 o 3. NADA MÁS.
  · No se listan NORMALES, NO PICK, REGLA 1, inventario, tablas ni resumen.
  · Si ningún pick cumple: un solo bloque «Hoy no hay PICK DAY».''','''Este turno entrega los PICK DAY del día (1, 2 o 3) y, debajo, los PICKS NORMALES operables (v26/12i).
  · PICK NORMAL = pick operable del TURNO ÚNICO (etiqueta PICK, no 🟤 NO PICK) que pasa N1, N2, N5, N6, N8–N16
    y la comprobación rápida, pero no llega a PICK DAY (p. ej. Value +5 % a +7 %, o FRÁGIL con Score < 70).
    Se juega igual: mismo stake fijo 4 € (2.5 % BR). Máx 1 pick por partido y los topes de lado S de K5 e.
  · No se listan NO PICK, REGLA 1, inventario, tablas ni resumen.
  · Si ningún pick cumple PICK DAY: bloque «Hoy no hay PICK DAY» y, debajo, los normales si los hay.''')
        t=t.replace('''Cierre: dos líneas (v23/12):
  «🛡️ Más sólido hoy: PICK [N] · [mercado] · colchón __ %»   (con 1 solo PICK DAY: su semáforo)
  «📊 En papel: N PICK DAY × 2.5 % = __ % BR teórico · sin dinero real»''','''➕ PICKS NORMALES (v26/12i) — debajo de los PICK DAY, cada uno en su bloque ```text (mismas 7 líneas,
con «🥈 PICK [N] · PICK (normal)» y «⚠️ FRÁGIL» si lo es) y debajo solo 2 líneas:
  🧾 REGISTRO · mercado [__] · línea [__] · cuota [X.XX] (vista/hoja) · p_cal [__] · Value [__] · CMR [__] · familia [__] · lado [__] · 4 €
  🎯 CUOTA MÍNIMA REAL __ · por qué no es PICK DAY: [Value < +7 % / FRÁGIL con Score < 70 / cuota fuera 1.70–2.30 …]

Cierre: tres líneas (v26/12i):
  «🛡️ Más sólido hoy: PICK [N] · [mercado] · colchón __ %»   (con 1 solo PICK DAY: su semáforo)
  «🎯 Picks de hoy: [N] · [lista corta: mercado @cuota, uno por pick, PICK DAY primero]»
  «📊 En papel: N PICK DAY + M normales = __ picks × 2.5 % = __ % BR teórico · sin dinero real»''')
        t=t.replace('''Si no hay ninguno, un único bloque:''','''Si no hay ningún PICK DAY, este bloque y, debajo, los PICKS NORMALES (si no hay ninguno de los dos, solo este bloque):''')
        b=b.replace('SOLO_PICK_DAY','PICK_DAY_Y_NORMALES')
    nb=b.replace('v2612h','v2612i')
    out[nb]=t
# TOP 6 from g body + new header
g=open(D+'TURNO_2.5_TOP6_KAOS34_v2612g.txt',encoding='utf-8').read()
body=g[g.index(HEAD_END)+len(HEAD_END):]
body=re.sub(r'🔬 CRIBA K9 · 2 PARTIDOS \(KAOS 34 · K10, v26/12g\).*?nunca cuota\.\)\n\n','''➡️ La lista entera de 6 va al 🔬 TURNO 3 · TOP 2 (v26/12i), que deja 2 (+1 reserva) y dice qué traer de cada uno.

''',body,flags=re.S)
body=body.replace('· Cuotas, Value, stake (en la 2.ª lista 🔬 CRIBA K9 sí se escriben mercado, línea y margen · K10)','· Cuotas, Value, stake')
body=body.replace('🎯 TURNO 2.5 — TOP 6 DEL DÍA · KAOS 33','🎯 TURNO 2 — TOP 6 DEL DÍA · KAOS 34 (v26/12i: después va el 🔬 TURNO 3 · TOP 2)',1)
body=body.replace('FIN TURNO 2.5 TOP 6 · KAOS 33 (v24/12b)','FIN TURNO 2 TOP 6 · KAOS 34 (v26/12i)')
assert 'CRIBA K9 ·' not in body, 'criba left'
h6=HDR.replace('🔬 3 · TURNO 3 · TOP 2','🎯 2 · TURNO 2 · TOP 6',1)
out['TURNO_2_TOP6_KAOS34_v2612i.txt']=h6+body
for k,v in out.items():
    open(D+k,'w',encoding='utf-8').write(v)
    print(k,len(v.encode()),'h-tags:',v.count('v26/12h'),'2.5:',v.count('TURNO 2.5'),'pipe_ok:',PIPE_NEW1 in v)
