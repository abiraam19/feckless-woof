# Walls vs. Wheels, Episode 2: Winter Decides

Day 181 to 365 (28 November to 31 May). 16 lines, 351 words. The last line runs into the first: "...what's coming. It's / Winter."

1. **Day 181+** (`winter`): Winter. And one of these two groups is about to run out of food.
2. **Look back** (`recap`): Six months ago, two hundred people got trapped on this island. A hundred built a wall. A hundred kept moving. And the infected couldn't finish either one.
3. **Day 181** (`count`): Day one hundred eighty one. Ninety six behind the wall, with forty days of food. Seventy two on the road, with twenty one.
4. **December** (`ice`): Then the river freezes. It was the one thing slowing the infected down. Now they just walk across.
5. **Day 204** (`cough`): Day two hundred four. Somebody inside the gate starts coughing. A wall can't stop that. Two people die.
6. **Day 211** (`buses`): Day two hundred eleven. About a hundred infected find the buses in the snow. One person doesn't make it back on board.
7. **Day 181-247** (`empty`): The Walls cut every plate by more than a third. But on day two hundred forty seven, the last potato is gone. And people start to starve.
8. **Day 247-273** (`drive`): The Wheels can still drive to food. But by day two hundred seventy three, they're down to one day left. Two more go out on a run. They don't come back.
9. **Day 274** (`spring`): Then the snow melts, and the Walls plant again. But potatoes take a hundred and five days. The year ends two weeks before they're ready.
10. **Day 300** (`horde`): Day three hundred. Thirteen hundred infected hit the wall, in the dark. The people behind it are starving. And they still hold it.
11. **Day 300, dawn** (`road`): But out on the road, the buses are stuck in the mud. Sixteen people are gone by morning.
12. **Day 301-364** (`hide`): So now, we're hiding the count. Because the Wheels are finding food again. And the Walls are losing somebody every three days.
13. **Day 365** (`final`): Day three hundred sixty five. The Wheels. Thirty seven alive. The Walls. Fifty.
14. **1,000 runs** (`runs`): We ran it a thousand times. At six months, the Walls were ahead in nine hundred ninety nine. By the end, only seven hundred twenty two.
15. **The whole year** (`why`): And here's the thing. All year, the infected killed just four people behind that wall. Hunger killed forty one.
16. **Loop** (`end`): So the wall wins. But next time, before anyone cuts a single log, they'll fill a barn. Because now they all know what's coming. It's

## Where the numbers come from (`island/sim.json`, seed 546)
- Day 181: Walls 96 people, 40 days of food. Wheels 72 people, 21 days.
- Day 204: sickness, Walls lose 2 (96 to 94). Day 211: 99 infected attack the Wheels, 1 lost.
- Rationing rule: 62% plates once food is under 18 days, so "cut by more than a third".
- Day 247: Walls' food runs out, first hunger death. 41 hunger deaths by Day 365.
- Day 273: Wheels at 1 day of food, a supply run loses 2 (65 to 63).
- Spring is Day 274 (1 March). Potatoes take about 105 days (same input as Episode 1), so ready about Day 379, two weeks after Day 365.
- Day 300: 1,303 at the wall, 1 lost to them (another to hunger). 1,282 at the Wheels, 16 lost (60 to 44).
- Day 301 to 365: Walls 73 to 50, one every 2.8 days. Wheels' food 15 days, then 20.
- Day 365: Walls 50, Wheels 37. Walls ahead in 999 of 1,000 runs at Day 180 and 722 at Day 365.
- Infected killed 4 inside the Walls all year (hordes 2, attacks 2). Sickness killed 5, hunger 41: 100 - 50 = 50.

Invented colour, not simulated: the river freezing, the infected crossing it, the cough at the gate, the mud, the last potato, the barn.
