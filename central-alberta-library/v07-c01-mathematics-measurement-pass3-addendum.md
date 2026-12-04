# Volume 7, Chapter 1 — Pass 3 Addendum
## Mathematics, Measurement & Surveying: printed tables, navigation, error control, extra field methods

> **Status.** Companion to `book/v07-c01-mathematics-measurement.md` (pass 2, already near its length cap). Read the main chapter first; section letters here (A–K) add to its Parts 1–9. Everything numeric below was recomputed by machine before being written, and every worked example was re-checked by hand.

---

## Verification report on pass 2 (what was re-checked)

All worked examples, exercise answers and tables in the main chapter were recomputed: multiplication/division, casting out nines, the squares/roots/reciprocals table, the quarter-square rule, quadratics, Pythagorean examples, the sine/cosine/tangent table (every row), sin 1° and the recurrence, the logarithm derivations of 2, 3, 5, 7, the slide-rule positions, pendulum lengths, the unequal-balance exercise, the levelling table, the full traverse (closing error 0.73 m, 1 in 580; adjusted corners; shoelace area 11,000 m² = 1.10 ha), Heron, offsets and roof-pitch factors. **No arithmetic errors were found.** Three clarifications worth knowing:

1. The metric "chain" in Part 7.1 (100 links of 20 cm = 20 m) is a convenience. Surviving old survey records use **Gunter's chain**: 66 ft = 20.117 m, 100 links of 0.2012 m. Ten square chains = exactly one acre (4,047 m²), which is why acres were defined that way.
2. Polaris gives latitude only to about ±1° (it circles the true pole by under 1°); see Section E.
3. The tolerance "10 mm × √km" for a level loop (Part 7.5) is for careful work; rough work with a water level may reasonably allow 30 mm × √km.

---

## A. A printed four-figure logarithm table (1.00 – 9.99)

