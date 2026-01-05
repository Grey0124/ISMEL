import asyncio
import json
import time
from Bio import Entrez

# --- CONFIGURATION ---
YOUR_EMAIL = "gamma8287@gmail.com"  # Required by NCBI
SEARCH_TOPIC = "alzheimer disease"
MAX_RESULTS = 50
OUTPUT_FILE = "my_custom_data2.json"

def fetch_pubmed_data():
    Entrez.email = YOUR_EMAIL
    
    print(f"1. Searching PubMed for: {SEARCH_TOPIC}...")
    # CHANGED: db="pubmed" instead of "pmc" to ensure compatibility
    search_handle = Entrez.esearch(
        db="pubmed", 
        term=SEARCH_TOPIC, 
        retmax=MAX_RESULTS, 
        sort="relevance"
    )
    search_results = Entrez.read(search_handle)
    search_handle.close()
    
    id_list = search_results["IdList"]
    print(f"   Found {len(id_list)} articles.")
    
    if not id_list:
        return []

    print("2. Fetching article details...")
    # CHANGED: db="pubmed" to match the search IDs
    fetch_handle = Entrez.efetch(
        db="pubmed", 
        id=",".join(id_list), 
        rettype="medline", 
        retmode="xml"
    )
    data = Entrez.read(fetch_handle)
    fetch_handle.close()
    
    articles_list = []
    
    # Parse the standard PubMed XML response
    if "PubmedArticle" in data:
        for entry in data["PubmedArticle"]:
            try:
                medline = entry["MedlineCitation"]
                article = medline["Article"]
                
                # Extract Title
                title = article.get("ArticleTitle", "")
                
                # Extract Abstract
                abstract_text = ""
                if "Abstract" in article and "AbstractText" in article["Abstract"]:
                    # Join multiple paragraphs if they exist
                    abstract_parts = article["Abstract"]["AbstractText"]
                    abstract_text = " ".join([str(x) for x in abstract_parts])
                
                # Only keep articles that have an abstract
                if abstract_text:
                    articles_list.append({
                        "title": title,
                        "abstract": abstract_text,
                        "metadata": {
                            "pmid": str(medline.get("PMID", "")),
                            "journal": article.get("Journal", {}).get("Title", ""),
                            "year": article.get("Journal", {}).get("JournalIssue", {}).get("PubDate", {}).get("Year", "")
                        }
                    })
            except Exception as e:
                print(f"Skipping an article due to parse error: {e}")
                continue

    return articles_list

if __name__ == "__main__":
    try:
        articles = fetch_pubmed_data()
        
        if articles:
            with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
                json.dump(articles, f, indent=2, ensure_ascii=False)
            print(f"\nSuccess! Saved {len(articles)} articles to {OUTPUT_FILE}")
        else:
            print("\nNo articles with abstracts were found.")
            
    except Exception as e:
        print(f"\nError: {e}")