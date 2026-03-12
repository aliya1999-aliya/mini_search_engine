import os
import re
from collections import defaultdict, Counter


class MiniSearchEngine:

    def __init__(self, folder):
        self.folder = folder
        self.index = defaultdict(list)
        self.documents = {}

    # -------- INDEX FILES --------
    def build_index(self):
        for file in os.listdir(self.folder):
            path = os.path.join(self.folder, file)

            with open(path, "r", encoding="utf-8") as f:
                text = f.read().lower()
                self.documents[file] = text

                words = re.findall(r'\w+', text)
                word_count = Counter(words)

                for word, freq in word_count.items():
                    self.index[word].append((file, freq))

        print("Indexing completed")

    # -------- KEYWORD SEARCH --------
    def search_keyword(self, keyword):
        keyword = keyword.lower()

        if keyword not in self.index:
            print("No results found")
            return

        results = sorted(
            self.index[keyword],
            key=lambda x: x[1],
            reverse=True
        )

        print("\nResults:")
        for file, score in results:
            print(file, "| score:", score)

    # -------- PHRASE SEARCH --------
    def phrase_search(self, phrase):
        phrase = phrase.lower()

        results = []
        for file, text in self.documents.items():
            if phrase in text:
                results.append(file)

        print("\nPhrase Results:")
        for r in results:
            print(r)


# -------- MAIN PROGRAM --------
engine = MiniSearchEngine("docs")
engine.build_index()

while True:
    query = input("\nSearch: ")

    if query.startswith('"') and query.endswith('"'):
        engine.phrase_search(query.strip('"'))
    else:
        engine.search_keyword(query)