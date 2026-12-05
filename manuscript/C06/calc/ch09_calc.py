# C06 ch09 arithmetic. All inputs are assumptions printed as such.
# 1. Expected casualties scaled from Chelyabinsk ratio (assumption: ~1,500 injured, city ~1.1 million)
inj, pop = 1500, 1_100_000
r = inj/pop
print("Chelyabinsk injured fraction: %.5f (%.3f%%)" % (r, r*100))
for n in (50, 500, 5000):
    print("community %5d -> expected injured at that ratio %.1f" % (n, n*r))
print("NOTE: ratio is for one far airburst; near a burst it is far higher; do not plan on it.")
# 2. Cooling water for burns: assumed 20 min per burn at assumed 1 L/min trickle
for burns in (1, 3, 5):
    print("burns %d x 20 min x 1 L/min = %d L" % (burns, burns*20*1))
# 3. Water for care: assumed 3 L/person/day drinking+care for injured, 7 days, N injured
for n in (1, 5, 10):
    print("injured %2d x 3 L x 7 d = %d L" % (n, n*3*7))
# 4. Rubble: carriers and rest. 4 carriers per adult stretcher; relief 2 sets -> people
print("stretcher team: 4 carriers + 4 relief = 8 people per stretcher for long carry")
# 5. Watch rota for one person needing hourly checks for 24 h, 2-hour watches
hours=24; watch=2
print("checks every hour for %d h = %d checks; watches of %d h = %d watchkeepers-shifts" % (hours, hours, watch, hours//watch))
# 6. Dressing stock: 5 wounds x change every 24 h x 7 days, 2 pads each
print("dressing pads: 5 wounds x 7 days x 2 = %d" % (5*7*2))
# 7. Rule of palm: palm incl. fingers ~1% body surface (assumption); 18 palms ~ 18%
for p in (5,10,18):
    print("%d palm-areas ~ %d%% body surface (assumed rule)" % (p,p))
# 8. Crush clock: hours trapped, assumed alert thresholds
for h in (1,2,4,6):
    print("trapped %d h -> treat as crush risk if >= 1 h (assumed)" % h, h>=1)
# 9. Hearing: delay of blast vs flash irrelevant; ear check: whisper test at 1 m (assumed)
print("done")
