# The Light Across the Water, Episode 2: The Island With Power

16 lines, 349 words. The last line runs into the first: "...since the very first night, / this island has been flashing the same three words..."

1. **Every night** (`light`): This island has been flashing the same three words across the water, every single night. And nobody answers.
2. **Day 1** (`works`): One hundred people live here, at the old waterworks. They have a dam, power, clean water, and a hospital. What they don't have is soil.
3. **Year view** (`rules`): So we ran our simulation from this side. Same year, same tides, same infected. And this time, the clock is food.
4. **Day 1** (`shelf`): Day one ends with ninety four days of food on the shelf. They count every tin twice.
5. **Night 1** (`signal`): From the dam, they can see green fields on the other island. So a nurse climbs up with a lamp. Short. Long. Long.
6. **Days 2 to 60** (`fish`): While they wait, they fish. The nets bring in a little over a third of what they eat.
7. **The Farm's blackout** (`dark`): Then one night, every window on the other island goes dark. They fear the worst. And they keep flashing anyway.
8. **Day 70** (`greens`): Day seventy. Plenty of power, no soil. So they hang lamps in the turbine hall, and grow greens in trays of water.
9. **Day 92 to 121** (`ration`): Then winter shrinks the catch. By day one hundred twenty one, there's twenty five days of food left. So every plate gets cut by a third.
10. **Day 200** (`hold`): But it works. Day two hundred, and all one hundred are still alive.
11. **Day 200, night** (`boat`): So in thick fog, the nurse loads a boat and rows for the other side. And in every box are those three words. We have medicine.
12. **Same night** (`fire`): They burn her boat before it can land. She swims all the way home. And that night, she lights the lamp again.
13. **Day 306 to 365** (`hunger`): By July, the shelves are empty. Before the year is out, hunger takes twenty six people. And right across the water, the farm has a full year of food.
14. **Day 365, night** (`answer`): Then, day three hundred sixty five. A light comes on across the water. Somebody is finally answering. We have food.
15. **The same year, answered** (`shared`): So we ran the year again, but this time, they answer on night one. Apart, ninety five people live. Together, one hundred seventy nine.
16. **Rewind to night 1** (`end`): We tried it a thousand times, and sharing won every single time. All it ever took was one answer. Because since the very first night,

## Where each number comes from (all `light/sim.json`, a simulation with invented rules, not a forecast)
- 100 people: day 1. Day 1 ends with 94 days of food per person. 100 still alive on day 200, with 10 days of food.
- "A little over a third": fishing brings in 38 percent of each day's food outside winter (`light/sim.py`). In winter it is 26 percent, so "shrinks the catch". Lamp-lit greens add 18 percent from day 70.
- Day 121: first day at 25 days of food. Below that everyone eats 66 percent, so "cut by a third".
- July: stored food first shows 0 on day 306, which is 3 July when day 1 is 1 September. The Farm then holds 374 days of food per person for 31 people.
- 26 hunger deaths, first on day 312, last on day 363. The other 2 of the 28 deaths are tide attacks (days 218 and 246). 72 alive on day 365.
- Apart: 23 + 72 = 95. Shared from night one: 85 + 94 = 179. Sharing saved more people in all 1,000 runs. "Answered on night one" means the model trades food and medicine from day 1.

## Invented story, fits the numbers
The nurse, the lamp on the dam, the turbine-hall garden and the rowing trip. Nobody at the Works dies on day 200, so she gets home. Morse W is short, long, long.
