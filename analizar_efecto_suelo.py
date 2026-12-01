import csv
import html
import math
from pathlib import Path


def read_csv(name):
    with Path(name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def number(value):
    try:
        return float(value) if value not in (None, '') else None
    except ValueError:
        return None


def design_row(donor, amendment, replica, donor_levels, amendments, replicas, donor_on=True, interaction=False):
    row = [1.0]
    row.extend([float(donor == level) for level in donor_levels[1:]] if donor_on else [])
    row.extend([float(amendment == level) for level in amendments[1:]])
    if interaction:
        for d in donor_levels[1:]:
            for a in amendments[1:]:
                row.append(float(donor == d and amendment == a))
    row.extend([float(replica == level) for level in replicas[1:]])
    return row


def fit(rows, donor_levels, amendments, replicas, donor_on=True, interaction=False):
    xs = [design_row(r['donor'], r['amendment'], r['replica'], donor_levels, amendments,
                     replicas, donor_on, interaction) for r in rows]
    ys = [r['height'] for r in rows]
    p = len(xs[0])
    xtx = [[sum(x[i] * x[j] for x in xs) for j in range(p)] for i in range(p)]
    xty = [sum(x[i] * y for x, y in zip(xs, ys)) for i in range(p)]
    inv = inverse(xtx)
    beta = [sum(inv[i][j] * xty[j] for j in range(p)) for i in range(p)]
    residuals = [y - sum(a*b for a, b in zip(x, beta)) for x, y in zip(xs, ys)]
    sse = sum(e*e for e in residuals)
    df = len(ys) - p
    return {'beta': beta, 'inv': inv, 'sse': sse, 'df': df, 'p': p}


def inverse(matrix):
    n = len(matrix)
    a = [row[:] + [float(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-10:
            raise ValueError('La matriz del modelo no tiene rango completo.')
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v / scale for v in a[col]]
        for r in range(n):
            if r == col:
                continue
            scale = a[r][col]
            if scale:
                a[r] = [v - scale*w for v, w in zip(a[r], a[col])]
    return [row[n:] for row in a]


def beta_fraction(a, b, x):
    qab, qap, qam = a+b, a+1, a-1
    c, d = 1.0, 1.0-qab*x/qap
    if abs(d) < 1e-300: d = 1e-300
    d = 1.0/d
    h = d
    for m in range(1, 300):
        m2 = 2*m
        aa = m*(b-m)*x/((qam+m2)*(a+m2))
        d = 1+aa*d
        if abs(d)<1e-300:d=1e-300
        c = 1+aa/c
        if abs(c)<1e-300:c=1e-300
        d=1/d; h*=d*c
        aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2))
        d=1+aa*d
        if abs(d)<1e-300:d=1e-300
        c=1+aa/c
        if abs(c)<1e-300:c=1e-300
        d=1/d; delta=d*c; h*=delta
        if abs(delta-1)<3e-14: break
    return h


def regularized_beta(x, a, b):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    front=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log1p(-x))
    if x < (a+1)/(a+b+2):
        return front*beta_fraction(a,b,x)/a
    return 1-front*beta_fraction(b,a,1-x)/b


def f_tail(f, df1, df2):
    x=df2/(df2+df1*f)
    return regularized_beta(x,df2/2,df1/2)


def f_test(reduced, full, df_num):
    df_den=full['df']
    f=((reduced['sse']-full['sse'])/df_num)/(full['sse']/df_den)
    return max(0.0,f), f_tail(max(0.0,f),df_num,df_den)


tr_rows = read_csv('Experimentos_Maiz_Agave_01_Tratamientos.csv')
plant_to_treatment={}
donors=set(); amendments=set(); replicas=set()
for t in tr_rows:
    if t.get('Planta') != 'Maíz': continue
    donor=number(t.get('Concentración Suelo Donante %'))
    rate=number(t.get('Concentración Frass %'))
    form=(t.get('Frass MSN') or '').split('.',1)[-1]
    # The primary factorial comparison excludes the 100% controls, which are outside the crossed design.
    if donor is None or rate is None or donor>20 or rate>20: continue
    amendment='Control-0%' if form=='Control' else f'{form}-{rate:g}%'
    donors.add(donor); amendments.add(amendment)
    for i in range(1,7):
        pid=(t.get(f'R{i}') or '').strip()
        if pid: plant_to_treatment[pid]=(donor,amendment)

growth=read_csv('Experimentos_Maiz_Agave_03_Maiz_Growth.csv')
rows=[]
for plant in growth:
    join=plant_to_treatment.get(plant.get('ID',''))
    height=number(plant.get('M5_height_cm'))
    if not join or height is None: continue
    donor,amendment=join
    replica=plant.get('Replica','')
    replicas.add(replica)
    rows.append({'donor':donor,'amendment':amendment,'replica':replica,'height':height})

