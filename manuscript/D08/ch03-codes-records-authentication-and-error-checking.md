# D08 Chapter 3. Codes, records, authentication and error checking

Volume D08, Communications, computing and information technology. Status: complete draft (manuscript chapter). Verification level: arithmetic and error-detection claims checked by script (`calc/ch03_calc.py`, output `calc/ch03_calc.out.txt`, run 2026-12-05); no method here has been field tested with real operators; constants and rules of thumb marked [UNVERIFIED] have not been read from a primary source. Extends chapter 1 section 9 (check digit and grid parity) and section 14 (message log). Records practice is taken from the central Alberta library chapter on literacy, education and records (v07-c06) and the courier practice in v05-c06, both unchecked design sources.

Scope limit. Security content in this chapter is defensive only: checking that a message or record is what it was meant to be, showing that it was altered, and keeping honest records that survive. It contains no method for forging, intercepting, jamming or breaking anyone's messages.

## 1. Purpose and when to use this chapter

A message is only useful if the receiver can trust the words and numbers, and a record is only useful if it is the same record that was written. Copying by hand, signalling by light or sound, and storing on paper all introduce errors, and sometimes someone alters a message or a ledger on purpose. This chapter gives low-cost, hand-worked tools for four jobs:

- laying out a message so that every station reads it the same way (section 4);
- detecting, and in a few cases correcting, a copying or signalling error (sections 5 and 6);
- checking that a message really came from the person or station it claims, and that it was not replayed (section 7);
- keeping a ledger, an index and a set of copies so that alterations are noticed and loss is survivable (sections 8 and 9).

Use it whenever a number will be acted on (a quantity of grain, a dose, a time, a map reference), whenever an order moves people, food or tools, and whenever a record must outlast the person who wrote it. Do not use it for secrecy. Hiding the content of a message is a different job, and the simple hand methods in this chapter give authentication and error checking, not confidentiality.

## 2. Warnings first

1. **A check detects an error; it does not make a message true.** A number can pass its check digit and still be wrong, because the sender made a mistake before the check was added. Checks catch copying and transmission errors, not wrong decisions.
2. **No hand method here is strong against a determined opponent who can watch your traffic.** Section 7 shows by calculation that a simple keyed check on a fixed secret is broken after two observed messages. Treat such a check as a typing check. For orders that move people, food or tools, add a second route (a courier with a known face) and do not rely on a tag alone.
3. **Never act on an unchecked order alone when a life or a large stock is at stake.** Read it back, check it, and where possible confirm it by a second route first (ch 1 warning 7).
4. **Never erase an entry in a ledger.** Cross it out with a single line so that it can still be read, write the correction beside it, date it and have a witness initial it. An erased record cannot be told from a forged one.
5. **A secret list that is shared by radio or lamp is no longer secret.** Challenge lists, tag sheets and keys are carried by hand, by a trusted person, and burned or retired when used.
6. **Keep keys and tag sheets apart from the messages they protect.** A station that stores the secret sheet in the same box as the log has given the sheet to anyone who opens the box. Store the sheet with the station keeper, not on the table.
7. **Do not punish honest error reports.** A station that reports "I made a copying error in message 14" is the line working. A station that hides errors for fear of blame is a line that fails silently.
8. **Fire, damp, mice and mould destroy records faster than forgers do.** Section 9 and the library's own storage rules apply.
9. **Where a regulator, court or lender exists, its record rules take precedence.** This chapter assumes none does.

## 3. Prerequisites and cross-references

- Chapter 1 sections 8 and 9 of this volume (Morse timing; the mod-11 check digit and grid parity), section 14 (message log form); chapter 2 sections 7 and 8 (code tables; message handling at a station).
- A07 chapter 2 (arithmetic, mod arithmetic by hand) and chapter 12 (paper, ink, records); A08 (governance: who may send an order, how a record is accepted as authentic, how disputes are settled); D07 (couriers, seals, route cards).
- A04 for paper, ink and sealing wax if the community must make them; chapter 7 of this volume (printing and duplication) and chapter 11 (archives and courier networks) carry the long-term storage side.

## 4. Message formats

### 4.1 Why a fixed form

