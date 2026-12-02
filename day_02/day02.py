with open('input.txt') as robot_track:
    track_list = robot_track.read().strip()


waypoints = list('roygbv')

def calculate_steps(journey):
    
    start_point = 'r'
    steps = 0

    for destination in journey:
    
        if start_point == destination:
            steps += 6
            continue
        elif waypoints.index(destination) > waypoints.index(start_point):
            steps += waypoints.index(destination) - waypoints.index(start_point)
        else:
            steps += (6 - (waypoints.index(start_point) - waypoints.index(destination)))
    
        start_point = destination
    
    return steps


rearrangement = dict.fromkeys('rvbgyo', 0)
for c in track_list:
    rearrangement[c] += 1
    

print("The robot walked: " + str(calculate_steps(track_list)))
print("The longest route the robot walked: " + str(calculate_steps(''.join(color * count for color, count in rearrangement.items()))))