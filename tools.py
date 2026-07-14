# from pathlib import Path



# DATA_DIR = Path("./data/raw")

# DATA_DIR.exists()

# for file in DATA_DIR.glob("*.csv"):
#     print(file.name)


# from pathlib import Path

# # Create the directory structure first
# folders = ["data/raw", "data/processed"]
# for folder in folders:
#     Path(folder).mkdir(parents=True, exist_ok=True)

# DATA_DIR = Path("./data/raw")

# # Check if directory exists
# print(f"Directory exists: {DATA_DIR.exists()}")

# # List all CSV files
# csv_files = list(DATA_DIR.glob("*.csv"))
# print(f"Found {len(csv_files)} CSV files")

# for file in csv_files:
#     print(file.name)
    
import kagglehub

# Download the dataset
path = kagglehub.dataset_download("olistbr/brazilian-ecommerce")

print("Path to dataset files:", path)