from utils import summarize, categorize, distill

class KnowledgeNode:
    def __init__(self, raw_text):
        self.raw_text = raw_text
        self.summary = summarize(raw_text)
        self.category = categorize(raw_text)
        self.distilled = distill(raw_text)


def build_pyramid(chunks):
    return [KnowledgeNode(chunk) for chunk in chunks]