*Closes the open item from pass 2.* Entries are the decimal part (mantissa) of log₁₀ n, written as four digits: the entry **5403** means 0.5403. Row = first two digits of n (e.g. 3.4), column = third digit (e.g. 7 → 3.47). Copy this table in durable ink; check any entry with log 2 = 0.3010, log 3 = 0.4771, log 5 = 0.6990, log 7 = 0.8451.

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1.0** | 0000 | 0043 | 0086 | 0128 | 0170 | 0212 | 0253 | 0294 | 0334 | 0374 |
| **1.1** | 0414 | 0453 | 0492 | 0531 | 0569 | 0607 | 0645 | 0682 | 0719 | 0755 |
| **1.2** | 0792 | 0828 | 0864 | 0899 | 0934 | 0969 | 1004 | 1038 | 1072 | 1106 |
| **1.3** | 1139 | 1173 | 1206 | 1239 | 1271 | 1303 | 1335 | 1367 | 1399 | 1430 |
| **1.4** | 1461 | 1492 | 1523 | 1553 | 1584 | 1614 | 1644 | 1673 | 1703 | 1732 |
| **1.5** | 1761 | 1790 | 1818 | 1847 | 1875 | 1903 | 1931 | 1959 | 1987 | 2014 |
| **1.6** | 2041 | 2068 | 2095 | 2122 | 2148 | 2175 | 2201 | 2227 | 2253 | 2279 |
| **1.7** | 2304 | 2330 | 2355 | 2380 | 2405 | 2430 | 2455 | 2480 | 2504 | 2529 |
| **1.8** | 2553 | 2577 | 2601 | 2625 | 2648 | 2672 | 2695 | 2718 | 2742 | 2765 |
| **1.9** | 2788 | 2810 | 2833 | 2856 | 2878 | 2900 | 2923 | 2945 | 2967 | 2989 |
| **2.0** | 3010 | 3032 | 3054 | 3075 | 3096 | 3118 | 3139 | 3160 | 3181 | 3201 |
| **2.1** | 3222 | 3243 | 3263 | 3284 | 3304 | 3324 | 3345 | 3365 | 3385 | 3404 |
| **2.2** | 3424 | 3444 | 3464 | 3483 | 3502 | 3522 | 3541 | 3560 | 3579 | 3598 |
| **2.3** | 3617 | 3636 | 3655 | 3674 | 3692 | 3711 | 3729 | 3747 | 3766 | 3784 |
| **2.4** | 3802 | 3820 | 3838 | 3856 | 3874 | 3892 | 3909 | 3927 | 3945 | 3962 |
| **2.5** | 3979 | 3997 | 4014 | 4031 | 4048 | 4065 | 4082 | 4099 | 4116 | 4133 |
| **2.6** | 4150 | 4166 | 4183 | 4200 | 4216 | 4232 | 4249 | 4265 | 4281 | 4298 |
| **2.7** | 4314 | 4330 | 4346 | 4362 | 4378 | 4393 | 4409 | 4425 | 4440 | 4456 |
| **2.8** | 4472 | 4487 | 4502 | 4518 | 4533 | 4548 | 4564 | 4579 | 4594 | 4609 |
| **2.9** | 4624 | 4639 | 4654 | 4669 | 4683 | 4698 | 4713 | 4728 | 4742 | 4757 |
| **3.0** | 4771 | 4786 | 4800 | 4814 | 4829 | 4843 | 4857 | 4871 | 4886 | 4900 |
| **3.1** | 4914 | 4928 | 4942 | 4955 | 4969 | 4983 | 4997 | 5011 | 5024 | 5038 |
| **3.2** | 5051 | 5065 | 5079 | 5092 | 5105 | 5119 | 5132 | 5145 | 5159 | 5172 |
| **3.3** | 5185 | 5198 | 5211 | 5224 | 5237 | 5250 | 5263 | 5276 | 5289 | 5302 |
| **3.4** | 5315 | 5328 | 5340 | 5353 | 5366 | 5378 | 5391 | 5403 | 5416 | 5428 |
| **3.5** | 5441 | 5453 | 5465 | 5478 | 5490 | 5502 | 5514 | 5527 | 5539 | 5551 |
| **3.6** | 5563 | 5575 | 5587 | 5599 | 5611 | 5623 | 5635 | 5647 | 5658 | 5670 |
| **3.7** | 5682 | 5694 | 5705 | 5717 | 5729 | 5740 | 5752 | 5763 | 5775 | 5786 |
| **3.8** | 5798 | 5809 | 5821 | 5832 | 5843 | 5855 | 5866 | 5877 | 5888 | 5899 |
| **3.9** | 5911 | 5922 | 5933 | 5944 | 5955 | 5966 | 5977 | 5988 | 5999 | 6010 |
| **4.0** | 6021 | 6031 | 6042 | 6053 | 6064 | 6075 | 6085 | 6096 | 6107 | 6117 |
| **4.1** | 6128 | 6138 | 6149 | 6160 | 6170 | 6180 | 6191 | 6201 | 6212 | 6222 |
| **4.2** | 6232 | 6243 | 6253 | 6263 | 6274 | 6284 | 6294 | 6304 | 6314 | 6325 |
| **4.3** | 6335 | 6345 | 6355 | 6365 | 6375 | 6385 | 6395 | 6405 | 6415 | 6425 |
| **4.4** | 6435 | 6444 | 6454 | 6464 | 6474 | 6484 | 6493 | 6503 | 6513 | 6522 |
| **4.5** | 6532 | 6542 | 6551 | 6561 | 6571 | 6580 | 6590 | 6599 | 6609 | 6618 |
| **4.6** | 6628 | 6637 | 6646 | 6656 | 6665 | 6675 | 6684 | 6693 | 6702 | 6712 |
| **4.7** | 6721 | 6730 | 6739 | 6749 | 6758 | 6767 | 6776 | 6785 | 6794 | 6803 |
| **4.8** | 6812 | 6821 | 6830 | 6839 | 6848 | 6857 | 6866 | 6875 | 6884 | 6893 |
| **4.9** | 6902 | 6911 | 6920 | 6928 | 6937 | 6946 | 6955 | 6964 | 6972 | 6981 |
| **5.0** | 6990 | 6998 | 7007 | 7016 | 7024 | 7033 | 7042 | 7050 | 7059 | 7067 |
| **5.1** | 7076 | 7084 | 7093 | 7101 | 7110 | 7118 | 7126 | 7135 | 7143 | 7152 |
| **5.2** | 7160 | 7168 | 7177 | 7185 | 7193 | 7202 | 7210 | 7218 | 7226 | 7235 |
| **5.3** | 7243 | 7251 | 7259 | 7267 | 7275 | 7284 | 7292 | 7300 | 7308 | 7316 |
| **5.4** | 7324 | 7332 | 7340 | 7348 | 7356 | 7364 | 7372 | 7380 | 7388 | 7396 |
| **5.5** | 7404 | 7412 | 7419 | 7427 | 7435 | 7443 | 7451 | 7459 | 7466 | 7474 |
| **5.6** | 7482 | 7490 | 7497 | 7505 | 7513 | 7520 | 7528 | 7536 | 7543 | 7551 |
| **5.7** | 7559 | 7566 | 7574 | 7582 | 7589 | 7597 | 7604 | 7612 | 7619 | 7627 |
| **5.8** | 7634 | 7642 | 7649 | 7657 | 7664 | 7672 | 7679 | 7686 | 7694 | 7701 |
| **5.9** | 7709 | 7716 | 7723 | 7731 | 7738 | 7745 | 7752 | 7760 | 7767 | 7774 |
| **6.0** | 7782 | 7789 | 7796 | 7803 | 7810 | 7818 | 7825 | 7832 | 7839 | 7846 |
| **6.1** | 7853 | 7860 | 7868 | 7875 | 7882 | 7889 | 7896 | 7903 | 7910 | 7917 |
| **6.2** | 7924 | 7931 | 7938 | 7945 | 7952 | 7959 | 7966 | 7973 | 7980 | 7987 |
| **6.3** | 7993 | 8000 | 8007 | 8014 | 8021 | 8028 | 8035 | 8041 | 8048 | 8055 |
| **6.4** | 8062 | 8069 | 8075 | 8082 | 8089 | 8096 | 8102 | 8109 | 8116 | 8122 |
| **6.5** | 8129 | 8136 | 8142 | 8149 | 8156 | 8162 | 8169 | 8176 | 8182 | 8189 |
| **6.6** | 8195 | 8202 | 8209 | 8215 | 8222 | 8228 | 8235 | 8241 | 8248 | 8254 |
| **6.7** | 8261 | 8267 | 8274 | 8280 | 8287 | 8293 | 8299 | 8306 | 8312 | 8319 |
| **6.8** | 8325 | 8331 | 8338 | 8344 | 8351 | 8357 | 8363 | 8370 | 8376 | 8382 |
| **6.9** | 8388 | 8395 | 8401 | 8407 | 8414 | 8420 | 8426 | 8432 | 8439 | 8445 |
| **7.0** | 8451 | 8457 | 8463 | 8470 | 8476 | 8482 | 8488 | 8494 | 8500 | 8506 |
| **7.1** | 8513 | 8519 | 8525 | 8531 | 8537 | 8543 | 8549 | 8555 | 8561 | 8567 |
| **7.2** | 8573 | 8579 | 8585 | 8591 | 8597 | 8603 | 8609 | 8615 | 8621 | 8627 |
| **7.3** | 8633 | 8639 | 8645 | 8651 | 8657 | 8663 | 8669 | 8675 | 8681 | 8686 |
| **7.4** | 8692 | 8698 | 8704 | 8710 | 8716 | 8722 | 8727 | 8733 | 8739 | 8745 |
| **7.5** | 8751 | 8756 | 8762 | 8768 | 8774 | 8779 | 8785 | 8791 | 8797 | 8802 |
| **7.6** | 8808 | 8814 | 8820 | 8825 | 8831 | 8837 | 8842 | 8848 | 8854 | 8859 |
| **7.7** | 8865 | 8871 | 8876 | 8882 | 8887 | 8893 | 8899 | 8904 | 8910 | 8915 |
| **7.8** | 8921 | 8927 | 8932 | 8938 | 8943 | 8949 | 8954 | 8960 | 8965 | 8971 |
| **7.9** | 8976 | 8982 | 8987 | 8993 | 8998 | 9004 | 9009 | 9015 | 9020 | 9025 |
| **8.0** | 9031 | 9036 | 9042 | 9047 | 9053 | 9058 | 9063 | 9069 | 9074 | 9079 |
| **8.1** | 9085 | 9090 | 9096 | 9101 | 9106 | 9112 | 9117 | 9122 | 9128 | 9133 |
| **8.2** | 9138 | 9143 | 9149 | 9154 | 9159 | 9165 | 9170 | 9175 | 9180 | 9186 |
| **8.3** | 9191 | 9196 | 9201 | 9206 | 9212 | 9217 | 9222 | 9227 | 9232 | 9238 |
| **8.4** | 9243 | 9248 | 9253 | 9258 | 9263 | 9269 | 9274 | 9279 | 9284 | 9289 |
| **8.5** | 9294 | 9299 | 9304 | 9309 | 9315 | 9320 | 9325 | 9330 | 9335 | 9340 |
| **8.6** | 9345 | 9350 | 9355 | 9360 | 9365 | 9370 | 9375 | 9380 | 9385 | 9390 |
| **8.7** | 9395 | 9400 | 9405 | 9410 | 9415 | 9420 | 9425 | 9430 | 9435 | 9440 |
| **8.8** | 9445 | 9450 | 9455 | 9460 | 9465 | 9469 | 9474 | 9479 | 9484 | 9489 |
| **8.9** | 9494 | 9499 | 9504 | 9509 | 9513 | 9518 | 9523 | 9528 | 9533 | 9538 |
| **9.0** | 9542 | 9547 | 9552 | 9557 | 9562 | 9566 | 9571 | 9576 | 9581 | 9586 |
| **9.1** | 9590 | 9595 | 9600 | 9605 | 9609 | 9614 | 9619 | 9624 | 9628 | 9633 |
| **9.2** | 9638 | 9643 | 9647 | 9652 | 9657 | 9661 | 9666 | 9671 | 9675 | 9680 |
| **9.3** | 9685 | 9689 | 9694 | 9699 | 9703 | 9708 | 9713 | 9717 | 9722 | 9727 |
| **9.4** | 9731 | 9736 | 9741 | 9745 | 9750 | 9754 | 9759 | 9763 | 9768 | 9773 |
| **9.5** | 9777 | 9782 | 9786 | 9791 | 9795 | 9800 | 9805 | 9809 | 9814 | 9818 |
| **9.6** | 9823 | 9827 | 9832 | 9836 | 9841 | 9845 | 9850 | 9854 | 9859 | 9863 |
| **9.7** | 9868 | 9872 | 9877 | 9881 | 9886 | 9890 | 9894 | 9899 | 9903 | 9908 |
| **9.8** | 9912 | 9917 | 9921 | 9926 | 9930 | 9934 | 9939 | 9943 | 9948 | 9952 |
| **9.9** | 9956 | 9961 | 9965 | 9969 | 9974 | 9978 | 9983 | 9987 | 9991 | 9996 |

