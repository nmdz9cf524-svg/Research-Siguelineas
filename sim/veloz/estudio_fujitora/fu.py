# robot estilo Fujitora: 2 brushless 1306 2700KV (engranes 5:1 supuesto), 3S, llanta de 25.5 mm, via 117 mm
import os,sys,json,math
SUC=float(os.environ['SUC'])        # gramos
W0=2700*11.1/5*math.pi/30; R=.0128; RM=.35; KT=60/(2*math.pi*2700)*5*.9
W6=W0*6/11.1; I6=6/RM; PAR=KT*I6; M=.200
D=dict(SL_XLINE16="1",PISTA_COMUN="1",R_MOTOR=f"{RM}f",I_MAX="12.0f",VIA="0.117f",V_POR_MS=f"{11.1/(W0*R):.3f}f",V_MOTOR="10.0f",
 T_MOTOR=f"{M*R*R*W6/(2*PAR):.4f}f",A_AGARRE=f"{.85*(9.81+SUC/1000*9.81*.85/M):.1f}f",X_ADEL="0.005f",BRAZO="0.13f",X_IMU="0.05f",Y_IMU="0.0f")
os.environ.update(FIJO='',CUERPO='fuji',PAR=str(PAR),VOLT='11.1',LLENA='12.6',
 DEFS="-DSALIDA=0.20 -DSL_REGLETA16 -DV_SUPUESTA=11.4f "+" ".join(f"-D{a}={b}" for a,b in D.items())+f" -DW0_6V={W6:.1f} -DI0_6V={I6:.2f} -DI_DRIVER=14 -DJ_RUEDA=1e-5")
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sim'))
import robot
robot.CUERPOS['fuji']=dict(masa=M,com=.02,altura=.013,inercia=.0006,com_turbina=.03,loca=.13,sensor=.13,mu=.9,mu_loca=.05,radio=R,empuje=SUC/1000*9.81,ancho=.015,via=.117)
