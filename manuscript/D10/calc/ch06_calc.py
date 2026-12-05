# D10 ch06 calculations: lens and mirror arithmetic, magnifiers, telescopes, microscopes, grinding.
# Run: python3 ch06_calc.py   Standard library only. Refractive indices and abrasive data are recalled: [UNVERIFIED].
import math
def thin(f,u):            # 1/v + 1/u = 1/f (real-is-positive), returns v
    return 1/(1/f-1/u)
print("Section 1: thin lens 1/f = 1/u + 1/v (distances positive for real object and real image), m = -v/u")
for f in (50.0,100.0,250.0):
    for u in sorted({1000.0,300.0,150.0,2*f,1.5*f}):
        if u<=f: continue
        v=thin(f,u); print(f" f {f:6.1f} u {u:7.1f} -> v {v:8.1f} m {-v/u:7.3f}")
print(" object at 2f: v = 2f, m = -1 (life size)  [check]", thin(100,200))
print("Section 2: lensmaker's equation 1/f = (n-1)(1/R1 - 1/R2); biconvex symmetric R, f = R/(2(n-1)); plano-convex f = R/(n-1)")
for n in (1.45,1.50,1.52,1.60):
    print(f" n {n}: symmetric biconvex f/R = {1/(2*(n-1)):.3f}; plano-convex f/R = {1/(n-1):.3f}")
for f,n in ((100.0,1.52),(250.0,1.52),(1000.0,1.52)):
    print(f" f {f} mm n {n}: biconvex R = {2*(n-1)*f:.1f} mm; plano-convex R = {(n-1)*f:.1f} mm")
print(" power in dioptres P = 1000/f(mm):", {f:round(1000/f,2) for f in (1000,500,333.3,285.7,250,100,50)})
print("Section 3: magnifier (simple microscope): M = 250/f (image at infinity), 250/f + 1 (image at 250 mm)")
for f in (100,50,25,12.5,10,5):
    print(f" f {f:6.1f} mm: P {1000/f:5.1f} D; M infinity {250/f:5.1f}x; M near point {250/f+1:5.1f}x")
for P in (+1.0,+2.0,+3.5,+4.0):
    f=1000/P; print(f" reading glass +{P} D: f {f:.0f} mm, 250/f = {250/f:.2f}x")
print("Section 4: ball lens f = nD/(4(n-1)) from centre (library pass-3 addendum C12); back focal distance = f - D/2")
for n in (1.5,1.52):
    for D in (3.0,2.0,1.0,0.5):
        f=n*D/(4*(n-1)); print(f" n {n} D {D} mm: f {f:.3f} mm ({f/D:.3f} D); M = {250/f:.0f}x; working distance {f-D/2:.3f} mm")
print("Section 5: refracting telescope (two positive lenses): M = f_obj/f_eye; length = f_obj + f_eye; exit pupil = D_obj/M; field")
for fo,fe,D in ((1000,25,50),(1000,12.5,50),(600,40,50),(1500,25,60),(500,10,40)):
    M=fo/fe; print(f" fo {fo} fe {fe} D {D}: M {M:.0f}x, tube {fo+fe} mm, exit pupil {D/M:.2f} mm, f-ratio f/{fo/D:.1f}, rule-of-thumb ceiling 2x per mm of aperture {2*D}x [UNVERIFIED], Dawes limit {116/D:.2f} arcsec, field for 50-deg eyepiece {50/M:.2f} deg")
print(" Galilean (positive objective, negative eyepiece): length = fo - |fe|")
for fo,fe in ((300,-60),(200,-50)):
    print(f"  fo {fo} fe {fe}: M {fo/-fe:.1f}x tube {fo+fe} mm (upright image)")
print(" light gathering vs eye with 7 mm pupil: (D/7)^2")
for D in (25,50,60,100):
    print(f"  D {D} mm: {(D/7)**2:.1f} times the eye; limiting-magnitude gain {5*math.log10(D/7):.1f} mag [UNVERIFIED rule]")
print("Section 6: compound microscope: M = (L/f_obj)(250/f_eye) with L tube length between focal points (or 160 mm nominal) ; or M_obj x M_eye")
for fo,fe,L in ((16.0,25.0,160.0),(4.0,25.0,160.0),(8.0,12.5,160.0),(4.0,12.5,160.0)):
    Mo=L/fo; Me=250/fe
    print(f" f_obj {fo} mm f_eye {fe} mm L {L}: Mobj {Mo:.0f}x Meye {Me:.0f}x total {Mo*Me:.0f}x")
print(" resolution d = 0.61 lambda/NA (lambda 0.55 um); useful magnification 500..1000 NA (library P3.6.1)")
for NA in (0.10,0.25,0.65,1.25):
    print(f"  NA {NA}: d {0.61*0.55/NA:.2f} um; useful {500*NA:.0f} to {1000*NA:.0f}x")
print(" simple lens aperture: a bead of D 1 mm in air has NA at most about 0.5 (stops); resolution estimate 0.61*0.55/0.5 = %.2f um"%(0.61*0.55/0.5))
print("Section 7: sizes of the field of view and a measurement scale (eyepiece graticule calibrated by a ruled stage scale)")
print(" field diameter = FN / M_obj :", {(fn,mo):round(fn/mo,2) for fn in (18,) for mo in (4,10,40,100)}, "mm")
print(" graticule calibration: 100 graticule divisions cover 0.74 mm of stage scale -> 1 div =", 0.74/100*1000, "um [example data]")
print("Section 8: solar image and pinhole (SAFE projection only) - Sun diameter angle 0.533 deg [UNVERIFIED 0.53]")
ang=math.radians(0.533)
for f in (100,500,1000,1500):
    print(f" objective f {f} mm: image of Sun {f*ang:.2f} mm across; with eyepiece projection magnified")