A fixed form lets a tired receiver know which group is the date and which the quantity, and lets an error show as a missing or extra group. Every relay line, courier and ledger in a community should use the same few forms, written in the station sheet (ch 2 section 12), and nothing else.

### 4.2 The standard form

Order of fields, each separated by a word gap in Morse or a space on paper:

1. Message number (three digits, restarting at 001 each month; use the date with it, see below).
2. Date (day and month as four digits; year omitted within one year).
3. From (station code).
4. To (station code).
5. Priority (one letter: D danger or medical, T trade and harvest, N news).
6. Text (plain short words; numbers in groups of five or fewer digits).
7. Check (a check symbol for each number group, and one for the message as a whole, section 5).
8. End sign.

An example, with invented station codes: 014 0512 C F T SEND SACKS SEED 000208 END. The group 000208 is the quantity 00020 with its mod-11 check symbol 8 (section 5: 4 x 2 = 8, and 8 mod 11 = 8). The example is a layout, not a recommended meaning.

### 4.3 Message numbers and gaps

Number every message from a station in a running series. A receiver who gets 012 and then 014 writes down the gap and asks for 013. This is the only protection a line has against a message that vanished (or was held back) on the way. Three digits repeat after 1000 messages, which at 20 messages a day is 50 days (script, section M), so the date goes with the number and the pair, not the number alone, identifies a message.

### 4.4 Numbers are the weak point

Words can be guessed from context when a letter is wrong; numbers cannot. Every quantity, time, date and map reference that will be acted on is sent as a digit group with its own check. Send numbers twice if the check method is not in use. In Morse each digit is five signs, which makes numbers expensive: the script (section N) gives 83 units for the five digits 47193 (19.9 s at 5 WPM), 97 units with a mod-11 check digit (23.3 s) and 119 units with a two-digit check (28.6 s). A full form of 19 digits (message number, date, sender, a six-digit group and a four-digit tag) takes about 320 units, 77 s at 5 WPM. Plan the message length with that cost in mind and keep numbers few.

### 4.5 Words that cannot be mis-read

Use short common words and agreed spellings; avoid pairs that sound alike in local speech ("hold" and "told"); find the confused pairs by drill. Write times as four digits on a 24 hour clock.

## 5. Number groups and check digits

### 5.1 The weighted mod-11 check (recap)

Chapter 1 section 9 gives the rule: for digits d1 to dn, c = (1 d1 + 2 d2 + ... + n dn) mod 11, written after the number, and X for 10. The script reproduces the examples: 47193 gets check 6; 20817 gets X; 5519 gets X; 00417 gets 7; 36250 gets 8.

Detection (exhaustive test of all 10 000 four-digit messages, section B of the script):

- all 360 000 single-digit substitutions detected, none missed;
- all 27 000 adjacent swaps of unlike digits detected, none missed;
- all 18 000 swaps of two digits two places apart detected, none missed.

The reason is that 11 is prime and the weights 1 to n are not multiples of 11. A swap of two digits k places apart changes the sum by k times the digit difference d; for k from 1 to 10 and d from 1 to 9 the product is never a multiple of 11, so no such swap escapes (for distance 2 the script prints the products 2d mod 11 for d = 1 to 9: 2, 4, 6, 8, 10, 1, 3, 5, 7, none zero). The method works for numbers up to ten digits; for longer ones, split into groups of ten or fewer with a check on each.

What it does not catch: two errors that cancel each other (this occurs by chance about once in eleven double errors, see 5.3), and errors in the check symbol that happen to match. A random wrong string passes a one-symbol mod-11 check with probability 1/11 = 0.091.

### 5.2 Checks that should not be used where order matters

The plain digit sum modulo 10 detects all single-digit substitutions (0 of 360 000 missed) but misses every adjacent swap (27 000 of 27 000). Do not use it for dates, quantities or map references. Luhn-style doubling (every second digit doubled, digits above 9 reduced by 9, check chosen to make the total a multiple of 10) missed no substitutions but missed 600 of 27 000 adjacent swaps (2.2 percent, the swaps of 0 and 9). It is better than a plain sum and worse than mod 11; its advantage is that the check is always a digit. Use mod 11 unless the X is a problem for the signalling method.

### 5.3 Two-digit check for numbers that matter

