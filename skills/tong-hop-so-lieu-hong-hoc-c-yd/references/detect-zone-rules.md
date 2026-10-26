# Detect Zone Rules

Use these rules only when no usable catalog CODE match exists.

## Output Values

- `COCKPIT`
- `KHOANG C`
- `KHOANG YD`
- `KHOANG Y`

## Priority

1. Cockpit
   - Keywords: `COCKPIT`, `CKPT`, `FLT DECK`, `FLIGHT DECK`, `PILOT`, `CAPT`, `CAPTAIN`, `F/O`, `OBSERVER`, `CCRC`.
   - Result: `COCKPIT`.

2. Explicit class
   - `C CLASS`, `C-CLASS`, `BUSINESS CLASS`, `C SEAT` -> `KHOANG C`.
   - `Y-D CLASS`, `YD CLASS` -> `KHOANG YD`.
   - `Y CLASS`, `Y-CLASS`, `ECONOMY CLASS` -> `KHOANG Y`.
   - If multiple classes have quantities, choose the class with the largest quantity.

3. Seat row
   - A350/B787:
     - Rows 1-8 -> `KHOANG C`.
     - Rows 10-15 -> `KHOANG YD`.
     - Rows 16+ -> `KHOANG Y`.
   - A321 CEO:
     - Rows 1-4 -> `KHOANG C`.
     - Rows 5+ -> `KHOANG Y`.
   - A321 NEO:
     - Rows 1-2 -> `KHOANG C`.
     - Rows 3+ -> `KHOANG Y`.
   - A320, ATR72, B22x, or `AC Type = #N/A` with cabin seat position -> `KHOANG Y`.
   - Recognize seat patterns such as `SEAT 12A`, `SEATROW 16ABC`, `ROW 28`, `20ABC`, `POS Y12`, `POS : 17C`, `POS 035`, `POSITION 10ABCDEG`, `SEAT BACK 4D`, `MEAL TABLE 20E`, `SEATBACK 25A`, `36F SEAT BACKREST`, `30A SEAT`, `06K NO PED`, `BACKREST CUSHION 32AB`, `STOWAGE BIN ... POS : 17C`, `OVERHEAD LOCKER 16ABC`.
   - If multiple seat rows are present, choose the most frequent khoang.

4. Safety/cabin equipment
   - Keywords: `FAK`, `E.M.K`, `U.P.K`, `LIFE VEST`, `OXYGEN`, `OXY`, `SEAT BELT`, `SECURITY STRAP`, `INFANT`, `BABY BASSINET`, `BABY BASINET`, `SURVIVAL KIT`.
   - Result: `KHOANG Y` when no more specific seat/location rule matched.

5. Lavatory
   - A321: `LAV A` or `L01` -> `KHOANG C`; other lavatories -> `KHOANG Y`.
   - A350 A886-A889: `L11`, `L14` -> `KHOANG C`; `L37`, `L38` -> `KHOANG YD`; other lavatories -> `KHOANG Y`.
   - A350 A89x: `L11`, `L14` -> `KHOANG C`; `L35`, `L36` -> `KHOANG YD`; other lavatories -> `KHOANG Y`.
   - Generic `LAV` or `TOILET` without exact location -> `KHOANG Y`.

6. Galley
   - `G1`, `G2`, `FWD GALLEY` -> `KHOANG C`.
   - `G3` or `MID GALLEY` on A350/B787 -> `KHOANG YD`.
   - `G4`, `G5`, `AFT GALLEY` -> `KHOANG Y`.
   - Generic `GALLEY` without exact location -> `KHOANG Y`.

7. FWD/MID/AFT and doors
   - `FWD` -> `KHOANG C`.
   - `MID` on A350/B787 -> `KHOANG YD`; narrow-body -> `KHOANG Y`.
   - `AFT` -> `KHOANG Y`.
   - `DOOR 1`, `1L`, `1R`, `SIDEWALL 1` -> `KHOANG C`.
   - `DOOR 2`, `2L`, `2R` on A350/B787 -> `KHOANG YD`; on A321/A320 -> `KHOANG Y`.
   - `DOOR 3`, `DOOR 4`, `3L`, `3R`, `4L`, `4R` -> `KHOANG Y`.

8. Cabin/IFE generic
   - Generic faults such as `ALL CABIN`, `IFE SYSTEM`, `CIDS`, `PES MUSIC`, `PRAM AUDIO`, `IFE NO AUDIO`, `BOARDING VIDEO`, `SAFETY VIDEO`, `WIFI`, `CARPET`, `CEILING PANEL`, `ATTENDANT SWIVEL SEAT`, `CURTAIN OF DIVIDER CLASS` -> `KHOANG Y` when no more specific rule matched.
