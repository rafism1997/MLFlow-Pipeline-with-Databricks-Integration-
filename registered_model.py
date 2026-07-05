import mlflow

model_uri = "models:/best_production_model/2"

mlflow_model =mlflow.sklearn.load_model(model_uri)


print(mlflow_model)
