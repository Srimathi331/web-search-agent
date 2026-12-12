# search.py: searches the web with Firecrawl and returns clean page text

import os  # read values from environment variables
from dotenv import load_dotenv  # load the keys stored in the .env file
from firecrawl import Firecrawl  # Firecrawl client for web search and scraping
import re  # regular expressions, used to find and replace text patterns

def clean(text):  # remove clutter so the model receives less useless text
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)       # remove images
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)   # keep link text, drop URL
    return re.sub(r"\n\s*\n+", "\n", text)                  # remove blank lines

load_dotenv()  # read .env so the API key becomes available
firecrawl = Firecrawl(api_key=os.getenv("FIRECRAWL_API_KEY"))  # connect to Firecrawl with your key


def search_web(question, limit=5, tbs=None):  # limit = number of results, tbs = time filter
    results = firecrawl.search(  # send one search request
        question,  # the words to search for
        limit=limit,  # ask for at most this many results
        tbs=tbs,  # only recent pages if set, for example "qdr:w" = past week
        scrape_options={"formats": ["markdown"]},  # also return each page's text as markdown
    )  # end of the search request

    pages = []  # empty list that will hold the readable pages
    for item in results.web or []:  # go through the results (empty list if there are none)
        # a page that could not be scraped has no markdown
        text = getattr(item, "markdown", None)  # get the page text, or None if it is missing
        if not text:  # if the page has no text
            continue  # skip it and move to the next result
        meta = item.metadata  # page information such as title and address
        pages.append({  # add this page to the list
            "title": meta.title,  # the page title
            "url": meta.source_url or meta.url,  # the page link, used for citations
            "text": clean(text)[:3000],  # keep the model input small
        })  # end of this page's details
    return pages  # hand the readable pages back to the caller


if __name__ == "__main__":  # runs only with "python search.py", not when imported
    for page in search_web("AI internships at startups in Chennai"):  # sample search for testing
        print(page["title"])  # show the title
        print(page["url"])  # show the link
        print(page["text"][:300])  # show the first 300 characters of the text
        print("-" * 60)  # print a divider line between pages
