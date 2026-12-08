def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    total = 0

    for i in range(len(scores)):
        total += (scores[i]*(weights[i]))
    return total / sum(weights)
