# roygbv...
# traverse through the string by the given input program

intmap = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

with open("input.txt", "r") as file:
    program = (file.read()).strip()

# part 1
# total distance by the given program

tot_dist = 0
cur_wp = 1

for waypoint in program:
    steps = (6 + intmap[waypoint] - cur_wp) % 6

    if steps==0:
        tot_dist += 6
    else:
        tot_dist += steps

    cur_wp = intmap[waypoint]

print(tot_dist)

# part 2
# maximum distance by rearranging the waypoints of the given program

num_waypoints = len(program)

max_possible_dist = num_waypoints * 6       # considering all are 'r'

    # consider the shift from one color of waypoint to another as transition
    # subtract transitions from the max_possible_dist

last_wp = 'r'
for color in intmap:
    if color in program:
        print(color)
        max_possible_dist += intmap[last_wp] - intmap[color]
        last_wp = color

print(max_possible_dist)
