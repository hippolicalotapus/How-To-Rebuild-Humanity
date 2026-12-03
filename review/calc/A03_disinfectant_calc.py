"""A03 Ch2 disinfectant arithmetic. Run: python3 review/calc/A03_disinfectant_calc.py"""
targets=[(0.025,'wound irrigation (modified Dakin)'),(0.05,'routine surface'),(0.1,'sick-room/laundry'),(0.5,'body-fluid spill')]
stocks=[3.5,5.0,5.25,6.0,8.0,10.0,12.0]
print("Parts water per 1 part bleach = S/D - 1 ; mL bleach per 1000 mL FINAL = 1000*D/S")
print("D%  | "+" | ".join("S=%.2f%%"%s for s in stocks))
for D,n in targets:
    print("%.3f (%s)"%(D,n))
    print("   parts water: "+" | ".join("%.1f"%(s/D-1) for s in stocks))
    print("   mL bleach per L final: "+" | ".join("%.1f"%(1000*D/s) for s in stocks))
print("\nCheck of ORIGINAL Vol03 4.2 recipes (mL bleach added to 1000 mL water, 5% stock, volumes additive):")
for ml in (5,10,20,100):
    c=5.0*ml/(1000+ml)
    print(" %3d mL/L water -> %.4f%% = %.0f ppm"%(ml,c,c*1e4))
print(" Correct 0.5%% by final-volume: %.0f mL bleach + %.0f mL water = 1000 mL -> %.3f%%"%(100,900,5*100/1000))
print("\nPpm: ppm = % * 10000 :",[ (d,d*1e4) for d,_ in targets])
print("\nScaling label strength: 8%% stock needs %.3f x the 5%% volume; 6%%: %.3f; 10%%: %.3f"%(5/8,5/6,5/10))
print("\nWeak (aged) bleach: stock fraction f of label -> multiply bleach volume by 1/f")
for f in (1,0.8,0.67,0.5,0.33): print(" f=%.2f -> x%.2f"%(f,1/f))
print("\nCalcium hypochlorite powder g per L water = D/S*1000 (S as % available chlorine, w/w)")
for S in (35,65,70):
    print(" S=%d%%: "%S+", ".join("%.3f%%:%.2f g"%(D,D/S*1000) for D,_ in targets))
print("\nSpoons: US tsp 4.93 mL, metric 5 mL; US tbsp 14.79 mL, metric 15; AU tbsp 20")
for ml in (5,10,20,100): print(" %3d mL = %.2f US tsp = %.2f US tbsp = %.2f metric tbsp"%(ml,ml/4.929,ml/14.79,ml/15))
print("\nBucket mixes with 5% bleach, final volume V (L): mL bleach = V*1000*D/5")
for V in (5,10,20):
    print(" V=%d L: "%V+", ".join("%.3f%%: %d mL"%(D,V*1000*D/5) for D,_ in targets))
print("\nAlcohol: mL stock per 1000 mL FINAL = 1000*Ct/Cs (top up with water in the flask)")
for Cs in (99.8,96,95,70):
    print(" stock %.1f%%: "%Cs+", ".join("%d%%:%.1f mL"%(Ct,1000*Ct/Cs) if Ct<=Cs else "%d%%: impossible"%Ct for Ct in (60,70,75,80)))
print(" WHO form I check: 80/96*1000 = %.1f (WHO 833.3); form II: 75/99.8*1000 = %.1f (WHO 751.5)"%(8e4/96,7.5e4/99.8))
print(" WHO peroxide 3%% -> 0.125%%: %.1f mL/L (WHO 41.7); glycerol 98%% -> 1.45%%: %.1f mL/L (WHO 14.5)"%(0.125/3*1000,1.45/98*1000))
print(" Vodka 40%%: max achievable is %.0f%% (cannot reach 60%%)"%40)
print(" Original 2:1 mix of 95%% ethanol: %.1f%% nominal; 99%% IPA: %.1f%%"%(95*2/3,99*2/3))
print("\nStock budget: 5%% bleach per day for a sick-room: 10 L at 0.1%% -> %.0f mL; 2 L at 0.5%% -> %.0f mL; 5 L at 0.05%% -> %.0f mL; total %.0f mL/day = %.1f L/week"%(
 10e3*.1/5, 2e3*.5/5, 5e3*.05/5, 10e3*.1/5+2e3*.5/5+5e3*.05/5, 7*(10e3*.1/5+2e3*.5/5+5e3*.05/5)/1000))