Where a wrong number would cost a life or a large stock (a dose, a count of people, a gate setting), use a second check. A weighted mod-97 check with weights 1 to n, written as two digits, caught every sampled single error and swap in 200 000 random six-digit trials each (179 818 substitutions and 179 924 swaps tested, none missed). For two random digits changed at once, the script measured a miss rate of 0.083 for mod 11 and 0.016 for mod 97 over 200 000 trials; the ideal figures for random errors are 1/11 = 0.091 and 1/97 = 0.010. The measured figures differ somewhat from the ideal because the changed digits are small numbers and not uniformly spread over the residues; the practical result is that mod 97 reduces the missed double errors by a factor of about five. Two checks of different moduli (mod 11 and mod 97 on different weights) would give a chance of a random miss of 1/(11 x 97) = 0.00094 [calculated figure; not tested].

The cost is two more digits to send and copy. In Morse that is about a third more time on a short group, so use it only for the numbers that justify it.

### 5.4 Calculating a check by hand

Write the digits and the weights 1, 2, 3, ... below them; multiply each pair; add the products; subtract multiples of 11 (or 97) until the sum is below the modulus; write the remainder after the number (10 is written X). The receiver repeats the sum on the received digits and compares; a difference means the group is wrong, and a repeat is asked for. On important groups a second person does the sum independently before sending: arithmetic slips are the commonest cause of a failed check.

## 6. Parity and error correction

### 6.1 Parity of a row

A parity mark counts the 1s in a row of marks (flags up, lamp on, dots on a card). It is 1 if the count is odd and 0 if even. A single wrong mark changes the parity and is detected, but cannot be located.

### 6.2 Grid parity (recap)

Chapter 1 section 9.2 gives the 5 by 5 grid with row and column parity: a single wrong cell sits at the crossing of the failing row and failing column and can be corrected; the ten parity marks are an overhead of 40 percent. Two wrong cells are detected but not corrected; four wrong cells at the corners of a rectangle escape. Use it for patterns on paper or cards, not for streams.

### 6.3 A paper Hamming code (7,4)

For four data bits d1 d2 d3 d4 (a half-byte; a value 0 to 15, or four yes-no answers), add three check bits placed in positions 1, 2 and 4 of a seven-bit word: p1 p2 d1 p3 d2 d3 d4, where

- p1 = d1 + d2 + d4 (mod 2),
- p2 = d1 + d3 + d4 (mod 2),
- p3 = d2 + d3 + d4 (mod 2).

At the receiver recompute three sums: s1 = p1 + d1 + d2 + d4, s2 = p2 + d1 + d3 + d4, s3 = p3 + d2 + d3 + d4 (each mod 2). Read the three results as a binary number, s1 as the units, s2 as the twos and s3 as the fours. If it is 0, the word is accepted. If it is 1 to 7, the bit at that position is wrong; flip it.

Worked example (script, section E). The data 1011 gives the word 0110011. If the fifth bit is flipped on the way, the word received is 0110111; the sums give the number 5; flipping bit 5 restores 0110011 and the data 1011.

Tested exhaustively: all 112 single-bit errors (16 messages times 7 positions) were corrected. **All 336 double-bit errors were corrected wrongly**, that is, the decoder flipped a third bit and delivered wrong data without warning. This is the main limitation: Hamming (7,4) corrects one error and, if two occur, silently makes things worse. The overhead is 3 bits for every 4 (75 percent).

An overall parity bit added to the seven (the extended (8,4) code, the sum of all eight bits even) turns that failure into a warning: in the script all 28 double-error positions across all 16 messages were detected and flagged (448 of 448 cases), and none was mis-corrected. A decoder reading a non-zero syndrome with the overall parity even rejects the word and asks for a repeat.

When to use it. For a channel where a repeat costs a long delay (a beacon, a lamp over a long haul) and errors are mostly single, correct on arrival; where errors come in bursts (fog, a shaking mirror), repeat instead.

### 6.4 Choosing

Hand-copied number: mod-11. Costly number: mod-97 with a second person. Pattern on paper: grid parity. Slow channel with mostly single errors: Hamming (8,4). Bursty channel (fog, shaking mirror): detect and repeat. Lives at stake: check, read back, second route.

