"""A07 Ch1B trigonometry calculations. Run: python3 review/calc/A07_trig_calc.py
Independent of tables: uses math module for 'true' values, and a hand-method simulation
(5-decimal rounding at every step) to show what a person with pen and paper obtains."""
from math import sin, cos, tan, radians, degrees, atan, sqrt, pi, asin, acos
ok=lambda c,m: print(("PASS " if c else "FAIL ")+m) or (c or exit(1))

# T1: original 5-degree table
orig={0:(0,1,0),5:(.0872,.9962,.0875),10:(.1736,.9848,.1763),15:(.2588,.9659,.2679),20:(.3420,.9397,.3640),
25:(.4226,.9063,.4663),30:(.5,.8660,.5774),35:(.5736,.8192,.7002),40:(.6428,.7660,.8391),45:(.7071,.7071,1.0),
50:(.7660,.6428,1.1918),55:(.8192,.5736,1.4281),60:(.8660,.5,1.7321),65:(.9063,.4226,2.1445),70:(.9397,.3420,2.7475),
75:(.9659,.2588,3.7321),80:(.9848,.1736,5.6713),85:(.9962,.0872,11.430)}
bad=[]
for a,(s,c,t) in orig.items():
    r=radians(a)
    if abs(round(sin(r),4)-s)>1e-9: bad.append(("sin",a,s,round(sin(r),4)))
    if abs(round(cos(r),4)-c)>1e-9: bad.append(("cos",a,c,round(cos(r),4)))
    tt=round(tan(r),4 if a<85 else 3)
    if abs(tt-t)>1e-9: bad.append(("tan",a,t,tt))
print("T1 original table mismatches:",bad)
ok(not bad,"all 54 entries of original 5-degree table reproduce at stated rounding")

# T2: linear interpolation error, 5-degree step
print("\nT2 interpolation error (5-degree table, 4-place entries)")
def interp(f,a,x,h=5):
    lo=a; hi=a+h; fl=round(f(radians(lo)),4); fh=round(f(radians(hi)),4)
    return fl+(x-lo)/h*(fh-fl)
