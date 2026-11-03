from claim_review.reader import RecordedReader


class FakeEmbedder:
    """Gives every text the same vector, so only keyword search separates clauses."""

    def embed(self, texts):
        return [[1.0, 0.0] for _ in texts]


class SpyReader(RecordedReader):
    def __init__(self, answers):
        super().__init__(answers)
        self.passages = {}

    def answer(self, question, passages):
        self.passages[question.id] = passages
        return super().answer(question, passages)
