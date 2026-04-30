import pandas as pd
import yaml
import pickle
import os
import mlflow
import mlflow.sklearn
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.neighbors import NearestNeighbors

def load_params(params_path="config/params.yaml"):
    with open(params_path, "r") as file:
        return yaml.safe_load(file)

def train_model():
    params = load_params()
    processed_data_path = params["data"]["processed_dataset_csv"]
    model_path = params["model"]["model_path"]
    algorithm = params["model"]["algorithm"]
    
    df = pd.read_csv(processed_data_path)
    features = df.drop(columns=['place_name'])
    
    mlflow.set_experiment("Goa Recommendation System")
    with mlflow.start_run():
        mlflow.log_param("model", algorithm)
        
        if algorithm == "cosine_similarity":
            print("Calculating cosine similarity...")
            similarity_matrix = cosine_similarity(features)
            model_artifact = similarity_matrix
            mlflow.log_metric("similarity_matrix_shape", similarity_matrix.shape[0])
        else:
            print("Training KNN model...")
            knn = NearestNeighbors(n_neighbors=5, metric='cosine')
            knn.fit(features)
            model_artifact = knn
            mlflow.log_metric("n_neighbors", 5)
        
        # Save the model
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        with open(model_path, 'wb') as f:
            pickle.dump(model_artifact, f)
            
        print(f"Model saved to {model_path}")
        
        # Log model with MLFlow
        mlflow.log_artifact(model_path)
        print("Model logged to MLFlow.")

if __name__ == "__main__":
    train_model()