## 7. Authentication of messages and senders

### 7.1 What authentication means here

Authentication answers two questions: did this message come from the station or person it names, and is it fresh (not an old message repeated)? It does not hide the message. Section 7.5 states why even strong hand methods are weaker than they look.

The source library says false orders are the real danger of an open channel and gives three habits to agree before the stations separate: challenge words from a written list, courier confirmation for any order that moves people, food or tools, and one-time sheets of random digits [B1]. This chapter takes the first two as the base and replaces the third with sheets used only as tags, for which the arithmetic can be shown.

### 7.2 Challenge words

1. Before the stations separate, make a written list of words, one for each day (or each exchange), never reused. Each station keeps a copy; the station keeper keeps it in a box apart from the log.
2. A station that must be sure of the other sends a challenge: "Challenge: word seven". The other replies with the next word on the list or a pre-agreed paired word. The pair of words is chosen so that the reply is not the challenge word.
3. Cross the word off. A word is used once.

A guess succeeds with probability 1/W for a list of W words: 0.020 for 50, 0.010 for 100, 0.0027 for 365, 0.001 for 1000 (script, section H). Because the opponent hears each used word, the chance of a correct guess of the next one at random from the remaining W - n words rises as the list is used up: with W = 100, it is 0.011 after 10 words are heard, 0.020 after 50 and 0.100 after 90. A listener who hears every challenge and reply learns the whole list in the end, so retire a list in 30 to 90 days [the interval is a judgement, not a measurement]. After three wrong replies in a row, treat the line as suspect and use the courier.

### 7.3 Per-message tags from a one-use sheet

A tag sheet is a printed or hand-written list of random numbers, one per message number, made before the stations separate and carried to both ends by a trusted courier. The sender writes the tag for the message number after the text, and the receiver compares it with the same line of the sheet.

How to make the sheet. Draw digits from a bag of ten numbered counters, one at a time, replacing each after a draw (a die with ten faces, or lots, may be used), and write them in groups of four. Do not make the numbers up by thinking; people avoid patterns and runs, and that is what an attacker would exploit. Make two identical copies with a second person checking each line, and keep one at each station.

Strength. A forger without the sheet who guesses a four-digit tag has a chance of 1/10 000 per try; for a 50 percent chance at least 6 932 tries are needed (script, section G); three digits give 0.001 per try. A two-digit tag gives only 0.01.

Cost. A sheet of 500 tags of four digits is 2 000 digits to write; at an assumed 2 s a digit that is about 67 minutes for one copy and twice that for two, with a second person to check.

Rules:

- **Use each tag once** and strike it from the sheet when used. A tag used twice lets an observer who has seen message A with tag T send a forged message B with the same T; this is a replay.
- **Put the message number and date in the text that is protected** (that is, inside the form of section 4.2) so that an old message cannot be repeated under a new number.
- **A receiver who finds a tag already struck out** treats the message as false and logs the time, the number and the sender named.
- **Burn or bury a finished sheet** only after the log has been closed and read by two persons.

### 7.4 A seal and a sender's mark (for couriers)

The source library's courier rule is to write letters in duplicate (one stays), fold and seal them with wax or clay bearing the sender's mark, label them with to, from, date and priority, and have each station sign the log with times in and out [B2]. A seal does not prove who sent a letter, but a broken or re-made seal shows it was opened. The keeper holds the stamp, records changes of stamp, and gives neighbouring communities a pressed sample in advance (A08). A seal never seen before is unverified until a second route confirms it.

### 7.5 Why a fixed keyed check is not enough

It is tempting to make a tag by arithmetic from a secret number: take the weighted sum S of the character values in the message, then compute the tag = (a S + b) mod 97 with secret a and b. The script (section F) shows why this should not be relied on. With secret values a = 31 and b = 58, two messages had tags 26 and 16. An observer who has seen those two messages and tags (and who knows the method) solves for the two unknowns directly: the script recovered a = 31 and b = 58 in one step, and then produced the correct tag 64 for a third message the observer had never been shown. A fixed keyed check on simple arithmetic is therefore broken after two observed messages. Use it as a typing check (it will catch copying errors, as any check does) and not as a lock.

