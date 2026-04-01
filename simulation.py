import numpy as np

def simulate_migration(fragments, voltage, time):
    """
    Simulate migration distance based on fragment size
    Smaller fragments move further
    """

    distances = []

    for size in fragments:
        mobility = 1 / np.log(size)  # inverse log relation
        distance = mobility * voltage * time
        distances.append(distance)

    return np.array(distances)