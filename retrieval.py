from difflib import SequenceMatcher

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()


def retrieve(query, pyramid):
    best_score = 0
    best_answer = None

    for node in pyramid:
        layers = [
            node.raw_text,
            node.summary,
            node.category,
            " ".join(node.distilled)
        ]

        for layer in layers:
            score = similarity(query, layer)
            if score > best_score:
                best_score = score
                best_answer = layer

    return best_answer