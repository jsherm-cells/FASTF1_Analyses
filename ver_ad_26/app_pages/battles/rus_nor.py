from f1_helpers import show_battle

ANALYSIS = '''
The battle that decided third in the Constructors' Championship didn't even happen between
Red Bull and McLaren. It was settled by a penalty for an incident on this lap, lap 57. By
this point, NOR was struggling on his worn mediums, and RUS was closing in fast. Through the
first sector, RUS gained more on the straights than in the corners, as expected from this
year's Mercedes. That trend continued up to the incident, with RUS quicker on the straight
between T5 and T6.

With a lapped car on one side and RUS on the other, the two dove into the tight T6–7
chicane, and NOR was forced off the track. By cutting T8, he gained a big advantage and came
out well ahead of RUS. NOR then backed off over the following corners to try to give that
time back, which is why RUS looks so much faster through the rest of the lap. The stewards
ruled that returning the time wasn't enough without returning the position, and gave him a
five-second penalty. RUS did pass him on the final lap, but in a normal racing move, not
because NOR handed it back. I believe the penalty was warranted, and NOR could have avoided
it by simply letting RUS back through.

RUS's telemetry looks a lot like VER's against his opponents. He carried much more speed
into T6–7 and T9, and his braking was similar to VER's, with RUS on the brakes earlier than
NOR. The throttle traces are the most interesting. The incident itself is clear at T6–7, but
RUS was also managing the throttle through the medium-speed "S" sequence (T2–4), much like
PIA. In the slow T12–15 section, RUS looks far more confident on the throttle, partly because
NOR was deliberately lifting there. It also left RUS later on the throttle out of T15 and
into T16.
'''

show_battle('RUS', 'NOR', 57, ANALYSIS)