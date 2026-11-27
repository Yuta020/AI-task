import requests
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

FALLBACK_POSTS = [
    {
        "doc_id": 101,
        "title": "Fallback Document 1",
        "content": "This is a mock document returned when the API is unavailable.",
        "word_count": 11
    },
    {
        "doc_id": 102,
        "title": "Fallback Document 2",
        "content": "Please check your network connection and try again later.",
        "word_count": 9
    }
]

def fetch_posts(url, timeout=10):
    logging.info("Fetching posts from: %s", url)

    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()   # raises error if status is 4xx or 5xx

        logging.info(
            "Request successful. Status code: %d", 
            response.status_code)
        return response.json()[:5]    # return only first 5 posts

    except requests.exceptions.Timeout:
        logging.warning("Request timed out. Returning fallback data.")
        return FALLBACK_POSTS

    except requests.exceptions.ConnectionError:
        logging.warning("Connection error. Returning fallback data.")
        return FALLBACK_POSTS

    except requests.exceptions.HTTPError as e:
        logging.warning("HTTP error occurred: %s. Returning fallback data.", e)
        return FALLBACK_POSTS

def transform_posts(raw_posts):
    transformed = []

    for post in raw_posts:
        transformed.append({
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": post["body"].replace("\n", " ").strip(),
            "word_count": len(post["body"].split())
        })

    return transformed

def main():
    url = "https://jsonplaceholder.typicode.com/posts"
    raw_posts = fetch_posts(url)

    if raw_posts and "doc_id" in raw_posts[0]:
        documents = raw_posts
    else:
        documents = transform_posts(raw_posts)

    for doc in documents:
        print(f"\nID: {doc['doc_id']}")
        print(f"Title: {doc['title']}")
        print(f"Content: {doc['content'][:80]}...")
        print(f"Word Count: {doc['word_count']}")

if __name__ == "__main__":
    main()