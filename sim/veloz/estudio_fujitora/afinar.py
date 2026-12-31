import sys,os;import fu
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sim','afinar.py')).read()
s=s.replace("v_max=3.4","v_max=7").replace("a_lat=40","a_lat=90").replace("a_acel=60","a_acel=120").replace("a_freno=120","a_freno=200")
exec(compile(s,'afinar.py','exec'),globals())
