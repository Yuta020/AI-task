import json
import re
import collections

#stopwords
STOPWORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to", "from",
    "or", "can", "how", "what", "after", "a", "in", "it",
    "of", "for", "are", "this", "that", "at", "by", "an"
}

def clean_tickets(tickets):
    cleaned= []
    seen_ids = set()

    for ticket in tickets:

        ticket_id = ticket.get("ticket_id")
        query = ticket.get("query")

        #remove duplicate tickets

        if ticket_id in seen_ids:
            continue

        query = ticket.get("query")
        if not query or not query.strip():
            continue

        # Strip whitespace and remove HTML tags
        query = query.strip()
        
        query = re.sub(r'<[^>]+>', '', query)

        seen_ids.add(ticket["ticket_id"])
        ticket["query"] = query
        cleaned.append(ticket)

    return cleaned

def preprocess_text(text):

    # convert to lowercase
    text = text.lower()

    # remove punctuation and special characters
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # tokenize text
    tokens = text.split()

    # remove stop words
    tokens = [
        word for word in tokens
        if word not in STOPWORDS
    ]

    return tokens

def analyze_tickets(cleaned_tickets):
    category_counts = {}
    all_tokens = []

    for ticket in cleaned_tickets:
        # count per category
        cat = ticket["category"]
        category_counts[cat] = category_counts.get(cat, 0) + 1

        # collect all tokens
        tokens = preprocess_text(ticket["query"])
        all_tokens.extend(tokens)

    # Top 5 keywords
    top_keywords = collections.Counter(all_tokens).most_common(5)

    print("Tickets per category:", category_counts)
    print("Top 5 keywords:", top_keywords)

    return category_counts, top_keywords

def save_cleaned(cleaned_tickets):
    output = []

    for ticket in cleaned_tickets:
        output.append({
            "ticket_id": ticket["ticket_id"],
            "category": ticket["category"],
            "status": ticket["status"],
            "cleaned_query": ticket["query"],
            "tokens": preprocess_text(ticket["query"])
        })

    with open("data/cleaned_tickets.json", "w") as f:
        json.dump(output, f, indent=2)

    print("Saved to data/cleaned_tickets.json")

def main():
    with open("data/support_tickets.json", "r") as f:
        tickets = json.load(f)

    cleaned = clean_tickets(tickets)
    analyze_tickets(cleaned)
    save_cleaned(cleaned)

if __name__ == "__main__":
    main()