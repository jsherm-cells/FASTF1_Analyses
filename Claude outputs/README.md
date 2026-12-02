# 2026 Qatar Grand Prix: Race Pace Analysis

Welcome!

The penultimate round of the 2026 Formula 1 season has arrived. It has been a chaotic, record-breaking season: Kimi Antonelli became the youngest world champion in the sport's history, Lewis Hamilton could become the oldest driver to finish top three in the championship, and Lance Stroll could set the record for most retirements in a single season. This round takes us to Qatar, a track defined by high speed, heavy load, and heat.

In this installment, we look at the race pace of the top ten finishers, plus Oliver Bearman in P11: lap times, tyre compounds, team pace, and strategy. All work is done in Python using the FastF1 API, with the charts built in Plotly and served through a Streamlit dashboard ([`qatar.py`](qatar.py)).

## Context

Mercedes dominated free practice and qualifying. Kimi Antonelli (ANT) topped all three practice sessions, and George Russell (RUS) took pole on Saturday. Before the race, Pirelli limited stints to a maximum of 27 laps ([F1.com explainer](https://www.formula1.com/en/latest/article/explained-why-theres-a-27-lap-limit-on-tyres-for-the-qatar-grand-prix.4oeu38BqJh1h7llxUeILBe)). Unfortunately, this narrowed the strategy options, and the soft tyre became effectively useless for the race.

The race-wide charts referenced throughout (Strategies, Position Over the Race, Lap Times Over the Race, and Team Race Pace) are collected in [The Race at a Glance](#the-race-at-a-glance) at the end.

## Kimi Antonelli

ANT was the clear-cut fastest man on track this weekend. After fighting RUS for the lead in the opening laps, his pace outmatched everyone around him. Most impressive was his pace after his first stop on lap 11: on a track where overtaking is notoriously difficult, he ripped through the field from fifth to second in just three laps, back up to P2 by lap 15 (see "Position Over the Race"). That left him stuck behind RUS for about 17 laps, until a lengthy Russell pit stop on lap 34 handed him the lead. ANT made his own second stop a lap later, on lap 35.

## George Russell

In his own words, this race summed up his season. After blisteringly fast pace in qualifying, RUS was hit with damage on lap 2. Following an incident involving the two Racing Bulls, he ended up with pieces of polyethylene signage, and a **huge** chunk of Arvid Lindblad's front wing, lodged in his floor.

![Debris stuck on Russell's floor after the race](vis/the-debris-stuck-on-russells-floor-post-race-v0-3mgua5s1cl4i1.webp)

Even so, he still had a big pace advantage. He held off ANT from lap 17 until Mercedes brought him in on lap 34 to try to clear the debris. The result was a ten-second stop, but he still had the pace to recover to second place.

The gradual loss of pace shows up in "Lap Times Over the Race". The two Petronas-teal lines stay close together early on, start to separate around lap 17, and drift further apart after both cars' second stops (laps 34–35). The impressive part is that RUS stayed more consistent than the rest of the top eight with a giant piece of carbon fibre stuck to one of the most important parts of the car.

## Red Bull Racing vs. McLaren

![Top Ten Lap Time Distribution](vis/2026-top-ten-lap-time-distribution.png)

McLaren had the second-quickest pace in the field, but they got there differently from everyone else. With the high loads and high tyre degradation, the hard was the fastest tyre for every team except McLaren, who set their fastest laps on the medium (see "Top Ten Lap Time Distribution"). That choice was central to their fight with Red Bull Racing (RBR) for third in the Constructors' Championship.

The McLarens were split by the Red Bulls at the start, and Lando Norris (NOR) had a terrible launch that dropped him to twelfth within the first 15 laps. All four cars made their first stop on lap 11 and settled onto the hard tyre. McLaren gained some ground when Isack Hadjar (HAD) went off track, damaging his front wing and spraying gravel onto Max Verstappen's (VER) car.

The decisive moment came in the second round of stops. VER pitted first, on lap 31, for fresh hards. McLaren reacted later and fitted new mediums, bringing in Oscar Piastri (PIA) on lap 33 and NOR on lap 38, with the two coming out either side of VER on his already warmed-up hards. The gamble worked for a few laps: NOR and PIA were lapping faster than VER. Then the degradation hit hard. By lap 45, 12 laps into PIA's final stint and 7 into NOR's, both McLarens were slower than VER. Fortunately for them, the damage VER picked up early in the race, combined with how hard it is to pass at Lusail, let PIA hold him off to secure P3.

## Bortoleto vs. Bearman

This was a big day for Gabriel Bortoleto (BOR), the second-year driver at Audi. In a tight fight with Haas for seventh in the Constructors' Championship, every point matters, and BOR brought home the final point ahead of rival Oliver Bearman (BEA).

His gamble was similar to McLaren's, only bolder. He ran the same medium–hard–medium strategy, but pitted earlier than anyone else in the analysis, on lap 9. That left about seven positions between the two until BEA made his first stop on lap 13, which put them neck and neck. What really decided the battle was Haas's choice to fit another set of mediums for BEA's second stint. In "Lap Times Over the Race", BEA's grey line drops off significantly compared with BOR's between laps 15 and 30, and BOR got ahead through the second round of stops.

BOR pitted for mediums on lap 30, while BEA went onto hards a lap later. Their pace was relatively close through the final stint (laps 31–57), but BOR kept the mediums alive long enough to hold off BEA and secure the final point.

## The Race at a Glance

These four charts cover the whole race and are referenced by name in the sections above.

**Strategies:** when each driver pitted and which compound they ran. Every driver in the analysis stopped twice.

![Strategies](vis/strategies.png)

**Position Over the Race:** how the order changed lap by lap, including the shuffles during the two rounds of pit stops (around laps 9–16 and 30–38).

![Position Over the Race](vis/position-over-the-race.png)

**Lap Times Over the Race:** every driver's lap times across all 57 laps. This is where tyre degradation, damage, and fresh-tyre pace show up.

![Lap Times Over the Race](vis/lap-time-s-over-the-race.png)

**Team Race Pace:** each team's lap times, ordered by median.

![Team Race Pace](vis/2026-qatar-gran-prix-team-race-pace.png)
