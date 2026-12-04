import random
prisoner_job_scores = [
  [50, 50, 50],
  [60, 60, 60],
  [70, 70, 70],
]

prisoners = {
  1: "john",
  2: "david",
  3: "daniel",
  4: "luke",
  5: "mark",
  6: "dewayne",
  7: "peter",
}

def evaluate_jobs(job_scores, prisoners):
  results = []
  
  for job in prisoner_job_scores:
    total = sum(job)
    number = random.randint(1, 7)
    name = prisoners[number]

    status = "denied" if total < 180 else "approved"

    results.append({
      "name": name,
      "total": total,
      "status": status
    })

  return results
    
data = evaluate_jobs(prisoner_job_scores, prisoners)
print(data)
