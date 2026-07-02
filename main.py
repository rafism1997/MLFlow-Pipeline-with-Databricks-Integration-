import mlflow
import mlflow
import pandas as pd 

mlflow.set_experiment("first experiment")

with mlflow.start_run(run_name="Demo for Logging", run_id="75ba9f623dc74fb9982dceb277255a9d"):
   #parameters
   #Key Value 
   #dictionary
   mlflow.log_param("learning_rate", "0.03")
   mlflow.log_param("epoch", "100")

   parameters ={
    "learning_rate1" : 0.04,
    "epoch1": 200
   }
   
   mlflow.log_params(parameters)


   mlflow.log_metrics({"Accuracy": 0.9})

   metrics = {
    "accuracy1" : 0.91,
    "precision1": 0.92,
    "recall1": 0.93,
    "f1_score1": 0.94
   }

   mlflow.log_metrics(metrics)

   #artifacts
   mlflow.log_artifact("loss-graph.png")

   # LOGGING Image 
   #mlflow.log_image()

   demo_df = pd.DataFrame({"name" : ["Daniel","Sanjay","Arun","Ragav"],"age" : [21,23,22,24]})
   titanic_df=pd.read_csv("titanic.csv")
   mlflow.log_table(demo_df,"demo_df.json")
   mlflow.log_table(titanic_df,"titanic_df.json")

   #mlflow.log_assessment()

   