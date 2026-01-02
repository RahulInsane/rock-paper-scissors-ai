import random

def player(prev_play, opponent_history=[]):
    # STEP 1: Reset history when a new match starts
    if prev_play == "":
        opponent_history.clear()
        return random.choice(["R", "P", "S"])
    # STEP 2: Save opponent's previous move
    opponent_history.append(prev_play)
    # STEP 3: If not enough data, play random
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])
    # STEP 4: Counter moves
    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }
    # STEP 5: Counter the most frequent recent move
    recent = opponent_history[-5:]
    most_common = max(set(recent), key=recent.count)
    move1 = counter[most_common]
    # STEP 6: Detect simple repetition pattern
    if len(opponent_history) >= 3 and opponent_history[-1] == opponent_history[-3]:
        move2 = counter[opponent_history[-1]]
    else:
        move2 = move1
    # STEP 7: Counter opponent's last move
    move3 = counter[opponent_history[-1]]
    # STEP 8: Randomly choose a smart strategy
    return random.choice([move1, move2, move3])
