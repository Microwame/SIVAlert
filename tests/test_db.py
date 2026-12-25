import os
import sys

from dotenv import load_dotenv

from sivalert.API.authentication import check_key

load_dotenv(".env")

RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

key = os.getenv("TEST_API_KEY")

if key is None:
    print(
        f"{RED}Error:{RESET} Please insert a TEST_API_KEY to a .env file containing a valid api key"
    )
    sys.exit(0)

if check_key(key):
    print(f"{GREEN}Database lookup working!{RESET}")
else:
    print(f"{RED}Error:{RESET} Database lookup not working or key is wrong")