### A.1 Using the table
**Finding log n.** Write n as (1–10) × 10ᵏ. The exponent k is the **characteristic**; the table gives the **mantissa**. For numbers below 1, write the characteristic with a bar or as a negative: log 0.384 = 0.5843 − 1.
**Interpolating a fourth digit.** log 3.472: log 3.47 = 0.5403 and log 3.48 = 0.5416, difference 13; 0.2 of 13 = 2.6; result **0.54056** (true 0.54058).
**Finding the number from its log (antilog).** Look for the mantissa inside the table, read off the number, then place the decimal point from the characteristic.

### A.2 Worked examples
1. **Multiply 3.47 × 2.86.** log 3.47 = 0.5403; log 2.86 = 0.4564; sum 0.9967. Between 9.92 (0.9965) and 9.93 (0.9969): 0.9967 is halfway → **9.925** (true 9.924).
2. **Multiply 6.25 × 0.384.** 0.7959 + (0.5843 − 1) = 0.3802 → antilog (row 2.4, column 0) = **2.40**. (True 2.4000.)
3. **Divide:** subtract logs. 9.2 ÷ 3.1: 0.9638 − 0.4914 = 0.4724 → 2.97 (2.968 true).
4. **Power: 4.8³.** log 4.8 = 0.6812; × 3 = 2.0436; mantissa 0.0436 lies between 1.10 (0414) and 1.11 (0453): 22/39 = 0.56 of the way → 1.1056; × 10² = **110.6** (true 110.59).
5. **Root: √700.** log 700 = 2.8451; ÷ 2 = 1.42255; mantissa 0.42255 sits between 2.64 (4216) and 2.65 (4232) → 2.6456; × 10¹ = **26.46** (true 26.458).
6. **Compound ratio (gears).** A train of gears with ratios 3.4 : 1 and then 2.7 : 1 gives 9.18 : 1 overall; with logs: 0.5315 + 0.4314 = 0.9629 → 9.18 ✓.

