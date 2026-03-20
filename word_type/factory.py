import csv
from pathlib import Path
from word_type.generic_word import GenericWord
from word_type.verb import Verb
from word_type.noun import Noun
from word_type.adjective import Adjective
from word_type.pronoun import Pronoun

def word_factory(csv_path: Path) -> list[GenericWord]:
    words = []
    with open(csv_path) as csv_file:
        reader = csv.reader(csv_file)
        next(reader)
        words = []
        for row in reader:
            if not row:
                continue
            if csv_path.stem.startswith("verb"):
                words.extend(Verb.from_row(row))
            elif csv_path.stem.startswith("sustantiv"):
                words.extend(Noun.from_row(row))
            elif csv_path.stem.startswith("adjektiv"):
                words.extend(Adjective.from_row(row))
            elif csv_path.stem.startswith("pronomen"):
                words.extend(Pronoun.from_row(row))
            else:
                words.extend(GenericWord.from_row(row))
    return words