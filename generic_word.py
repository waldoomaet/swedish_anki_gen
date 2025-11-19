from pathlib import Path
from dataclasses import dataclass
from urllib.request import urlretrieve
from xdxf import LEXICON
from genanki_models import GENERIC_WORD_MODEL, GENERIC_WORD_MODEL_REV, GENERIC_WORD_MODEL_WITH_MEDIA
import csv

OUTPUT_DIR = Path("media")


@dataclass
class GenericWord():

    def __init__(self, q: str, a: str = '', in_lexicon: bool = False, media: str | None = None):
        self.q = q
        self.a = ', '.join(a) if isinstance(a, list) else a
        self.in_lexicon = in_lexicon
        if media:
            self.model = GENERIC_WORD_MODEL_WITH_MEDIA
            if not OUTPUT_DIR.exists():
                OUTPUT_DIR.mkdir()
            self.media = OUTPUT_DIR / f"{q}.mp3"
            if not self.media.exists():
                urlretrieve(media, self.media)
        else:
            self.media = None
            self.model = GENERIC_WORD_MODEL

    def anki_note(self, reversed: bool = False) -> dict:
        model = GENERIC_WORD_MODEL_REV if reversed else GENERIC_WORD_MODEL
        fields = [self.q, self.a]
        if self.media and not reversed:
            model = GENERIC_WORD_MODEL_WITH_MEDIA
            fields.append(f"[sound:{self.media.name}]")
        return {
            "model": model,
            "fields": fields
        }


class Verb(GenericWord):
    pass


def row_to_generic_word(row: list) -> list[GenericWord]:
    english = LEXICON.get(row[0], [])
    english = [trans for trans in english if 'dtrn' in trans]
    if english:
        return [GenericWord(
            row[0],
            trans['dtrn'],
            True,
            trans.get('iref')) for trans in english]
    return [GenericWord(row[0])]


def from_csv(csv_path: Path) -> list[GenericWord]:
    words = []
    with open(csv_path) as csv_file:
        reader = csv.reader(csv_file)
        next(reader)
        words = []
        for row in reader:
            words.extend(row_to_generic_word(row))
    return words
