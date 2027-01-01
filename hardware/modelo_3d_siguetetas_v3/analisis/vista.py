"""Junta los resultados de resistencia.py (VISTA=prefijo) en el view.json que dibuja la página. vista.py prefijo carpeta_json salida.json"""
import glob, json, os, sys
import numpy as np
pre, dj, sal = sys.argv[1:4]; NOM = dict(rueda='20 N contra una rueda', bola='20 N bajo la rueda loca', nariz='20 N en la nariz', atras='20 N por atrás', carga='Succión de la turbina', modo1='Vibración: puntas de la regleta 1', modo2='Vibración: puntas de la regleta 2', modo3='Vibración: ruedas')
res = {}
for f in glob.glob(dj + '*.json'): res.update(json.load(open(f)))
OCULTA = ('motor', 'bola'); casos = []; malla = None
for c in NOM:
    f = f'{pre}_{c}.npz'
    if not os.path.exists(f): print('falta', c); continue
    d = np.load(f); X, U, vm = d['X'], d['U'], d['vm']; T = [(k, d[k]) for k in d.files if k.startswith('t_') and not k[2:].startswith(OCULTA)]      # motores y bola entraron como bloques: no se dibujan
    F, B = [], []
    for i, (k, t) in enumerate(T):
        q = np.concatenate([t[:, [1, 2, 3]], t[:, [0, 3, 2]], t[:, [0, 1, 3]], t[:, [0, 2, 1]]]); op = np.concatenate([t[:, 0], t[:, 1], t[:, 2], t[:, 3]]); s = np.sort(q, 1); _, ix, n = np.unique(s, axis=0, return_index=True, return_counts=True); ix = ix[n == 1]; a = q[ix]; o = op[ix]
        e = np.einsum('ij,ij->i', np.cross(X[a[:, 1]] - X[a[:, 0]], X[a[:, 2]] - X[a[:, 0]]), X[o] - X[a[:, 0]]) > 0; a[e] = a[e][:, ::-1]; F.append(a); B.append(np.full(len(a), i))
    F, B = np.concatenate(F), np.concatenate(B); u, inv = np.unique(F, return_inverse=True); F = inv.reshape(-1, 3); X, U, vm = X[u], U[u], vm[u]
    g = dict(name=NOM[c], move=(U if not c.startswith('modo') else U / np.linalg.norm(U, axis=1).max()).round(4).ravel().tolist())
    if c.startswith('modo'):
        hz = [v for v in res['modos'] if v > 1][int(c[-1]) - 1]; g.update(isMode=True, figures=[dict(name='Frecuencia', value=hz, unit='Hz', kind='frequency')], fields=[]); n = np.linalg.norm(U, axis=1); n /= n.max(); j = int(n.argmax()); g['fields'] = [dict(name='Movimiento relativo', unit='', values=n.round(3).tolist(), low=0, peak=dict(value=1, at=X[j].round(2).tolist()))]
    else:
        fr = {k: v for k, v in res[c].items() if k == 'chasis' or k.startswith('refuerzo')}; m = min(v['margen'] for v in fr.values()); desp = float(np.linalg.norm(U, axis=1).max())
        fv = np.zeros(len(X), bool)      # los colores son de la placa y sus refuerzos; las demás piezas tienen su propia prueba
        for i, (k, t) in enumerate(T):
            if k[2:] == 'chasis' or k[2:].startswith('refuerzo'): fv[np.unique(F[B == i])] = True
        w = np.where(fv, np.minimum(vm, max(v['mises'] for v in fr.values())), 0); j = int(w.argmax())
        g.update(figures=[dict(name='Factor de seguridad', value=round(m, 2), unit='', factor='safety', rough=True), dict(name='Desplazamiento', value=round(desp, 2), unit='mm', kind='length')], fields=[dict(name='Esfuerzo en la placa', unit='MPa', kind='stress', values=w.round(2).tolist(), low=0, peak=dict(value=round(float(w[j]), 1), at=X[j].round(2).tolist()))])
    g['_'] = (X.round(3).ravel().tolist(), F.ravel().tolist(), B.tolist()); casos.append(g)
# todos los casos deben tener la misma malla
b = casos[0]['_']; print([len(c['_'][0]) for c in casos]); casos = [c for c in casos if len(c['_'][0]) == len(b[0])]
for c in casos: del c['_']
json.dump(dict(format=2, xyz=b[0], tri=b[1], face=b[2], cases=casos), open(sal, 'w')); print(os.path.getsize(sal) / 1e6, 'MB', len(b[0]) // 3, 'puntos', [(c['name'], c['figures'][0]['value']) for c in casos])
