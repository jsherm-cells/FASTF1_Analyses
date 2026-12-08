from f1_helpers import show_battle

ANALYSIS = '''
This battle took place on lap 57, the penultimate lap of the race. The two had been running
closely for several laps, setting the stage for a second-to-last-lap showdown. VER was 1.795
seconds faster than PIA over the lap and completed his overtake into T9.

The track map looks much like the battle with ANT: VER was slower into the corners but
faster out of them. The pedal traces differ, though. Against PIA, VER generally came off the
throttle earlier but braked later, leaving a longer coast into each braking zone. The other
difference is where he gained: VER was clearly quicker on the run into T9, but slower
through T10–11.

From the start of the lap, PIA was short on grip. On 23-lap-old mediums and defending hard,
he was heavily managing the throttle through the sweeping, medium-speed T2–T4 sequence,
while VER was flat out through the whole section! His lap time shows it: PIA's 1:30.0 was
more than a second slower than his previous three laps. By the run into T9, VER had far more
speed and slipped right up the inside.
'''

show_battle('VER', 'PIA', 57, ANALYSIS)