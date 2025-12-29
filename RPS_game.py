import random

def play(player1, player2, num_games, name="", verbose=False):
    p1_score = 0
    p2_score = 0
    ties = 0

    p1_prev = ""
    p2_prev = ""

    for _ in range(num_games):
        p1 = player1(p2_prev)
        p2 = player2(p1_prev)

        if p1 == p2:
            ties += 1
        elif (p1 == "R" and p2 == "S") or (p1 == "P" and p2 == "R") or (p1 == "S" and p2 == "P"):
            p1_score += 1
        else:
            p2_score += 1

        p1_prev = p1
        p2_prev = p2

    win_rate = (float(p1_score) / num_games) * 100

    print("\nAgainst {}:".format(name))
    print("Wins: {} | Losses: {} | Ties: {}".format(p1_score, p2_score, ties))
    print("Winning Rate: {:.2f}%".format(win_rate))

    return win_rate


# ---------------- BOTS ---------------- #

def quincy(prev_play, counter=[0]):
    counter[0] += 1
    return ["R", "R", "P", "P", "S"][counter[0] % 5]


def mrugesh(prev_opponent_play, opponent_history=[]):
    if prev_opponent_play != "":
        opponent_history.append(prev_opponent_play)

    if len(opponent_history) > 10:
        opponent_history.pop(0)

    if not opponent_history:
        return random.choice(["R", "P", "S"])

    most_frequent = max(set(opponent_history), key=opponent_history.count)
    return {"R": "P", "P": "S", "S": "R"}[most_frequent]


def abbey(prev_opponent_play, opponent_history=[], play_order={}):
    if prev_opponent_play != "":
        opponent_history.append(prev_opponent_play)

    if len(opponent_history) < 2:
        return random.choice(["R", "P", "S"])

    last_two = "".join(opponent_history[-2:])
    play_order[last_two] = play_order.get(last_two, 0) + 1

    prediction = max(play_order, key=play_order.get)[-1]
    return {"R": "P", "P": "S", "S": "R"}[prediction]


def kris(prev_opponent_play):
    if prev_opponent_play == "":
        return random.choice(["R", "P", "S"])
    return {"R": "P", "P": "S", "S": "R"}[prev_opponent_play]
