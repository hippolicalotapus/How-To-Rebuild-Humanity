"""B02 Ch H: log-cabin heat budget and winter wood supply. Run: python3 review/calc/B02_cabin_heat_calc.py
Inputs marked SRC come from sources read 2026-12-03; ASSUMED inputs are planning values, not measurements."""
# --- SRC: USDA FPL-GTR-282 Wood Handbook ch.4, eq 4-17, k=G*(B+C*x)+A, x<25 %MC, G>0.3, ~24 C
A_,B_,C_=0.01864,0.1941,0.004064
def k_wood(G,x): return G*(B_+C_*x)+A_
# FPL Table 4-7 published 12 % MC conductivity (W/m/K, 2 sig figs) for cross-check
TAB47={'white spruce':(0.37,0.11),'black spruce':(0.43,0.12),'jack pine':(0.45,0.13),'quaking aspen':(0.40,0.12),'balsam fir':(0.37,0.11)}
for n,(G,kt) in TAB47.items():
    k=k_wood(G,12); assert abs(k-kt)<=0.006,(n,k,kt)   # equation reproduces table to its 2-sig-fig rounding
# --- SRC: Eberhard 1988 (UCT): net CV at dry-basis moisture m %: (1868-2.4 m)/(100+m) MJ/kg  [E_hpo=20, h=6 %]
def hu_eberhard(m_db): return (1868-2.4*m_db)/(100+m_db)
# --- SRC: A01 ch3 (FAO-based) Hu(w)=18.5(1-w)-2.44 w, w wet basis
def hu_a01(w): return 18.5*(1-w)-2.44*w
# --- ASSUMED (standard building-physics surface resistances, NOT verified this run), m2K/W
RSI_IN,RSI_OUT=0.12,0.03
AIR_WH=0.335        # W h/(m3 K) = 1.2 kg/m3 *1005 J/kgK /3600 (A01 cold-refuge chapter)
def R_layer(t,k): return t/k
# geometry (planning example): internal 4.0 x 5.0 m, wall 2.4 m
L,W,H=5.0,4.0,2.4
V=L*W*H; wall_gross=2*(L+W)*H; floor=L*W
win=2*0.6*0.8; door=1.0*2.0
wall_net=wall_gross-win-door
def U(R): return 1/(R+RSI_IN+RSI_OUT)
def build(kw=0.11,t_log=0.20,k_ins=0.05,t_ins=0.0,ach=0.5,window_panel=False,ceil_board=0.025,floor_U=0.6):
    Rw=R_layer(t_log,kw)
    Rwin=R_layer(0.004,1.0)+(R_layer(0.05,kw) if window_panel else 0)   # glass k=1 (FPL), panel = 50 mm board (no air gap credit)
    Rdoor=R_layer(0.04,kw)
    Rceil=R_layer(ceil_board,kw)+(t_ins/k_ins if t_ins else 0)
    UA={'walls':wall_net*U(Rw),'windows':win*U(Rwin),'door':door*U(Rdoor),'ceiling':floor*U(Rceil)}
    UA['floor']=floor*floor_U*0.5       # ASSUMED: floor sees half the air delta-T (ground warmer than air)
    UA['infiltration']=AIR_WH*ach*V
    return UA
base=build()
tot=sum(base.values())
if __name__=='__main__':
    print('k from eq 4-17 at 12 % MC vs FPL Table 4-7:')
    for n,(G,kt) in TAB47.items(): print(' ',n,G,round(k_wood(G,12),4),kt)
    print('Hu at w=0.20: Eberhard',round(hu_eberhard(25),3),' A01',round(hu_a01(0.20),3),' diff %',round(100*(hu_eberhard(25)/hu_a01(0.20)-1),2))
    for w in (0.15,0.20,0.30,0.50):
        u=100*w/(1-w); print(' w',w,'u%',round(u,1),'Eberhard',round(hu_eberhard(u),2),'A01',round(hu_a01(w),2))
    print('geometry V',V,'wall net',round(wall_net,2),'floor',floor,'win',win,'door',door)
    Rw=R_layer(0.20,0.11); print('wall R (wood only)',round(Rw,3),'RSI total',round(Rw+0.15,3),'U',round(U(Rw),3))
    for kk,v in base.items(): print(' UA',kk,round(v,2))
    print('UA total W/K',round(tot,1))
    print('--- ceiling insulation table (k_ins 0.05; ach 0.5; window panels off)')
    for t in (0,0.10,0.20,0.30):
        b=build(t_ins=t); print(' t',t,'UA',round(sum(b.values()),1),'ceiling',round(b['ceiling'],2))
    print('--- k_ins sensitivity at 0.20 m')
    for ki in (0.04,0.05,0.07,0.10):
        b=build(t_ins=0.2,k_ins=ki); print(' k',ki,'UA',round(sum(b.values()),1))
    print('--- measure: window panels and ACH')
    for ach in (0.3,0.5,1.0,1.5):
        for wp in (False,True):
            b=build(t_ins=0.2,ach=ach,window_panel=wp); print(' ach',ach,'panel',wp,'UA',round(sum(b.values()),1))
    ua=sum(build(t_ins=0.2).values())
    print('--- worked example UA',round(ua,2))
    Tin=15
    for Tout in (-10,-20,-30,-40):
        dT=Tin-Tout; Q=ua*dT
        row=[]
        for eta in (0.3,0.45,0.6):
            kg=Q*86400/(eta*hu_a01(0.2)*1e6); row.append(round(kg,1))
        print(' Tout',Tout,'dT',dT,'Q W',round(Q),'kg/day eta .3/.45/.6',row)
    print('--- season illustration: HDD K.day (ILLUSTRATIVE)')
    for hdd in (3000,4000,5000,6000):
        row=[]
        for eta in (0.3,0.45,0.6):
            kg=ua*hdd*86400/(eta*hu_a01(0.2)*1e6); row.append(round(kg))
        print(' HDD',hdd,'kg/season eta .3/.45/.6',row)
    # density of air-dry wood from FPL: rho ~ 1000*G*(1+u) (approximation, FPL Table 4-6 rows reproduced at 12 %)
    for G in (0.37,0.40,0.43,0.45):
        print(' G',G,'rho at 12 %',round(1000*G*1.12,1),' at u=25 %',round(1000*G*1.25,1))
    # check against FPL Table 4-6b 12 %, G=0.42 -> 29.4 lb/ft3
    assert abs(1000*0.42*1.12-29.4*16.0185)<2
    # hand-check assertions (independent arithmetic written out)
    assert abs(wall_net*(1/(0.2/0.11+0.15))-20.45)<0.01
    assert abs(AIR_WH*0.5*48-8.04)<0.01
    assert abs(sum(build(t_ins=0.2).values())-49.18)<0.01
    print('assertions pass')
