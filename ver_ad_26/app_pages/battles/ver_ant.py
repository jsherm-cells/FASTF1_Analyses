from f1_helpers import show_battle

ANALYSIS = '''
This battle took place on lap 49, in the middle of the Mega Max stint, and was a pivotal
moment in VER's charge to the lead. VER started the lap about 0.6 seconds behind ANT, lapped
1.388 seconds quicker (1:28.190 vs. 1:29.578), and completed the overtake through T10–11,
the two quick right-handers.

The two had been in a heated battle, with some "yo-yo" racing through the second sector.
The speed traces suggest different deployment approaches: VER appears to spend more energy
on the short straights, while ANT spends more on the long ones. Oddly, VER still gained on
the long straight into T6, and ANT gained on the shorter run into T9. Starting the lap in
ANT's tow likely explains VER's gain into T6, and deployment can also shift during
wheel-to-wheel racing.

Apart from the straights, ANT carried more speed into the corners, while VER regained the
time on exit. The throttle and brake traces show the same thing: throughout the lap, VER is
off the throttle and on the brakes earlier than ANT.

So why was VER so much faster through T10–11? Deployment may be part of it, but the rest of
the telemetry tells the story. VER braked earlier for T9, giving up entry speed for more
control through the slow corner. The two also used different gears: VER went down to 4th,
while ANT went down to 3rd, which can give VER more confidence on the throttle. We can see
this on the exit of T9, where ANT briefly lifts. That opens the door for VER, who reaches
full throttle earlier and carries more speed into T10–11 to complete the overtake.
'''

show_battle('VER', 'ANT', 49, ANALYSIS)