Section 7.3 is stronger only because each tag is used once and is unrelated to the message. Its weakness is the sheet itself: if the sheet is copied, read over a shoulder, or left in the log box, the opponent has it. The strength of the whole method rests on the keeping of the sheet, which is why warning 6 puts the sheet with the keeper.

### 7.6 Putting the pieces together

For an order that moves people, food or tools: write it in the standard form with a check on every number; add the tag; the receiver checks the digits, then the tag, then the message number against the log. If anything fails, the receiver does not act, sends ERROR and logs. If the order is large (move the village, release the seed store), the receiver also asks for a courier confirmation or the challenge word. The decision to act belongs to the person with the authority recorded in A08, never to the operator alone.

## 8. Ledgers, indexes and tamper evidence

### 8.1 What a ledger is for

A ledger is a book in which each entry is dated, numbered and written once, in order: stores in and out, loans, tallies of harvest, births, deaths, trades, the station log. It answers the questions "what did we have, what did we promise, who agreed". The source library's rules for record books are to write neatly, date every entry, never erase (cross out and correct), have a witness initial important entries, and copy the book yearly into a second book stored elsewhere [B3]. This section adds a check chain and an index.

### 8.2 A chained check on each entry

Give every entry a check number that depends on the entry's own text and on the check of the entry before it. Then a change to any earlier entry spoils every later check. The script (section I) uses this rule: the check is (the sum of character values weighted by position, plus 7 times the previous entry's check) mod 97, with digits 0 to 9 and letters 10 to 35. A worked ledger of six entries produced the checks 13, 41, 06, 05, 92 and 43 for entries from "GRAIN IN 120 KG FROM HOLM" to "SEED LOAN 20 KG TO NORTH".

What the chain catches, from the script:

- If an entry's text is altered and its own check is left alone, the check of that entry fails (entry 1 was flagged).
- If the forger also recomputes that entry's own check, the next entry now fails, because its check was built from the old value (entry 2 was flagged). The forger would have to rewrite every later check.
- Deleting an entry spoils the next one (flagged).
- In 20 000 random one-character edits where the forger left the checks alone, 97.1 percent were caught by the entry itself. The 2.9 percent not caught are edits that did not change the weighted sum, such as a space replaced by a character valued 0, plus the one-in-97 chance of a collision.
- In 20 000 random edits where the forger recomputed that entry's own check but left later checks, 81.2 percent were caught. The rest are edits to the last entry in the book, which has no later check to disagree (the fraction is about 5 in 6, as expected for a six-entry ledger).

The weakness is the last entry, and a forger who knows the method and rewrites every later check. Two measures cover both. First, **a witness check**: at each monthly meeting, read out the latest check value and write it in a second book kept by a different person (A08 for who). Second, keep the method of the check, and the weights, in the keeper's hands and change the multiplier (the 7 above) each year. A forger then needs both the book and the method, and the witness copy shows a rewrite. This is not strong against someone with time, the book, and the method; it is a deterrent and a detector for casual or hurried tampering and for honest slips, and it must be backed by witnessed entries and separate copies.

### 8.3 Entry rules

Number entries and pages in sequence; leave no blank lines; write in ink (A07 chapter 12), pencil only in working notes; date every entry and name the writer and witness; cross out an error with one line and write the correction beside it, dated and initialled; rule off unused space on a page; write large sums in figures and in words; close each day and month with a total and the chained check.

### 8.4 Indexes

A ledger in date order needs an index by name and subject. Searching 500 entries by hand takes on average 250 looks; a sorted index takes at most 9 (script, section L: 6 looks for 50 entries, 13 for 5 000, 16 for 50 000). An index of 3 000 entries at 40 per page is 75 pages. Write each entry number on a card under its name or subject, sort the cards (about 10 merge passes for 1 000 cards, or sort first into boxes by initial letter), and copy them onto index pages. Update the index when the entry is made, not later. The source library's subject index with accession numbers is the model [B3].

## 9. Keeping records: copying, copies and storage

### 9.1 Copy drift

