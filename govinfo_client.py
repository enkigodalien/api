import requests
import os

def get_api_base_url():
    """
    Returns the API base URL from an environment variable or a default.
    """
    return os.environ.get("API_BASE_URL", "https://api.govinfo.gov")

def get_govinfo_collections():
    """
    Fetches the list of collections from the govinfo API.
    """
    base_url = get_api_base_url()
    api_key = os.environ.get("GOVINFO_API_KEY", "DEMO_KEY")

    # Construct the URL, adding the API key only if it's not the mock server
    if "api.govinfo.gov" in base_url:
        url = f"{base_url}/collections?api_key={api_key}"
    else:
        url = f"{base_url}/collections"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        return data.get("collections", [])
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

def main():
    """
    Main function to display the govinfo collections.
    """
    base_url = get_api_base_url()
    print(f"Attempting to fetch collections from: {base_url}")

    collections = get_govinfo_collections()
    if collections:
        print("\nGovinfo API Collections:")
        print("------------------------")
        for collection in collections:
            code = collection.get('collectionCode', 'N/A')
            name = collection.get('collectionName', 'N/A')
            print(f"- {code}: {name}")
        print("------------------------")
        print(f"Total collections found: {len(collections)}")

if __name__ == "__main__":
    main()
