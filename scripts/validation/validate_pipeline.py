from validate_images import validate_images
from validate_csv import validate_csv
import yaml
import os

cfg = yaml.safe_load(open("config/qa_config.yaml"))
validate_images(cfg["image_folder"])
output_file = os.path.join(cfg["output_folder"], "results.csv")
if os.path.exists(output_file):
    validate_csv(output_file)
else:
    print("Warning: Results CSV does not exist yet.")