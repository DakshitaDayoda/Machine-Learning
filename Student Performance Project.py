import pickle

print("WELCOME")
print("Student Performance Prediction")

StudyHours = int(input("Enter Hours Studied ::"))
PrevScores = int(input("Enter Previous Scores ::"))
Excurr = int(input("Enter Extra curricular Activities ::"))	
SleepHour = int(input("Enter Sleeping Hour ::"))
SamplePapers = int(input("Enter Sample Question Papers Practiced ::"))

print(StudyHours,PrevScores,Excurr,SleepHour,SamplePapers)

with open("C:\\Users\\user\\Desktop\\Dakshita\\Machine Learning\\Model\\StudentPerformanceModel.pkl","rb") as file:
    model = pickle.load(file)

Prediction = model.predict([[StudyHours,PrevScores,Excurr,SleepHour,SamplePapers]])[0]

print("Your performance Score is :: ",Prediction)