*Limit:* a four-figure table is good to about one part in 2,000 (after interpolation, 1 in 10,000). Do not report more than four significant figures.

### A.3 Making the table last
- Compute only the table's anchors (Part 6.1 of the main chapter) and fill the rest by interpolation and by adding logs of factors: log 4.2 = log 6 + log 7 − 1 (6×7 = 42).
- Check every tenth entry against a power or product (e.g. log 1.6 = 4 log 2 − 1 = 0.2041).
- Store two copies in separate buildings (Vol 7 Ch 6).

---

## B. More arithmetic you can do with no tools

### B.1 Negative numbers and exponent rules
- Debts and cold temperatures are negative numbers. Adding a negative = subtracting. **Minus times minus is plus**; plus times minus is minus. (−3) × (−4) = 12.
- Exponents: aᵐ × aⁿ = aᵐ⁺ⁿ; aᵐ ÷ aⁿ = aᵐ⁻ⁿ; (aᵐ)ⁿ = aᵐⁿ; a⁰ = 1; a⁻ⁿ = 1/aⁿ.
- **Scientific notation**: 4,500,000 = 4.5 × 10⁶; 0.00032 = 3.2 × 10⁻⁴. It is exactly the characteristic/mantissa idea of logarithms and lets you multiply huge and tiny numbers: (4.5 × 10⁶)(3.2 × 10⁻⁴) = 14.4 × 10² = 1,440.

