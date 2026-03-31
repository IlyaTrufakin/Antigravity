(Test G-Code for Right Angle Head)
G17 G90 G40 G49
G0 G54 X15.5 Y20.0 (Go to start)
G43 Z50. H01 (Tool length comp)
Z2. (Clearance)
G1 Z-5. F200. (Feed)
G02 X20. Z25. I4.5 K0. (Wait, Arc movement in XZ for example)
G41 D01 X25. (Cutter comp)
G0 Z50. (Retract)
