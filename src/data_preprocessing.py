import pandas as pd
import yaml
import os

def load_params(params_path="config/params.yaml"):
    with open(params_path, "r") as file:
        return yaml.safe_load(file)

def preprocess_data():
    params = load_params()
    raw_data_path = params["data"]["raw_dataset_csv"]
    processed_data_path = params["data"]["processed_dataset_csv"]
    
    print(f"Loading data from {raw_data_path}...")
    df = pd.read_csv(raw_data_path)
    
    print("Preprocessing data...")
    # One-hot encoding for categorical variables
    df_processed = pd.get_dummies(df, columns=['category', 'budget'])
    
    # Create directory if not exists
    os.makedirs(os.path.dirname(processed_data_path), exist_ok=True)
    
    print(f"Saving processed data to {processed_data_path}...")
    df_processed.to_csv(processed_data_path, index=False)
    print("Data preprocessing completed.")

if __name__ == "__main__":
    preprocess_data()
