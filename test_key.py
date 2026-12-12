# test_key.py: quick check that the Firecrawl API key works

import os  # read values from environment variables
from dotenv import load_dotenv  # load the keys stored in the .env file
from firecrawl import Firecrawl  # Firecrawl client

load_dotenv()  # read the .env file
api_key = os.getenv("FIRECRAWL_API_KEY")  # get the key
if not api_key:  # the key is missing
    raise SystemExit("FIRECRAWL_API_KEY not found. Check your .env file.")  # stop with a message

firecrawl = Firecrawl(api_key=api_key)  # connect to Firecrawl
results = firecrawl.search("AI internships at startups in Chennai", limit=3)  # small test search

for item in results.web:  # go through each result
    print(item.title)  # show the title
    print(item.url)  # show the link
    print()  # blank line between results
