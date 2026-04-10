def sliding_window(text, window_size=200, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + window_size
        chunks.append(text[start:end])
        start += window_size - overlap

    return chunks