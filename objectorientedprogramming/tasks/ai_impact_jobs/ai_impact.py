import csv

class AiDataSet:

    data:list

    def __init__(self):

        file_path="objectorientedprogramming\\ai_impact_jobs\\AI_Impact_on_Jobs_2030.csv"

        fr=open(file_path,"r",encoding="utf-8")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def total_records(self):

        print(len(self.data))

    def first_record(self):

        print(self.data[0])

    def fresher_jobs_count(self):

        fresher_jobs=[j for j in self.data if int(j.get("Years_Experience"))==0]

        print(len(fresher_jobs))

    def risk_cat(self):

        risk_cats=[j.get("Risk_Category") for j in self.data]

        jobs_in_risk_cats={r:risk_cats.count(r) for r in risk_cats}

        print(jobs_in_risk_cats)

    def low_ai_exp(self):

        ai_exps=[float(j.get("AI_Exposure_Index")) for j in self.data]

        min_exp=min(ai_exps)

        low_ai_exp_jobs=[j.get("Job_Title") for j in self.data if float(j.get("AI_Exposure_Index"))==min_exp]

        print(low_ai_exp_jobs)

    def highest_salary_job(self):

        salary=[int(j.get("Average_Salary")) for j in self.data]

        max_salary=max(salary)

        highest_salary_j=[j.get("Job_Title") for j in self.data if int(j.get("Average_Salary"))==max_salary]

        print(highest_salary_j)

    def ed_level_counts(self):

        ed_levels=[j.get("Education_Level") for j in self.data]

        ed_level_jobs={e:ed_levels.count(e) for e in ed_levels}

        print(ed_level_jobs)

    def unique_jobs(self):

        jobs={j.get("Job_Title") for j in self.data}

        print(jobs)

    def jobs_count(self):

        jobs=[j.get("Job_Title") for j in self.data]

        jobs_c={j:jobs.count(j) for j in jobs}

        print(jobs_c)

    def high_techgrowthfactor(self):

        tgf=[float(j.get("Tech_Growth_Factor")) for j in self.data]

        max_tgf=max(tgf)

        max_tgf_jobs=[j.get("Job_Title") for j in self.data if float(j.get("Tech_Growth_Factor"))==max_tgf]

        print(max_tgf_jobs)


ai_instance=AiDataSet()

ai_instance.total_records()

ai_instance.first_record()

ai_instance.fresher_jobs_count()

ai_instance.risk_cat()

ai_instance.low_ai_exp()

ai_instance.highest_salary_job()

ai_instance.ed_level_counts()

ai_instance.unique_jobs()

ai_instance.jobs_count()

ai_instance.high_techgrowthfactor()