donor_levels=sorted(donors); amendments=sorted(amendments); replicas=sorted(replicas)
reduced=fit(rows,donor_levels,amendments,replicas,donor_on=False)
additive=fit(rows,donor_levels,amendments,replicas,donor_on=True)
interaction=fit(rows,donor_levels,amendments,replicas,donor_on=True,interaction=True)
f_donor,p_donor=f_test(reduced,additive, len(donor_levels)-1)
df_interaction=(len(donor_levels)-1)*(len(amendments)-1)
f_interaction,p_interaction=f_test(additive,interaction,df_interaction)
df_joint=(len(donor_levels)-1)+df_interaction
f_joint,p_joint=f_test(reduced,interaction,df_joint)

# Adjusted marginal means equally average the amendment combinations and replicate blocks.
means=[]
sigma2=interaction['sse']/interaction['df']
for donor in donor_levels:
    vectors=[design_row(donor,a,r,donor_levels,amendments,replicas,True,True)
             for a in amendments for r in replicas]
    xbar=[sum(v[j] for v in vectors)/len(vectors) for j in range(interaction['p'])]
    estimate=sum(b*x for b,x in zip(interaction['beta'],xbar))
    variance=sigma2*sum(xbar[i]*interaction['inv'][i][j]*xbar[j]
                        for i in range(interaction['p']) for j in range(interaction['p']))
    se=math.sqrt(max(0,variance))
    means.append((donor,estimate,estimate-1.96*se,estimate+1.96*se))

with open('Resumen_efecto_suelo.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Suelo_donante_pct','Altura_ajustada_cm','IC95_inferior','IC95_superior','n_M5'])
    for donor,mean,lo,hi in means:
        w.writerow([donor,round(mean,3),round(lo,3),round(hi,3),sum(r['donor']==donor for r in rows)])

# SVG chart of adjusted means and 95% confidence intervals.
W,H=1050,650; left,right,top,bottom=105,970,100,525
ymax=max(45,math.ceil(max(hi for _,_,_,hi in means)/5)*5); ymin=0
def x_pos(index): return left+(right-left)*index/(len(means)-1)
def y_pos(value): return bottom-(value-ymin)/(ymax-ymin)*(bottom-top)
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     '<rect width="100%" height="100%" fill="white"/>',
     '<style>text{font-family:Arial,sans-serif;fill:#26312a}.title{font-size:26px;font-weight:bold}.axis{font-size:16px}.note{font-size:13px;fill:#59645e}</style>',
     '<text x="525" y="42" text-anchor="middle" class="title">Altura M5 según suelo donante</text>',
     f'<text x="525" y="70" text-anchor="middle" class="axis">Medias ajustadas · IC 95% · prueba global del suelo: F({df_joint},{interaction["df"]})={f_joint:.2f}, p={p_joint:.4g}</text>']
for j in range(6):
    v=ymax*j/5; y=y_pos(v)
    svg.append(f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" stroke="#ddd"/><text x="{left-12}" y="{y+5:.1f}" text-anchor="end" class="axis">{v:.0f}</text>')
svg.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#444"/><line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#444"/>')
points=[]
for i,(donor,mean,lo,hi) in enumerate(means):
    x=x_pos(i); ym=y_pos(mean); points.append((x,ym))
    svg.append(f'<line x1="{x:.1f}" y1="{y_pos(lo):.1f}" x2="{x:.1f}" y2="{y_pos(hi):.1f}" stroke="#39734b" stroke-width="3"/><line x1="{x-8:.1f}" y1="{y_pos(lo):.1f}" x2="{x+8:.1f}" y2="{y_pos(lo):.1f}" stroke="#39734b" stroke-width="2"/><line x1="{x-8:.1f}" y1="{y_pos(hi):.1f}" x2="{x+8:.1f}" y2="{y_pos(hi):.1f}" stroke="#39734b" stroke-width="2"/><circle cx="{x:.1f}" cy="{ym:.1f}" r="7" fill="#39734b"/><text x="{x:.1f}" y="{bottom+28}" text-anchor="middle" class="axis">{donor:g}%</text>')
svg.append('<polyline fill="none" stroke="#39734b" stroke-width="2" points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in points)+'"/>')
svg.append(f'<text x="28" y="315" text-anchor="middle" transform="rotate(-90 28 315)" class="axis">Altura en M5 (cm)</text>')
svg.append('<text x="525" y="575" text-anchor="middle" class="axis">Concentración de suelo donante (%)</text>')
svg.append(f'<text x="{left}" y="615" class="note">Modelo: altura M5 ~ suelo donante × condición de frass + réplica. Incluye {len(rows)} plantas de las combinaciones factoriales 0–20%.</text>')
svg.append('</svg>')
Path('Efecto_suelo_donante_altura.svg').write_text(''.join(svg),encoding='utf-8')

print(f'n={len(rows)}; levels donor={donor_levels}; amendments={len(amendments)}; blocks={replicas}')
print(f'donor adjusted test: F({len(donor_levels)-1},{additive["df"]})={f_donor:.4f}, p={p_donor:.6g}')
print(f'donor x amendment interaction: F({df_interaction},{interaction["df"]})={f_interaction:.4f}, p={p_interaction:.6g}')
print(f'joint donor test: F({df_joint},{interaction["df"]})={f_joint:.4f}, p={p_joint:.6g}')
for row in means:print('adjusted mean and 95% CI:',row)
