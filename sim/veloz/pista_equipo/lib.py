import sys,json,os;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../sim');sys.path.insert(0,'.')
from robots import ROBOTS,entorno
def prep(x=''):
    e=entorno('siguetetas');e['DEFS']+=' '+x;os.environ.update(e)
P0=json.load(open('../resultados/ajustes_robot_siguetetas.json'));PAR=ROBOTS['siguetetas']['par']
