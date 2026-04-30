import pandas as pd
import pickle
import yaml
import numpy as np

def load_params(params_path="config/params.yaml"):
    with open(params_path, "r") as file:
        return yaml.safe_load(file)

def recommend_places(category, budget, preference=""):
    params = load_params()
    processed_data_path = params["data"]["processed_dataset_csv"]
    raw_data_path = params["data"]["raw_dataset_csv"]
    model_path = params["model"]["model_path"]
    algorithm = params["model"]["algorithm"]
    
    df_raw = pd.read_csv(raw_data_path)
    df_processed = pd.read_csv(processed_data_path)
    
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
        
    # Find matching items based on user input
    # Since this is a simple content-based recommender, we construct an ideal profile
    # and find the closest matches.
    
    # Create an ideal input vector
    features = df_processed.drop(columns=['place_name']).columns
    ideal_vector = pd.DataFrame(0, index=[0], columns=features)
    
    if f"category_{category.lower()}" in ideal_vector.columns:
        ideal_vector[f"category_{category.lower()}"] = 1
    if f"budget_{budget.lower()}" in ideal_vector.columns:
        ideal_vector[f"budget_{budget.lower()}"] = 1
    
    # Use rating as a multiplier or just assume high rating is better
    ideal_vector['rating'] = 5.0
    
    if algorithm == "cosine_similarity":
        # Compute similarity against all items
        from sklearn.metrics.pairwise import cosine_similarity
        item_features = df_processed.drop(columns=['place_name'])
        similarities = cosine_similarity(ideal_vector, item_features)[0]
        
        # Get top 5 indices
        top_indices = similarities.argsort()[-5:][::-1]
    else:
        # KNN approach
        distances, indices = model.kneighbors(ideal_vector, n_neighbors=5)
        top_indices = indices[0]
        
    recommendations = df_raw.iloc[top_indices]['place_name'].tolist()
    return recommendations

if __name__ == "__main__":
    print(recommend_places("Beach", "Medium"))
