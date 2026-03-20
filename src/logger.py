import logging
import os
from datetime import datetime

# 1. Define the filename
LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

# 2. Define the directory path (Just the 'logs' folder)
logs_dir = os.path.join(os.getcwd(), "logs")

# 3. Create the directory if it doesn't exist
os.makedirs(logs_dir, exist_ok=True)

# 4. Define the full path to the log file inside that directory
LOG_FILE_PATH = os.path.join(logs_dir, LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[%(asctime)s] %(lineno)d %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

if __name__ == "__main__":
    logging.info("Logging has started")