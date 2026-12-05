results = []
result_matcher = {0:0, 1:6969, 2: 420, 3: 5, 4: -25}
def scores(question_answered):
    global results
    results.append(question_answered)

def final_result():
    final_score = 0
    for i in results:
        final_score += result_matcher[i]
    #nobody has zero inherent bias
    if final_score <= 0:
        final_score += 1000
    return final_score

