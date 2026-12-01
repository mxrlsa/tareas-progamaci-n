import csv, datetime, math, html
from pathlib import Path
BASE=Path('.')
def load(name):
    with (BASE/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def num(x):
    try:return float(x) if x not in (None,'') else None
    except:return None

def save_svg(path, title, body, width=1200, height=800):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <rect width="100%" height="100%" fill="#fff"/><style>text{{font-family:Arial,sans-serif;fill:#202124}}.title{{font-size:30px;font-weight:bold}}.axis{{font-size:16px}}.small{{font-size:13px}}.label{{font-size:15px;font-weight:bold}}</style>
    <text x="{width/2}" y="42" text-anchor="middle" class="title">{html.escape(title)}</text>{body}</svg>'''
    (BASE/path).write_text(svg,encoding='utf-8')

# Graph 1: design matrix read from treatment table
trs=[r for r in load('Experimentos_Maiz_Agave_01_Tratamientos.csv') if (r.get('Planta') or '').strip() == 'Maíz']
donors=sorted({num(r['Concentración Suelo Donante %']) for r in trs if num(r['Concentración Suelo Donante %']) is not None and num(r['Concentración Suelo Donante %']) <= 20})
rates=sorted({num(r['Concentración Frass %']) for r in trs if num(r['Concentración Frass %']) is not None and num(r['Concentración Frass %']) <= 20})
forms=['1.Control','2.Húmedo','3.Seco','4.Autoclavado']
colors={'1.Control':'#d9d9d9','2.Húmedo':'#4c78a8','3.Seco':'#f2a541','4.Autoclavado':'#59a14f'}
lookup={}
for r in trs:
    donor=num(r['Concentración Suelo Donante %']); rate=num(r['Concentración Frass %']); form=(r['Frass MSN'] or '').split('.')[0]
    formkey=next((f for f in forms if f.startswith(form+'.')),None)
    if donor is None or rate is None or formkey is None:continue
    lookup.setdefault((donor,rate),set()).add(formkey)
W,H=1200,820; left,top,cellw,cellh=150,145,180,75
body=['<text x="600" y="88" text-anchor="middle" class="label">Concentración de suelo donante (%)</text>', '<text transform="translate(34 405) rotate(-90)" text-anchor="middle" class="label">Concentración de fertilizante de mosca soldado negro (%)</text>']
for j,d in enumerate(donors):body.append(f'<text x="{left+j*cellw+cellw/2}" y="{top-18}" text-anchor="middle" class="axis">{d:g}%</text>')
for i,r in enumerate(rates):
    y=top+i*cellh
    body.append(f'<text x="{left-18}" y="{y+cellh/2+6}" text-anchor="end" class="axis">{r:g}%</text>')
    for j,d in enumerate(donors):
        x=left+j*cellw; present=lookup.get((d,r),set()); sortedp=[f for f in forms if f in present]
        if sortedp:
            sw=cellw/len(sortedp)
            for k,f in enumerate(sortedp):body.append(f'<rect x="{x+k*sw}" y="{y}" width="{sw}" height="{cellh}" fill="{colors[f]}" stroke="white" stroke-width="2"/>')
            label='Sin frass' if r==0 else ('3 tipos' if len(sortedp)==3 else ' / '.join(f.split('.',1)[1] for f in sortedp))
            body.append(f'<text x="{x+cellw/2}" y="{y+cellh/2+5}" text-anchor="middle" class="small">{html.escape(label)}</text>')
        else:
            body.append(f'<rect x="{x}" y="{y}" width="{cellw}" height="{cellh}" fill="#f5f5f5" stroke="#bbb"/>')
            body.append(f'<text x="{x+cellw/2}" y="{y+cellh/2+5}" text-anchor="middle" class="small" fill="#777">—</text>')
# controls legend
body.append(f'<text x="{left}" y="{top+len(rates)*cellh+25}" class="small">Los controles al 100% de suelo donante o frass se muestran aparte, fuera de esta matriz.</text>')
legy=top+len(rates)*cellh+60
for k,f in enumerate(forms):
    x=left+k*245
    body.append(f'<rect x="{x}" y="{legy}" width="20" height="20" fill="{colors[f]}"/><text x="{x+28}" y="{legy+16}" class="small">{html.escape(f.split(".",1)[1])}</text>')
body.append(f'<text x="{left}" y="{H-25}" class="small">Matriz filtrada a tratamientos de maíz ({len(trs)} registros); colores indican las presentaciones registradas.</text>')
save_svg('Resumen_concentraciones_fertilizante.svg','Diseño de concentraciones de suelo y fertilizante', ''.join(body),W,H)

# Link growth rows to exact treatment using the listed replicate ID crosswalk
byplant={}
for tr in trs:
    treatment=tr.get('ID-Completo','')
    for n in range(1,7):
        key=(tr.get(f'R{n}') or '').strip()
        if key:byplant[key]=(tr.get('Frass MSN','').split('.',1)[-1],num(tr.get('Concentración Frass %')),num(tr.get('Concentración Suelo Donante %')))
growth=load('Experimentos_Maiz_Agave_03_Maiz_Growth.csv')
series_names=['Control','Húmedo','Seco','Autoclavado']
acc={s:{} for s in series_names}; counts={s:{} for s in series_names}; sowing={}; event_days={m:[] for m in range(1,7)}
for row in growth:
    pid=row.get('ID',''); tr=byplant.get(pid)
    if not tr:continue
    form,rate,donor=tr
    form= form if form in series_names else None
    if form is None:continue
    try:sow=datetime.datetime.strptime(row['Sowing_date'],'%Y%m%d').date()
    except:continue
    sowing[pid]=sow
    for m in range(1,7):
        height=num(row.get(f'M{m}_height_cm')); dateval=row.get(f'M{m}_date','')
        if height is None:continue
        try:dt=datetime.datetime.strptime(dateval,'%Y%m%d').date()
        except:continue
        day=(dt-sow).days
        event_days[m].append(day)
        acc[form].setdefault(m,[]).append(height)
# mean line chart
palette={'Control':'#777777','Húmedo':'#4c78a8','Seco':'#f2a541','Autoclavado':'#59a14f'}
day_for={m:round(sorted(v)[len(v)//2]) for m,v in event_days.items() if v}
maxday=max(day_for.values()) if day_for else 1
means={s:{m:sum(v)/len(v) for m,v in acc[s].items()} for s in series_names}
counts={s:{m:len(v) for m,v in acc[s].items()} for s in series_names}
maxh=max((v for s in means.values() for v in s.values()),default=1); maxh=math.ceil(maxh/5)*5
W,H=1200,760; x0,y0,pw,ph=110,105,990,500
body=['<text x="600" y="78" text-anchor="middle" class="label">Altura promedio (cm) ± resumen de observaciones por fecha</text>']
for j in range(6):
    val=maxh*j/5; y=y0+ph-(val/maxh)*ph
    body.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+pw}" y2="{y:.1f}" stroke="#ddd"/><text x="{x0-12}" y="{y+5:.1f}" text-anchor="end" class="axis">{val:.0f}</text>')
for d in range(0,maxday+1,7):
    x=x0+(d/maxday)*pw
    body.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0+ph}" stroke="#eee"/><text x="{x:.1f}" y="{y0+ph+25}" text-anchor="middle" class="axis">{d}</text>')
body.append(f'<line x1="{x0}" y1="{y0+ph}" x2="{x0+pw}" y2="{y0+ph}" stroke="#333"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ph}" stroke="#333"/>')
for s in series_names:
    pts=[]
    for m in sorted(means[s]):
        d=day_for[m]
        x=x0+(d/maxday)*pw; y=y0+ph-(means[s][m]/maxh)*ph
        pts.append((x,y,m))
    if pts:
        body.append(f'<polyline fill="none" stroke="{palette[s]}" stroke-width="3" points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y,d in pts)+'"/>')
        for x,y,m in pts:body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{palette[s]}"/><title>{s}: M{m}, día {day_for[m]}, {means[s][m]:.1f} cm; n={counts[s][m]}</title>')
body.append(f'<text x="600" y="{y0+ph+62}" text-anchor="middle" class="axis">Días desde la siembra</text>')
body.append(f'<text transform="translate(32 350) rotate(-90)" text-anchor="middle" class="axis">Altura de planta (cm)</text>')
for k,s in enumerate(series_names):
    x=350+k*160
    body.append(f'<line x1="{x}" y1="{H-42}" x2="{x+28}" y2="{H-42}" stroke="{palette[s]}" stroke-width="4"/><text x="{x+36}" y="{H-37}" class="small">{s}</text>')
body.append(f'<text x="{x0}" y="{H-8}" class="small">Promedios combinan las dosis de fertilizante y concentraciones de suelo donante de cada presentación. N total de plantas: {len(growth)}; se excluyeron alturas vacías.</text>')
save_svg('Crecimiento_maiz_tiempo_altura.svg','Crecimiento del maíz desde la siembra', ''.join(body),W,H)
# export summary data points
with open('Resumen_crecimiento_maiz.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['Presentacion','Medicion','Dias_desde_siembra','Altura_promedio_cm','n_observaciones'])
    for s in series_names:
        for m in sorted(means[s]):w.writerow([s,f'M{m}',day_for[m],round(means[s][m],3),counts[s][m]])

# Available fungal indicator: this is not a soil microbiome measurement.
fungi={s:{m:[] for m in range(1,6)} for s in series_names}
fungi_days={m:[] for m in range(1,6)}
for row in growth:
    tr=byplant.get(row.get('ID',''))
    if not tr: continue
    form=tr[0] if tr[0] in series_names else None
    if form is None: continue
    try: sow=datetime.datetime.strptime(row['Sowing_date'],'%Y%m%d').date()
    except: continue
    for m in range(1,6):
        flag=row.get(f'M{m}_fungi','')
        if flag not in ('0','1'): continue
        try: dt=datetime.datetime.strptime(row[f'M{m}_date'],'%Y%m%d').date()
        except: continue
        fungi[form][m].append(int(flag))
        fungi_days[m].append((dt-sow).days)
fungi_day={m:round(sorted(v)[len(v)//2]) for m,v in fungi_days.items() if v}
fungi_pct={s:{m:100*sum(v)/len(v) for m,v in fungi[s].items() if v} for s in series_names}
W,H=1200,760; x0,y0,pw,ph=110,105,990,500
body=['<text x="600" y="78" text-anchor="middle" class="label">Porcentaje de registros con indicador de hongos = 1</text>']
for j in range(6):
    val=j*20; y=y0+ph-(val/100)*ph
    body.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+pw}" y2="{y:.1f}" stroke="#ddd"/><text x="{x0-12}" y="{y+5:.1f}" text-anchor="end" class="axis">{val}%</text>')
maxfd=max(fungi_day.values()) if fungi_day else 1
for d in range(0,maxfd+1,7):
    x=x0+(d/maxfd)*pw
    body.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0+ph}" stroke="#eee"/><text x="{x:.1f}" y="{y0+ph+25}" text-anchor="middle" class="axis">{d}</text>')
body.append(f'<line x1="{x0}" y1="{y0+ph}" x2="{x0+pw}" y2="{y0+ph}" stroke="#333"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ph}" stroke="#333"/>')
for s in series_names:
    pts=[]
    for m in sorted(fungi_pct[s]):
        x=x0+(fungi_day[m]/maxfd)*pw; y=y0+ph-(fungi_pct[s][m]/100)*ph
        pts.append((x,y,m))
    if pts:
        body.append(f'<polyline fill="none" stroke="{palette[s]}" stroke-width="3" points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y,m in pts)+'"/>')
        for x,y,m in pts:
            n=len(fungi[s][m]); body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{palette[s]}"/><title>{s}: M{m}, {fungi_pct[s][m]:.1f}%; n={n}</title>')
body.append(f'<text x="600" y="{y0+ph+62}" text-anchor="middle" class="axis">Días desde la siembra</text>')
body.append('<text transform="translate(32 350) rotate(-90)" text-anchor="middle" class="axis">Registros positivos (%)</text>')
for k,s in enumerate(series_names):
    x=350+k*160
    body.append(f'<line x1="{x}" y1="{H-58}" x2="{x+28}" y2="{H-58}" stroke="{palette[s]}" stroke-width="4"/><text x="{x+36}" y="{H-53}" class="small">{s}</text>')
body.append(f'<text x="{x0}" y="{H-25}" class="small">Indicador M1_fungi–M5_fungi del registro de crecimiento; no mide diversidad ni abundancia de microbiota del suelo.</text>')
save_svg('Indicador_hongos_maiz_por_fertilizante.svg','Indicador de hongos registrado en maíz', ''.join(body),W,H)
with open('Resumen_indicador_hongos.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f); w.writerow(['Presentacion','Medicion','Dias_desde_siembra','Registros_positivos_pct','n_observaciones'])
    for s in series_names:
        for m in sorted(fungi_pct[s]):w.writerow([s,f'M{m}',fungi_day[m],round(fungi_pct[s][m],2),len(fungi[s][m])])
print('tratamientos',len(trs),'growth rows',len(growth),'matched plants',sum(1 for r in growth if r.get('ID') in byplant))
print('series counts', {s:sum(counts[s].values()) for s in series_names})
print('files generated')