Each hand copy introduces new errors, and a copy of a copy carries the earlier errors forward. The source library notes that copying errors build up, advises copying from the best original and recording which exemplar was used, and reading every number, dose and measurement back twice [B3]. The script (section J) gives the expected number of uncorrected errors for a book of 100 000 characters, with an error rate per character and the share of new errors that proofreading catches:

| Error rate per character | Proofreading catches | Errors after generation 1 | After 3 | After 5 |
|---|---|---|---|---|
| 1 in 500 | 0 percent | 200 | 600 | 1 000 |
| 1 in 500 | 80 percent | 40 | 120 | 200 |
| 1 in 500 | 95 percent | 10 | 30 | 50 |
| 1 in 2 000 | 80 percent | 10 | 30 | 50 |

These error rates and catch rates are assumed, not measured [UNVERIFIED]. The pattern is the point: errors grow in a straight line with each generation, a good proofreader cuts the growth by a large factor, and a second independent proofreader catching 80 percent of what the first missed would leave about 4 percent of the fresh errors (script). Check digits on the numbers (section 5) catch about 91 percent of random wrong numbers with mod 11 and about 99 percent with mod 97, so number-heavy pages should carry them.

Rules for a copy: copy from the best original; read the copy aloud against the original by a second person; mark the page "proofed" with date and initials; record the exemplar, the copyist and the proofreader in the catalogue; never correct the copy silently from memory. A page that is only a table of numbers should be copied twice and the two copies compared.

### 9.2 How many copies

If each copy is lost during a period with probability p, and losses are independent, the chance that every one of k copies is lost is p to the power k. The script (section K) gives, for p = 0.30, 0.10 and 0.05: with k = 1 the chances 0.30, 0.10 and 0.05; k = 2, 0.090, 0.010 and 0.0025; k = 3, 0.027, 0.0010 and 0.00013. Independence is the assumption that matters: **copies in one building are not independent**, since one fire, flood or collapse takes them all. The gain comes only when copies are in different buildings and, if possible, in different settlements. A reasonable rule for any record the community cannot do without is three copies in three places, one of them in another settlement, and a yearly check that each still exists and still reads the same (the source library asks for a yearly copy of the record book into a second book kept elsewhere [B3]).

Copying takes time. At an assumed one page an hour, a 300-page book is 300 hours, or 50 six-hour days for one copyist (script, section K). Copy first what would hurt most to lose: the community's own survival procedures, the stores ledger, the land and boundary records, the seed and breeding records and the code tables.

### 9.3 Storage

Paper, ink and storage are treated in A07 chapter 12 and chapters 7 and 11 here. For authenticity: keep the master dry, off the floor and away from stoves in a lidded chest, in a fire-resistant store if one can be built [B3]; record in a register which copy is held where; allow only named persons to open the master store, log every opening, and prefer two keys held by two persons; inspect for damp, insects and mice each season and compare the last check values with the witness copy (section 8.2).

### 9.4 Honest record keeping

Write at the time of the event, by the person who did it, with a witness. Show corrections openly as a single line and a dated note; scraped, blotted or torn-out pages are the signs of a hidden mistake. Each month the keeper, the witness and a person named by the community (A08) check the ledger against the stores (grain against entries, tools against the loan list). A mismatch is first treated as a counting or writing error and recounted; only if it persists is it treated as loss or wrongdoing. Disputes are settled by the A08 procedure, with the ledger, the witness copy and any split tally from both sides on the table.

## 10. Materials and quantities

For a community of about 100 people running a relay line of ten stations and a stores ledger (assumed figures for planning, not measurements):

| Item | Quantity | Notes |
|---|---|---|
| Station log books, ruled, 100 pages | 1 per station per year, 10 | Ruled in advance; duplicate set for the keeper |
| Ledger books, 200 pages | 2 (working and witness) | Numbered pages, yearly renewal |
| Ink and pens | per A07 ch 12 | Carbon ink, quill or reed pens |
| Cards for indexes, 100 by 150 mm | 1 000 | Cut from card or thin board; boxes of 100 |
| Counters or ten-faced die for sheet making | 10 counters | Numbered 0 to 9; a bag |
| Tag sheets | 500 four-digit tags per pair of stations per year | About 67 min per copy to write (assumed) |
| Challenge word lists | 100 words per pair per quarter | Each word crossed off when used |
| Seal stamp, wax or clay | 1 stamp | Kept by the keeper; sample pressed on paper |
| Lidded chest or box | 2 for masters; 1 for witness copies | Dry, off the floor, apart |
| Pencil, rule, eraser for working notes | enough for each station | Never in the ledger |

