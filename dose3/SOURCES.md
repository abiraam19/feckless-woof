# One Dose a Day (Episode 3)

## It is a simulation
`sim.py` runs three identical villages of 100 people for 30 days. The people, their daily meetings and their luck are the same in all three; only the rule for the one daily dose changes (Red: the sickest first. Blue: the guards first. Gold: whoever meets the most people first). The film shows seed 321, the run closest to the typical result of 1,000 runs. Every count, line and dose on screen comes from `sim.json`.
- The rules are invented: how easily it spreads, two days without symptoms, turning about a week after infection, and how the night attacks work. They were set so an outbreak neither dies out at once nor wipes everyone out at once. With other settings the ranking can change (when it spreads slowly, treating the sickest does best). It is not medical advice or a forecast.
- Over 1,000 runs with these settings, Gold kept the most people alive in 814, Red in 142, Blue in 15, with 29 ties.

- Day 30: Red 16 alive after 16 doses, Blue 19 after 19 (all guards), Gold 35 after 20. Fifteen of Gold's survivors never had a dose.
- The one dose: `onedose.py` throws away each dose in turn, with every other dose still going to the same person on the same day. In Gold, losing the day 4 dose (person 33, the flower seller) leaves 17 alive instead of 35. The bar chart shows the same test for all 20 of Gold's doses.

## Real things behind the story
- People can pass on some real infections before they feel ill.
- Protecting the people with the most contacts is a real idea in network epidemiology: Pastor-Satorras and Vespignani, "Immunization of complex networks", Physical Review E 65, 036104 (2002).

## Drawn for the story
The island, the villages, the people, the trader, the boy and the infected. No news clips, films, games or real places are used.

## Sound
Narrator: VoxCPM2 (Apache 2.0). Score: original, played with MuseScore General (MIT). All effects are synthesised.
