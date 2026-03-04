import os
import yaml
import pandas as pd
from feature_extractor import compute_brisque_scores
from predict import classify_frames

def load_config(env):
    with open(f"config/{env}_config.yaml") as f:
        return yaml.safe_load(f)

def run_etl(env="dev"):
    config = load_config(env)
    image_folder = config["image_folder"]
    output_folder = config["output_folder"]
    threshold = config["score_threshold"]
    batch_size = config["batch_size"]

    os.makedirs(output_folder, exist_ok=True)
    all_images = [os.path.join(image_folder, f) for f in os.listdir(image_folder)]
    results = []

    for i in range(0, len(all_images), batch_size):
        batch = all_images[i:i+batch_size]
        for img_path in batch:
            score = compute_brisque_scores(img_path)
            classification = classify_frames(score, threshold)
            results.append((os.path.basename(img_path), score, classification))

    output_csv = os.path.join(output_folder, "results.csv")
    pd.DataFrame(results, columns=["filename", "score", "classification"]).to_csv(output_csv, index=False)
    print(f"[{env.upper()}] ETL complete. Results saved to {output_csv}")

if __name__ == "__main__":
    run_etl("dev")