print(" pinhole camera: image size 9.3 mm per metre of distance; 1 m pinhole-to-screen gives", round(1000*ang,2), "mm")
print(" energy: a 50 mm lens collects (25 mm)^2 pi = %.0f mm2 of sunlight; at 1000 W/m2 [UNVERIFIED] = %.2f W; focused to a spot it ignites paper" % (math.pi*25**2, 1000*math.pi*0.025**2))
print(" focussed power through an optical tube to the eye at 50 mm, f 1000, eyepiece 25: exit pupil 1 mm still carries %.2f W; the retina burns in under a second [UNVERIFIED]" % (1000*math.pi*0.025**2))
print("Section 9: mirror arithmetic: f = R/2 ; parabola depth (sagitta) s = r^2/(4f) ; sphere s = R - sqrt(R^2-r^2)")
for D,f in ((100,800),(150,1200),(200,1000)):
    r=D/2; R=2*f; s_sph=R-math.sqrt(R*R-r*r); s_par=r*r/(4*f); print(f" mirror D {D} f {f}: sphere sag {s_sph:.4f} mm; parabola sag {s_par:.4f} mm; difference {(s_sph-s_par)*1000:.2f} um; f/{f/D:.0f}")
print(" the sphere-to-parabola sag difference above is to be compared with 0.55 um (one wavelength) and 0.14 um (quarter wave): at f/8 a sphere is within about a wavelength")
print("Section 10: sag for grinding a lens: sag of a surface radius R over aperture radius r : s = R - sqrt(R^2 - r^2)")
for R,D in ((100,25),(150,50),(300,50),(500,60)):
    r=D/2; print(f" R {R} D {D}: sag {R-math.sqrt(R*R-r*r):.3f} mm  (approx r^2/2R {r*r/2/R:.3f})")
print(" lens glass volume removed per face by spherical cap: V = pi s (3 r^2 + s^2)/6")
for R,D in ((100,25),(300,50)):
    r=D/2; s=R-math.sqrt(R*R-r*r); V=math.pi*s*(3*r*r+s*s)/6; print(f"  R {R} D {D}: s {s:.3f} mm cap volume {V:.0f} mm3 = {V*2.5e-3:.2f} g at 2.5 g/cm3")
print("Section 11: grinding stages - abrasive sizes and the depth of previous pits (rule: remove 3x the pit depth) [UNVERIFIED sizes]")
stages=[("coarse sand/carborundum 80 grit",180,90),("120 grit",125,60),("220 grit",63,30),("400 grit",23,12),("600 grit / fine emery",15,7),("polish rouge/cerium oxide",1,0.3)]
for nm,grain,pit in stages:
    print(f"  {nm}: grain about {grain} um, expected pit depth about {pit} um; next stage must remove >= {3*pit:.0f} um")
print(" time estimate: removal depth/grind rate; at 5 um/min -> ", [round(d/5,1) for d in (270,180,90,36,21)], "min per stage [rate UNVERIFIED]")
print("Section 12: testing: focal length by distant object, by 'two-position' (Bessel) method f = (D^2 - d^2)/(4D)")
D,d=1000.0,200.0
print(f"  D {D} d {d}: f = {(D*D-d*d)/(4*D):.1f} mm")
print(" focal length by sun/far object: image distance v ~ f. Error when object at u: f = u v/(u+v); u=20 m v=100.5: f =", round(20000*100.5/(20000+100.5),3))
print(" Newton rings: ring radius r_m = sqrt(m lambda R); fringe spacing in sag lambda/2 = 0.275 um; for R 100 mm m=1 r = %.3f mm" % math.sqrt(1*0.55e-3*100))
for dr in (1,2,3,5):
    print(f"  {dr} fringes of departure from a test plate = {dr*0.275:.2f} um of sag error")
print("Section 13: aberrations: chromatic (crown glass V about 60 [UNVERIFIED]) focal spread f/V; spherical aperture rule f-ratio")
for f,V in ((1000,60),(1000,30)):
    print(f"  f {f} V {V}: colour focal spread about {f/V:.1f} mm")
print(" single-lens objectives are normally run at long f-ratio (f/15 to f/20 or more) to hold colour blur down [UNVERIFIED]; 1000 mm on 50 mm is f/20")
print("Section 14: spectacle sorting - dioptre from focal length by projection (window image): P = 1000/f(mm)")
for f in (1000,500,333,250,200,100):
    print(f"  image of window at f {f} mm -> {1000/f:.2f} D")

print("Section 15: the +3.5 D claim: a lens of power P viewed at 250 mm gives M = P/4 (f in m, 0.25 m near point)")
for P in (3.5,10,16,20):
    print(f"  +{P} D: f {1000/P:.0f} mm, M = {P/4:.2f}x")
print(" so a 3-4x magnifier needs +12 to +16 D, f 60 to 80 mm; library pass-3 addendum P3.6.5 (+3.5 D ~ 3-4x) does not match this arithmetic")
