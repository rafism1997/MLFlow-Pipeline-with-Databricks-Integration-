import mlflow
import mlflow

mlflow.set_experiment("Nested Run")

with mlflow.start_run(run_name="parent_run") as parent_run:
    print(f"Parent run id : {parent_run.info.run_id}")
    mlflow.log_param("theta","100")
    with mlflow.start_run(run_name="child_run1", nested=True) as child_run1:
        print(f"Child run id : {child_run1.info.run_id}")
    with mlflow.start_run(run_name="child_run2", nested=True) as child_run2:
        print(f"Child run id : {child_run2.info.run_id}")
    with mlflow.start_run(run_name="child_run3", nested=True) as child_run3:
        print(f"Child run id : {child_run3.info.run_id}")
   
   

        
        
        