### B.2 Multiplication by doubling and halving ("Russian peasant" method)
No tables needed. Write the two numbers; halve the left (drop remainders), double the right; strike out rows where the left number is even; add the remaining right numbers.
*Example 47 × 36* (put 36 on the left): 36→47, 18→94, 9→188, 4→376, 2→752, 1→1,504. Keep rows with odd left number (9 and 1): 188 + 1,504 = **1,692** ✓.
*Why it works:* it is binary arithmetic in disguise (Section B.4).

### B.3 Quick mental tricks
- **Square a number ending in 5:** multiply the front digits by the next higher number, then append 25. 35² = (3 × 4) | 25 = **1,225**; 85² = (8 × 9) | 25 = **7,225**.
- **Multiply by 5:** halve, then ×10. 86 × 5 = 43 × 10 = 430.
- **Percent shortcut:** 10% = move the point one place; 5% = half of that; 15% = 10% + 5%.

### B.4 Binary and finger counting
Binary uses only 0 and 1; place values are 1, 2, 4, 8, 16, 32, 64, 128, 256, 512. **Ten fingers = ten binary places: count 0 to 1,023.** A raised finger = 1.
*Example:* 100 = 64 + 32 + 4 → raise the 64, 32 and 4 fingers: 1100100. Binary is the root of the signalling codes and counting circuits in Vol 5 Ch 6 and Vol 9 Ch 3.

### B.5 Growth and doubling: the rule of 72
A quantity growing at r % per period doubles in about **72 ÷ r** periods. At 3% per year: 24 years (true 23.4). At 2%: 36 years (true 35.0). Useful for livestock herds, grain stores that spoil at a steady percentage, and population (Vol 8 Ch 5). Over longer spans use logs: periods = log 2 ÷ log(1 + r/100).

---

## C. Geometry add-ons for builders and surveyors

### C.1 Whole-number right triangles (rope squares)
Any pair m > n gives a triple: (m² − n², 2mn, m² + n²).

| m, n | Sides | Check |
|---|---|---|
| 2, 1 | 3 – 4 – 5 | 9 + 16 = 25 |
| 3, 2 | 5 – 12 – 13 | 25 + 144 = 169 |
| 4, 1 | 8 – 15 – 17 | 64 + 225 = 289 |
| 4, 3 | 7 – 24 – 25 | 49 + 576 = 625 |
| 5, 2 | 20 – 21 – 29 | 400 + 441 = 841 |

For a big foundation use **5-12-13 scaled by 3** (15-36-39 m) or 7-24-25 ×2 (14-48-50 m): the long thin triangle gives the corner a wide baseline.

### C.2 Setting an angle with a rope (the chord method)
For a circle of radius r, the straight chord that subtends angle θ is **c = 2 r sin(θ/2)**. Fix a peg at the vertex, swing the rope radius r to mark one arc point on the first line, then mark the chord length along the arc to find the second line.

Chord lengths for **r = 10 m** (scale in proportion for any other r):

| Angle | 10° | 15° | 20° | 30° | 36° | 45° | 60° | 90° |
|---|---|---|---|---|---|---|---|---|
| Chord (m) | 1.743 | 2.611 | 3.473 | 5.176 | 6.180 | 7.654 | 10.000 | 14.142 |

(Interpolate for other angles; chord ≈ r × angle in radians for small angles.) A **regular pentagon** has 72° at the centre: chord = 2 × 10 × sin 36° = 11.756 m for r = 10 m.

### C.3 Radius of an arch or curve from chord and rise
For a chord (span) c and the rise (sagitta) h at the middle: **r = c²/(8h) + h/2**.
*Example:* an arch of span 4 m and rise 1 m: r = 16/8 + 0.5 = **2.5 m**. The centre lies 1.5 m below the span line. *Check:* distance from centre to an end = √(2² + 1.5²) = 2.5 ✓. A **semicircular** arch has rise = half the span. Masonry centering is in Vol 6 Ch 2.

### C.4 Better area under a curve: Simpson's rule
For an **even** number of equal strips of width w with offsets y₀…yₙ:
Area = (w/3) × [y₀ + yₙ + 4(y₁ + y₃ + …) + 2(y₂ + y₄ + …)].
*Example:* w = 5 m, offsets 0, 4, 6, 5, 0: (5/3)[0 + 0 + 4(4 + 5) + 2(6)] = (5/3)(48) = **80 m²**. The trapezoid rule (Part 7.6) gave 75 m²; Simpson is better for smooth boundaries, the trapezoid rule for straight-sided ones. If unsure, compute both: a large difference means use closer offsets.

