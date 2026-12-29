class Note:
    """Жазба туралы мәліметтерді сақтайтын класс."""
    def __init__(self, title, text, tags):
        if not title:
            raise ValueError("Тақырып бос болмауы керек")

        self._title = title
        self._text = text
        self._tags = tags

    def word_count(self):
        return len(self._text.split())

    def __str__(self):
        return f"{self._title}: {self._text} ({self._tags})"