mx={"sin":0,"cos":0,"tan":0}
for name,f in (("sin",sin),("cos",cos),("tan",tan)):
    lim=70 if name=="tan" else 90
    worst=(0,0)
    for x10 in range(0,lim*10):
        x=x10/10; lo=int(x//5*5)
        if lo+5>lim: continue
        e=abs(interp(f,lo,x)-f(radians(x)))
        if e>worst[0]: worst=(e,x)
    print(" %s worst abs error (0-%d deg) %.5f at %.1f deg"%(name,lim,*worst))
    mx[name]=worst[0]
ok(mx["sin"]<0.0011 and mx["cos"]<0.0011,"sin, cos interpolation error < 0.0011 (original says under 0.001 plus rounding)")
print(" bound h^2/8 with h=5 deg in rad: %.5f"%((radians(5)**2)/8))
# tan relative error above 70
for x in (72.5,77.5,82.5):
    lo=int(x//5*5); v=interp(tan,lo,x); t=tan(radians(x)); print(" tan %.1f interp %.4f true %.4f rel err %.2f%%"%(x,v,t,(v-t)/t*100))
# original worked examples
ok(abs((0.5736+0.4*(0.6428-0.5736))-0.60128)<1e-5 and abs(sin(radians(37))-0.60182)<1e-5,"sin 37: 0.6013 interp, true 0.6018")
ok(round(0.3420+0.4*(0.4226-0.3420),4)==0.3742 and round(sin(radians(22)),4)==0.3746,"Ex.4.5 sin22 0.3742 vs true 0.3746")

# T3: building sine table from scratch with 5-decimal hand rounding
print("\nT3 sine table by recurrence")
x=radians(1)
s1=round(x-x**3/6,7); c1=round(1-x*x/2+x**4/24,7)
print(" 1 deg rad=%.7f  sin1 series=%.7f true=%.7f  cos1 series=%.7f true=%.7f"%(x,s1,sin(x),c1,cos(x)))
ok(abs(round(x-x**3/6,7)-0.0174524)<1e-7,"sin 1deg = 0.0174524 (x - x^3/6)")
ok(round(1-x*x/2,5)==0.99985,"cos 1deg = 0.99985 (original)")
def recur(dec, c2, start=s1):
    s=[0.0, round(start,dec)]
    for n in range(1,90):
        s.append(round(2*c2*s[n]-s[n-1],dec))
    return s
for dec in (5,6,7):
    c2=round(cos(x),dec)
    s=recur(dec,c2)
    errs=[(abs(s[n]-sin(radians(n))),n) for n in range(91)]
    w=max(errs)
    print(" %d-decimal arithmetic, cos1=%s: worst error %.2e at %d deg; sin30=%s (exact .5), sin60=%s (true %.7f), sin90=%s"%(dec,c2,w[0],w[1],s[30],s[60],sin(radians(60)),s[90]))
    mism=sum(1 for n in range(91) if round(s[n],4)!=round(sin(radians(n)),4))
    print("   -> entries differing from true value at 4 d.p.: %d of 91; first at %s"%(mism,next((n for n in range(91) if round(s[n],4)!=round(sin(radians(n)),4)),None)))
    print("   -> error at 10,20,30,45,60 deg:", ["%.1e"%abs(s[n]-sin(radians(n))) for n in (10,20,30,45,60)])
# using the original's cos1=0.99985 (5 d.p.)
s=recur(5,0.99985,0.01745)
print(" Original constants cos1=0.99985, sin1=0.01745 (5 d.p.): sin30=%.5f sin45=%.5f sin60=%.5f sin90=%.5f"%(s[30],s[45],s[60],s[90]))
print("  worst error over 0..90: %.5f"%max(abs(s[n]-sin(radians(n))) for n in range(91)))
# first terms by hand
print(" sin2 by recurrence (cos1=.99985, sin1=.0174524): %.6f true %.6f"%(2*.99985*.0174524,sin(radians(2))))
ok(abs(2*.99985*.0174524-0.034899)<1e-6,"sin 2deg = 0.034899 (original)")
print(" sin3 small angle 3deg: x=%.5f true %.5f"%(radians(3),sin(radians(3))))
ok(round(radians(3),5)==0.05236 and round(sin(radians(3)),5)==0.05234,"sin3 ~0.05236 true 0.05234")
# corrected cos with x^4 term
print(" cos1 true %.7f; 1-x^2/2 = %.7f; error %.1e"%(cos(x),1-x*x/2,cos(x)-(1-x*x/2)))

# T4: half-angle
print("\nT4 half-angle ladder from sin30/cos30")
c=sqrt(3)/2; ang=30.0
for k in range(5):
    ang/=2; c=sqrt((1+c)/2); s=sqrt(1-c*c)
    print(" %.4f deg: sin=%.6f true %.6f"%(ang,s,sin(radians(ang))))
print(" sin15 original: sqrt((1-0.8660)/2)=%.5f true %.5f"%(sqrt((1-.8660)/2),sin(radians(15))))
ok(round(sqrt((1-.9659)/2),4)==0.1306 and round(sin(radians(7.5)),4)==0.1305,"Ex 4: 0.1306 vs 0.1305")

# T5: full 1-degree table (sin, cos, tan) 0..90
print("\nT5 1-degree table (4 d.p.; tan to 4 d.p. up to 75 then 3 d.p.)")
rows=[]
for a in range(0,91):
    r=radians(a)
    t="-" if a==90 else ("%.4f"%tan(r) if a<=75 else ("%.3f"%tan(r) if a<=84 else "%.2f"%tan(r)))
    rows.append((str(a),"%.4f"%sin(r),"%.4f"%cos(r),t))
for a,s_,c_,t in rows[:0]: print(" %2d %s %s %s"%(a,s_,c_,t))
ok(all(abs(sin(radians(a))**2+cos(radians(a))**2-1)<1e-12 for a in range(91)),"sin^2+cos^2=1 all 91 rows")
open("review/calc/A07_trig_table_1deg.csv","w").write("deg,sin,cos,tan\n"+"\n".join(",".join(r) for r in rows)+"\n")

# T6: worked examples in original
print("\nT6 original worked examples")
h=15*tan(radians(35)); print(" tree: 15*tan35=%.3f ; +1.7=%.2f"%(h,h+1.7)); ok(round(h,2)==10.50 and round(h+1.7,1)==12.2,"tree 12.2 m")
print(" 6/12 pitch: %.2f deg"%degrees(atan(.5))); ok(round(degrees(atan(.5)),1)==26.6,"26.6 deg")
w=40*tan(radians(50)); print(" river: %.2f"%w); ok(round(w,1)==47.7,"47.7 m")
# roof table
print(" roof pitches:")
for r in (4,6,8,9,12):
    print("  %d in 12: %.2f deg factor %.4f"%(r,degrees(atan(r/12)),sqrt(1+(r/12)**2)))
ok([round(degrees(atan(r/12)),1) for r in (4,6,8,9,12)]==[18.4,26.6,33.7,36.9,45.0],"roof angles")
ok([round(sqrt(1+(r/12)**2),3) for r in (4,6,8,9,12)]==[1.054,1.118,1.202,1.25,1.414],"roof factors")
print(" 12 ft at 8/12: %.3f ft"%(12*sqrt(1+(8/12)**2)))
# exercises
print(" Ex1 %.2f ; Ex2 angle %.2f slope %.3f ; Ex3 %.1f"%(60*sin(radians(40)),degrees(atan(.2)),sqrt(36+1.44),50/tan(radians(20))))
ok(round(60*sin(radians(40)),1)==38.6 and round(degrees(atan(.2)),1)==11.3 and round(sqrt(37.44),2)==6.12 and round(50/tan(radians(20)))==137,"exercises 1-3")

# T7: inverse - angle from ratio by table interpolation; also slope conversions
print("\nT7 small-angle and slope")
for d in (1,2,3,5,10,15):
    r=radians(d); print(" %2d deg: x=%.5f sin=%.5f tan=%.5f  x-sin rel %.3f%%  tan-x rel %.3f%%"%(d,r,sin(r),tan(r),(r-sin(r))/sin(r)*100,(tan(r)-r)/r*100))
print(" arc of 1 rad %.4f deg; 1/57.2958 -> %.5f rad per deg"%(degrees(1),1/degrees(1)))
# mil/1-in-60: 1 degree at 57.3 units
print(" 1 degree subtends %.3f m at 57.3 m; %.3f m at 100 m"%(57.3*tan(radians(1)),100*tan(radians(1))))
# T8: law of sines/cosines worked example: field triangle a=120 b=95 C=52
a,b,C=120.0,95.0,52.0
c=sqrt(a*a+b*b-2*a*b*cos(radians(C)))
A=degrees(asin(a*sin(radians(C))/c)); B=180-C-A
print("\nT8 triangle a=120 b=95 C=52: c=%.3f A=%.2f B=%.2f"%(c,A,B))
print(" check law of cosines for B: %.2f"%degrees(acos((a*a+c*c-b*b)/(2*a*c))))
# split method
h=b*sin(radians(C)); print(" split: height from vertex = b sin C = %.3f ; foot dist = b cos C = %.3f ; other = %.3f"%(h,b*cos(radians(C)),a-b*cos(radians(C))))
print(" c via split: %.3f"%sqrt(h*h+(a-b*cos(radians(C)))**2))
# T9: height by two sightings (inaccessible base)
d=30.0; a1,a2=30.0,45.0   # from far point 30 m behind at 30deg, near point 45deg
H=d/(1/tan(radians(a1))-1/tan(radians(a2)))
print("\nT9 inaccessible base: 30 m baseline, 30 and 45 deg: H=%.3f ; dist to base from near point=%.3f"%(H,H/tan(radians(a2))))
# error propagation tree height: angle error 1 deg
for ang in (20,35,45,60):
    d0=15.0; h0=d0*tan(radians(ang)); dh=d0*(tan(radians(ang+1))-tan(radians(ang)))
    print(" angle %d: h=%.2f ; +1deg changes by %.2f m (%.1f%%); dist error 0.15 m (1%%) changes by %.2f"%(ang,h0,dh,dh/h0*100,h0*0.01))

# T10: recommended method: recurrence 0..45 only, then fold using cos = sqrt(1-sin^2)
print("\nT10 recommended: recurrence to 45 deg only, fold to 90 by sin(90-n)=cos n=sqrt(1-sin^2 n)")
for dec in (6,7,8):
    c2=round(cos(x),dec); s=recur(dec,c2,round(sin(x),dec))[:46]
    full=list(s)+[None]*45
    for n in range(0,46):
        full[90-n]=round(sqrt(1-s[n]**2),dec)
    errs=max((abs(full[n]-sin(radians(n))),n) for n in range(91))
    mism=[n for n in range(91) if round(full[n],4)!=round(sin(radians(n)),4)]
    print(" %d d.p.: worst error %.1e at %d deg; 4-d.p. mismatches %d %s; sin45=%s (exact 0.7071068)"%(dec,errs[0],errs[1],len(mism),mism[:12],full[45]))
    if dec==7: ok(len(mism)<=3,"7-d.p. fold method gives <=3 entries off by 1 in 4th place")
# anchor check: sin45 from recurrence vs exact
for dec in (7,8):
    c2=round(cos(x),dec); s=recur(dec,c2,round(sin(x),dec))
    print(" %d d.p. drift at 30: %.1e, at 45: %.1e"%(dec,s[30]-0.5,s[45]-sqrt(2)/2))