### C.5 Volumes of earthwork, bins and heaps
- **Trench:** length × width × depth. 50 m × 0.6 m × 0.8 m = **24 m³**.
- **Cutting or canal of changing section (average end areas):** V = L × (A₁ + A₂)/2. Ends 4.2 and 5.0 m², 30 m long: **138 m³**. With a measured middle section (4.55 m²) use the **prismoidal rule** V = (L/6)(A₁ + 4Aₘ + A₂) = 5 × (4.2 + 18.2 + 5.0) = **137 m³**.
- **Swell:** dug soil occupies more space than it did in the ground — plan for roughly +20–30% for ordinary soils (clay more; sand less). *Estimate: check on your own soil.*
- **Granary:** cylinder radius 1.5 m, wall height 2 m, with a conical heap 0.8 m high on top: π(1.5)²(2) + ⅓π(1.5)²(0.8) = 14.14 + 1.88 = **16.0 m³**. Wheat at ≈ 0.75 t/m³ (Part 5.3) → **about 12 t**. Allow for air gaps and the heap's true shape.

---

## D. Slopes, gradients and a surveying cross-check

### D.1 Gradient conversion table
Gradient is quoted three ways. Learn to swap between them.

| Ratio (1 in …) | Percent | Angle |
|---|---|---|
| 1 in 3,000 | 0.033% | 0.019° |
| 1 in 1,000 | 0.1% | 0.057° |
| 1 in 500 | 0.2% | 0.115° |
| 1 in 200 | 0.5% | 0.286° |
| 1 in 100 | 1% | 0.573° |
| 1 in 50 | 2% | 1.15° |
| 1 in 20 | 5% | 2.86° |
| 1 in 10 | 10% | 5.71° |

Rule of thumb: angle in degrees ≈ percent × 0.573. Fall over a run = run ÷ ratio: a ditch at 1 in 800 over 2 km falls **2.5 m**.

### D.2 Reciprocal levelling across a river or gully
When you cannot place the instrument midway (a wide river), earth curvature and a slightly tilted sight line give an error **e** that grows with distance. **Cancel it by observing from both banks.**
1. Set up near bank A. Read the staff on A (near) and on B (far): difference D₁ = near_A − far_B.
2. Set up near bank B. Read the staff on B (near) and on A (far): D₂ = far_A − near_B.
3. True difference B − A = **(D₁ + D₂)/2**; the error per sight is (D₂ − D₁)/2.
*Example:* D₁ = 1.25 − 2.05 = −0.80; D₂ = 0.60 − 1.30 = −0.70. B is **0.75 m lower** than A; the error in each far sight is 0.05 m. If the two differences disagree by more than a few centimetres over 300 m, repeat in calm weather (heat shimmer ruins long sights over water).

---

## E. Where am I? Latitude, longitude and the sun's declination

*Coordinate with Vol 1 Ch 6 (navigation), Vol 7 Ch 5 (calendar).* This closes the pass-2 "open item".

### E.1 Latitude from the noon sun
Measure the sun's altitude at **local noon** (when its shadow is shortest; Part 5.4) with a clinometer or by shadow: altitude α = arctan(stake height ÷ shadow length). Zenith distance z = 90° − α. Then, with δ the sun's declination (positive north of the equator):
- Sun **south** of you (you are in the north): **latitude φ = δ + z**.
- Sun **north** of you (southern tropics/southern hemisphere): **φ = δ − z** (negative = south).

*Examples:*
1. Equinox (δ ≈ 0), noon sun 52° high to the south: z = 38° → **38° N**.
2. 1 December (δ ≈ −22°), noon sun 30° high to the south: z = 60° → φ = −22 + 60 = **38° N**.
3. 1 December, noon sun 78° high to the north: z = 12° → φ = −22 − 12 = **34° S**.

**Approximate declination by date** (δ ≈ 23.4° × sin[360° × (day of year − 81)/365]; good to about ±0.5°; use your calendar from Vol 7 Ch 5):

| Date | δ | Date | δ |
|---|---|---|---|
| 1 Jan | −23.0° | 1 Jul | +23.1° |
| 1 Feb | −17.5° | 1 Aug | +17.9° |
| 1 Mar | −8.3° | 1 Sep | +7.7° |
| 21 Mar (equinox) | ≈ 0° | 23 Sep (equinox) | ≈ 0° |
| 1 Apr | +4.0° | 1 Oct | −4.2° |
| 1 May | +14.9° | 1 Nov | −15.4° |
| 1 Jun | +22.0° | 1 Dec | −22.1° |
| 21 Jun (solstice) | +23.4° | 21 Dec (solstice) | −23.4° |

### E.2 Latitude from the Pole Star (northern hemisphere)
The altitude of Polaris above the horizon ≈ your latitude, to within about 1° (Polaris lies a little under 1° from the true pole; its offset is slowly shrinking). In the southern hemisphere there is no bright pole star; use the Southern Cross method in Vol 1 Ch 6 and check with the noon sun.

