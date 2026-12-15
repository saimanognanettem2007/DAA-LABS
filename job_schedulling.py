def job_schedule(jobs):
    jobs.sort(key=lambda x: x[2], reverse=True)
    n=len(jobs)
    max_deadline=max(job[1] for job in jobs)
    job_array=[-1]*max_deadline
    for job_id,dead,prof in jobs:
        for slots in range(max_deadline-1,-1,-1):
            if(job_array[slots]==-1):
                job_array[slots]=job_id 
                break
    return job_array



jobs=[('j1',3,30),('j2',1,10),('j3',2,30),('j4',3,50),('j5',2,40)]
print(job_schedule(jobs))