## 11. Steps (procedure)

1. Give every station the standard message form on one card (section 4).
2. Teach the mod-11 check using the worked examples; drill 20 numbers, half with a deliberate error, and note how many errors are found.
3. Make the challenge lists and first tag sheets in pairs with a second person checking (section 7); carry them by hand to the keepers.
4. Open the ledger and station logs with numbered pages; add the chained check (8.2); name the witnesses.
5. Start the witness book: at each monthly meeting read out the last check value and have it written by the second keeper.
6. Make index cards as entries are made (8.4).
7. Make the second and third copies of vital books in separate buildings (9.2) and register where each is.
8. Monthly: check the ledger against the stores, compare the witness book with the ledger, log the results. Yearly: copy the ledger, retire old lists, renew sheets, change the chain multiplier, review error counts.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Check digit fails often at one station | Operator's arithmetic or sending quality | Retrain; second person checks sums; slow the sending |
| Check passes but number is wrong | Error before the check was added | Read back the meaning, not only the digits; confirm important numbers by a second route |
| Tag already struck out | Replay, or the sender used the wrong line | Treat as false; log; confirm by courier |
| Tag wrong, check digits right | Tag mis-copied or the sender is not who he says | Ask for a repeat; challenge word; courier |
| Challenge word wrong three times | Lost or stolen list, or a false sender | Treat the line as suspect; use the courier; retire the list |
| Message numbers jump | Lost or held message | Log the gap; ask for the missing number |
| Ledger chain breaks at an entry | Honest slip, copying error, or alteration | Recount the stores; compare with the witness book; ask the writer and the witness; do not accuse before checking |
| Witness copy disagrees with the ledger | Last entry changed or witness mis-copied | Check both against the stores and the day's log |
| Copies of a record disagree | Copy drift | Return to the best original; proofread; mark the best copy |
| Index missing an entry | Entry made without an index card | Rebuild from the ledger; update at the time of entry |
| Damp or insects in the store | Storage | A07 chapter 12 rules; move the books; copy the damaged ones first |

## 13. Writable forms (print and copy)

Message log (extends ch 1 section 14): date; time; message number; from; to; priority; text with check symbols; check passed (Y or N); tag line number and tag used; tag matched (Y or N); challenge used (Y or N); read back (Y or N); forwarded at; initials.

Ledger entry: entry number; date; text; amount in figures and in words; written by; witness; chained check; cross-reference to index card.

Tag and list register (kept by the keeper only): sheet number; made on (date); made by and checked by; copies and where held; first and last tag used; retired on.

Copy register: book title; copy number; place held; copyist; proofreader; exemplar copied from; date; date last inspected.

## 14. Maintenance and resource use

Replace log books before the last page is used; renew challenge lists in 30 to 90 days and tag sheets when 80 percent used; recopy fading records; check seals and the master store each season. The main cost is people's time (67 minutes for a sheet copy, 300 hours for a book copy): spend it on the few books and orders that matter most. In central Alberta winter ink freezes and fingers stiffen; keep ink warm and write in a heated room, or write in pencil with a witness's initial and ink it when warm.

## 15. Risks and specialist review

See section 2. Review needed: a record office or archive practitioner (storage, chain and witness procedure); a mathematician (check formulas, keyed-tag analysis); a signals practitioner (checks under real conditions); an A08 governance reviewer (who issues orders, holds seals and keys, settles disputes over records).

## 16. Quick-reference card (cut out)