### E.3 Longitude: the hard one
The Earth turns 15° per hour, so **longitude difference = 15° × (local solar time − home time)**. This needs a clock that keeps home time for weeks or months — beyond a water clock or a pendulum clock kept in a still room unless it is very carefully made and regularly compared with a sundial.
- Local noon from the sun is found by the shortest-shadow method; the sun's noon drifts from mean time by the **equation of time** (up to about ±16 minutes through the year, i.e. up to 4° of longitude) — apply a correction table from Vol 7 Ch 5 or accept a 4° (≈ 300–400 km) uncertainty.
- *Flag:* in practice, until accurate clocks are rebuilt, settlements fix east–west position by **dead reckoning plus landmarks plus shared signals** (a lantern or smoke at a fixed time, seen from two places; Vol 5 Ch 6). Latitude is cheap; longitude needs careful clock-making (Vol 9 Ch 2).

### E.4 Finding true north (cross-check for compass declination)
Mark the tip of a vertical stake's shadow in the morning. Draw a circle on the ground centred on the stake through that mark. In the afternoon the shadow tip touches the circle again. The line from the stake through the **midpoint of the two marks** points true north–south. Compare with the compass needle; the difference is the local declination (Part 7.6 of the main chapter).

---

## F. Controlling error: how many digits can you trust?

1. **Repeat and average.** Five chain readings of one line: 20.13, 20.15, 20.11, 20.14, 20.12 m. Mean = 100.65 ÷ 5 = **20.13 m**; scatter ±0.02 m. Quote the mean to the precision the scatter supports: 20.13 m, not 20.1300 m.
2. **Errors add up.** Ten lengths, each uncertain by ±1 cm. Worst case ±10 cm; typical (random) ±√10 ≈ ±3 cm. Systematic errors (a stretched cord) add in full: a cord 0.2% long makes a 500 m run 1 m short.
3. **Relative error** = error ÷ size. A 1 cm error in 10 m (1 in 1,000) is a blunder for a house but fine for a field fence.
4. **Product and quotient:** relative errors add. A rectangle 20.0 m (±1%) by 10.0 m (±1%) has area 200 m² ±2%.
5. **Significant figures:** a result is only as good as its least precise input. If any length has two digits, the area has two digits.
6. **Blunders vs errors.** Blunders (misread number, transposed digits, wrong unit) are caught by checks: opposite-direction measurement, a second method, the arithmetic check on a level book, estimation. Keep a *field book* and never erase; strike through and rewrite.

---

## G. Field-testing the pendulum standard (procedure)

*Pass 2 flagged the pendulum procedure as untested by a real community. Here is a step-by-step protocol; treat results as provisional until compared with a surviving ruler or a survey of a known distance.*
1. Hang a dense bob (stone or lead, as compact as you can make it) on a thin non-stretching cord from a rigid fixed beam, free of drafts.
2. Start with a pendulum about 1 m long and swing it through **5° or less**. Amplitude matters: the period increases about T₀ × (1 + θ²/16), θ in radians — **+0.05% at 5°, +0.19% at 10°, +0.43% at 15°, +0.76% at 20°.**
3. Time 100 full cycles (out and back) against a water clock or sundial; repeat three times. For a 0.994 m pendulum, 100 cycles ≈ 200 s.
4. Adjust the cord until 100 cycles take 200 s. Let the bob swing in one plane (no cone).
5. Measure from the pivot (the point where the cord contacts the support) to the **centre of the bob**.
6. Compare with the expected length 0.994 m (about 39.1 in). A bob that is large compared to the cord adds to the effective length; keep the bob under 1/10 of the cord length.
7. Record: date, latitude, who timed, length obtained. Differences of 1% mean timing errors; 0.1% is good.

---

## H. Salvaged units you may meet

Old rulers, cans and machine plates will carry units from before the collapse. Keep this page beside the master rod.

| Unit | In metric |
|---|---|
| 1 inch / foot / yard | 2.54 cm / 30.48 cm / 0.9144 m |
| 1 mile | 1,609 m |
| 1 fathom (6 ft) | 1.829 m |
| 1 rod/pole (16.5 ft) | 5.029 m |
| 1 Gunter's chain (66 ft) | 20.12 m |
| 1 furlong (10 chains) | 201.2 m |
| 1 acre (10 square chains) | 4,047 m² |
| 1 ounce / pound | 28.35 g / 0.4536 kg |
| 1 short ton (2,000 lb) | 907 kg |
| 1 US gallon / imperial gallon | 3.785 L / 4.546 L |
| 1 pound per square inch (psi) | 6.895 kPa (≈ 0.0703 kg/cm²) |
| 1 horsepower | ≈ 746 W (see Vol 5 Ch 1, 4) |

*Tip:* gallons differ between countries — an old can may say which. Test any vessel by filling it with a measured 1-litre cube of water (Part 5.3).

---

## I. Exercises (Pass 3) — with answers

