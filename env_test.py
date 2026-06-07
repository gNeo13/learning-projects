from dotenv import load_dotenv
import os

load_dotenv()

name = os.environ.get("SECRET_NAME")
code = os.environ.get("SECRET_CODE")

print(f"NAME: {name}")
print(f"CODE: {code}")
