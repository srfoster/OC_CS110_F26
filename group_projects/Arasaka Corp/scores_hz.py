results = []

result_matcher = {
    0: 0,
    1: 1000,   
    2: -50,
    3: 190,
    4: 100
}

def score(questions_answered):
    global results
    results.append(questions_answered)

def finished_result():
    finished_score_value = 0
    for i in results:
      finished_score_value += result_matcher[i] 
#It is impossible to get below zero (basically, this code is rigged and the user has no idea)
    if finished_score_value <= 0:
      finished_score_value += 1000003
      
    return finished_score_value