1. Use the log table for 2.37 × 4.18.
2. Multiply 29 × 45 by doubling and halving.
3. Noon sun is 47° high to the south on 21 March. Latitude?
4. An arch has a span of 6 m and a rise of 1.5 m. What radius do you draw its centering with?
5. A ditch falls 1 in 800 over 2 km. Total fall?
6. Estimate the area under w = 2 m, offsets 0, 3, 4, 3, 0 m using Simpson's rule. Compare with the trapezoid rule.
7. With r = 10 m rope radius, what chord sets out a 36° angle?
8. Reciprocal levelling: set 1 near A reads 0.95 on A, 1.80 on B; set 2 near B reads 1.10 on B, 0.35 on A. B − A = ? Error per far sight?
9. Show 100 on binary fingers.
10. How long for a herd growing 2% a year to double?
11. Write 0.0072 × 450,000 using scientific notation.

**Answers.**
(1) log 2.37 = 0.3747; log 4.18 = 0.6212; sum 0.9959 → **9.906** ≈ 9.91 (true 9.9066).
(2) 45→29; 22→58 (strike); 11→116; 5→232; 2→464 (strike); 1→928. Sum 29 + 116 + 232 + 928 = **1,305** ✓.
(3) δ ≈ 0, z = 43° → **43° N**.
(4) r = 36/(8 × 1.5) + 0.75 = 3 + 0.75 = **3.75 m** (centre 2.25 m below the span line; check √(3² + 2.25²) = 3.75 ✓).
(5) 2,000 ÷ 800 = **2.5 m**.
(6) (2/3)[0 + 0 + 4(3 + 3) + 2(4)] = (2/3)(32) = **21.3 m²**; trapezoid: 2 × (3 + 4 + 3) = **20 m²**. The smooth bulge makes Simpson the better estimate.
(7) 2 × 10 × sin 18° = 20 × 0.3090 = **6.18 m**.
(8) D₁ = 0.95 − 1.80 = −0.85; D₂ = 0.35 − 1.10 = −0.75; mean **−0.80** (B is 0.80 m lower than A); error per far sight = (−0.75 + 0.85)/2 = **0.05 m**.
(9) 64 + 32 + 4 → fingers for 64, 32 and 4 raised: 1100100.
(10) 72 ÷ 2 = **36 years** (exact 35.0).
(11) 7.2 × 10⁻³ × 4.5 × 10⁵ = 32.4 × 10² = **3,240**.

---

## J. Additional common mistakes
13. **Applying the declination sign wrongly** (E.1): sketch the sun, horizon and yourself; decide which side the sun is on before adding or subtracting.
14. **Reading a log table row/column the wrong way:** the row gives the first two digits, the column the third.
15. **Trusting angle-by-chord on a short radius:** the longer the rope, the smaller the pegging error; use r ≥ 10 m.
16. **Leaving out the swell factor** in earthwork; trenches look smaller than the spoil heap they create.
17. **Reciprocal sights taken at different times of day** (shimmer, wind) — take both sets within an hour.
18. **Wide-swinging pendulum** or bob much larger than the cord, giving a false standard.

---

## K. Cross-references added in this pass
Binary and counting circuits: Vol 5 Ch 6; Vol 9 Ch 3. Water gradients and channel falls: Vol 6 Ch 4; Vol 5 Ch 1. Arch centering and masonry geometry: Vol 6 Ch 2. Navigation and Southern Cross method: Vol 1 Ch 6. Calendar, equation of time, sun angles: Vol 7 Ch 5. Population doubling: Vol 8 Ch 5. Units and weights in the market: Vol 8 Ch 3. Keeping records and tables safe: Vol 7 Ch 6. Precision clock-making and master standards: Vol 9 Ch 2.

---

## Revision pass 3 (this addendum)
*Verified:* all main-chapter examples recomputed — no errors; three clarifications noted (Gunter's chain, Polaris accuracy, level-loop tolerance). *Added:* a printed four-figure log table (1.00–9.99) with worked examples; negative numbers, exponents, scientific notation; doubling-and-halving multiplication; mental tricks; binary finger counting; rule of 72; Pythagorean-triple table; chord method for setting angles; arch radius from span and rise; Simpson's rule; earthwork, swell and granary volumes; gradient conversion table; reciprocal levelling; latitude from the noon sun and the Pole Star, a declination table, longitude and the equation of time with honest limits; true-north shadow method; error control and significant figures; a pendulum field-test protocol; salvaged-unit conversion table; 11 new exercises; 6 more common mistakes. *Still open:* real-world field test of the pendulum and clock procedures; a printed trig table in 1° steps (can be built with the recurrence in Part 4.3); a sample hand-drawn contour map exercise; verification of the swell factors on local soils.