| Item | Rule |
|---|---|
| Message form | number, date, from, to, priority, text, checks, end |
| Mod-11 check | c = sum(i x d_i) mod 11, X for 10; catches all substitutions and swaps (tested for 4 digits) |
| Plain sum mod 10 | misses every adjacent swap; do not use |
| Luhn | misses 2.2 percent of adjacent swaps (0 and 9) |
| Mod-97 check | two digits; random-error miss about 1 in 62 to 1 in 97 |
| Grid parity | 5 by 5, 40 percent overhead, corrects one cell |
| Hamming (7,4) | corrects one bit; two bits are mis-corrected silently; add overall parity to detect them |
| Challenge word | one use only; list in the keeper's box; retire in 30 to 90 days |
| Tag sheet | random digits, one tag per message, used once, struck out |
| Keyed arithmetic tag | broken after two observed messages: typing check only |
| Ledger | never erase; cross out with one line; witness; chained check; witness book |
| Copies | three, in three places, one in another settlement |
| Never | act alone on an unchecked order; reuse a tag; store the sheet with the log; erase |

## 17. Cross-references

Chapter 1 (check digit, grid parity, log); chapter 2 (code tables, message handling); chapter 4 (a wire line carries the same forms); chapter 5 (radio: open channel, so authentication matters most); chapter 7 (printing and duplication, edition control); chapter 9 (binary, parity and codes in computing); chapter 10 (protecting recovered data); chapter 11 (archives, copy rules, indexing, couriers); chapter 12 (pocket digest). A07 chapter 2 and chapter 12; A08 (governance, disputes, trade and tally); A04; D07 (couriers, seals); D10 (instruments, for the arithmetic checks on measurements).

## 18. Figure list (for the illustrator)

- D08-F16: the standard message form as a ruled card with fields labelled.
- D08-F17: the mod-11 calculation laid out as a table (digits, weights, products, sum, remainder).
- D08-F18: 5 by 5 grid with row and column parity and one wrong cell found at the crossing (see also F06 in chapter 1).
- D08-F19: Hamming (7,4) layout: seven boxes numbered 1 to 7, the three check groups drawn as overlapping circles.
- D08-F20: challenge word list and a tag sheet, with struck-out entries.
- D08-F21: the chained ledger: entries as boxes with arrows carrying the check from one to the next.
- D08-F22: index card layout and a sorted card box.
- D08-F23: copies in three places on a map, with the register.

## 19. Verification notes and sources

Sources used:

- [B1] `central-alberta-library/v05-c06-communications.md` section 6.6 (authentication and privacy: challenge words, courier confirmation, one-time digit sheets; the library flags the one-time sheet advice with a query mark) and the example exchange in section 6.4; used as an unchecked design source.
- [B2] `central-alberta-library/v05-c06-communications.md` section 4.2 (letter protocol: duplicates, seals, labels, log).
- [B3] `central-alberta-library/v07-c06-literacy-education-records.md` (record-book rules: dates, no erasing, witness initials, yearly copying; hand copying and proofreading; subject index with accession numbers; storage and inspection; fire-resistant vault); unchecked design source.
- [D1] `manuscript/D08/ch01-line-of-sight-signalling-morse-and-check-digits.md` sections 9 and 14, and the development file it folds in.
- No web lookups were made for this chapter.

Checked by script (`calc/ch03_calc.py`, output `calc/ch03_calc.out.txt`, run 2026-12-05, fixed random seed): mod-11 examples and exhaustive tests (360 000 substitutions, 27 000 adjacent swaps, 18 000 distance-2 swaps, none missed); plain mod-10 (27 000 of 27 000 swaps missed) and Luhn (600 of 27 000 missed); mod-97 random tests; random double-error miss rates (mod 11: 0.083; mod 97: 0.016); Hamming (7,4) single-error correction (112 of 112) and double-error mis-correction (336 of 336); extended (8,4) double-error detection (448 of 448); the keyed linear tag recovery; the chained ledger tests; copy drift, archive survival and index arithmetic; Morse units for digit groups.

[UNVERIFIED] list (for X18): the error rates and proofreading catch rates in section 9.1; independence of copy losses (9.2); 2 s per digit and one page per hour copying speeds; the retirement interval of 30 to 90 days for lists; the 7 multiplier and the mod-97 chain rule are demonstration choices, not tested designs; the claim that a tag sheet drawn from ten counters is random enough (no randomness test was run); the assumption that opponents know the method; storage details in the source library.

Not checked: any field test with real operators; the human error rate of hand arithmetic; specialist review of the check methods or of the authentication scheme; legal rules on records and seals; print proof; second-person re-run of the script. No claim is made that any method here is secure against a capable opponent.

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
