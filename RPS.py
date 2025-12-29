import random

def player(prev_play, opponent_history=[]):
    if prev_play == "":
        del opponent_history[:]
        return random.choice(["R", "P", "S"])

    opponent_history.append(prev_play)

    counter = {"R": "P", "P": "S", "S": "R"}

    def predict(history, length=3):
        if len(history) < length * 2:
            return None
        pattern = history[-length:]
        for i in range(len(history) - length * 2):
            if history[i:i+length] == pattern:
                return history[i+length]
        return None

    prediction = predict(opponent_history)
    if prediction:
        return counter[prediction]

    most_common = max(set(opponent_history), key=opponent_history.count)
    return counter[most_common]
