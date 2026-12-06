robot_program = "vbrvvbbvvrrbrgrgbvvvogobborbvbrggvvgrvbbvgbbbrrvbvbrgvvbrrbgbvbrovvvvoovvbvgorvvbvgbrbvbbrbrgrrrovvorbgrgbrvbvrrrvvvvrobbvrvborrrvbvrvvvorvrgbrbbbgvobbvvvgbobbggbggrrgbovogogvovogrogrvrgvbogbrgbgvorrboggvvvbvvggvvgggvbvorbrbvbvgbrrrvvbvbbgvvvbvbgbobgbgbvvrgroovrvbgbbrbrgbvvogvrrbgbbrvvvoorrrbbrgrgvggvvoovvgvogvbbgbvrvvvgrrbvbrovogbvvovgbgorbrggbrrbrvbrovbvvbrvorgvvrbgvvvoorbbgrvbbbrbrbbgvrrorvvrrbbbovgvrbvbrgbvbbvrvggrbovgbvvrvvvvovbvvorrrvvggogrbbvgbvovggbbgbrrvgrvvrrbovvrrbvvrvgvorobgvbobgrbggvvvbvgbggbrvvoovgbgvvrgrbvvvrrbborbbororvgvbbrrvvbbogrrvvbvobbrbbrvvbvvovvovbovbrbrgbgvbrgrvovvvvrgorrbgbbrgbbbbgrrbgrorrborvvbovovrbgogbgvbvbrrggrvbrbovrbvvrbrovgbgogvbovrrvrgbgrvvvrbggovbbbobbgogrvoovrgrrbobgvrbbbrvrbogbrrvbrovgggggbrovrbvvrbrrbgbvvbvorvbovgbgrgobobrobvvvgbggvboovrrvvbbbgbrvrbbvbbrbgrrbvvvbgvggoborvbbvboobgbbvbogbrrovoobbgvbrvgvborrgrrvvvbovovobrrbovgrvbrgvvgvvbovrgvobvrrvbrgbobbvvbbrgrorvrobbrbbvogbrvbbbvrgrovbvgvvoobobgogoogbbobggrbvrgvvrgbvvbvbgvbobroobobrbvrvbvrbgggovogvrgrbgrovrrvvbbgrrrgbvgrbobbv"
waypoint = "roygbv"

pos = 0
distance = 0

dist_matrix = {
    ('r', 'r'): 6, ('r', 'o'): 1, ('r', 'y'): 2, ('r', 'g'): 3, ('r', 'b'): 4, ('r', 'v'): 5,
    ('o', 'r'): 5, ('o', 'o'): 6, ('o', 'y'): 1, ('o', 'g'): 2, ('o', 'b'): 3, ('o', 'v'): 4,
    ('y', 'r'): 4, ('y', 'o'): 5, ('y', 'y'): 6, ('y', 'g'): 1, ('y', 'b'): 2, ('y', 'v'): 3,
    ('g', 'r'): 3, ('g', 'o'): 4, ('g', 'y'): 5, ('g', 'g'): 6, ('g', 'b'): 1, ('g', 'v'): 2,
    ('b', 'r'): 2, ('b', 'o'): 3, ('b', 'y'): 4, ('b', 'g'): 5, ('b', 'b'): 6, ('b', 'v'): 1,
    ('v', 'r'): 1, ('v', 'o'): 2, ('v', 'y'): 3, ('v', 'g'): 4, ('v', 'b'): 5, ('v', 'v'): 6,
}

print(dist_matrix['r', 'g']) 

for k in robot_program:
	distance += dist_matrix[waypoint[pos], k]
	pos = (pos + dist_matrix[waypoint[pos], k]) % 6
	
print(distance)

order = "rvbgyo"
robot_program_sorted = "".join(sorted(robot_program, key=order.index))

print(robot_program_sorted) 

pos = 0
distance = 0

for k in robot_program_sorted:
	distance += dist_matrix[waypoint[pos], k]
	pos = (pos + dist_matrix[waypoint[pos], k]) % 6
	
print(distance)
