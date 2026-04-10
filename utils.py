def summarize(text):
    return text[:80] + "..."

def categorize(text):
    if "AI" in text or "model" in text:
        return "Technology"
    elif "finance" in text:
        return "Finance"
    return "General"

def distill(text):
    words = list(set(text.split()))
    return words[:8]