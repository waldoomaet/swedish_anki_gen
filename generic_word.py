from pathlib import Path
from urllib.request import urlretrieve
from xdxf import LEXICON
from genanki_models import GENERIC_WORD_MODEL_WITH_FIELDS, VERB_MODEL, VERB_MODEL_WITH_MEDIA, GENERIC_WORD_MODEL_WITH_FIELDS_WITH_MEDIA
import csv

OUTPUT_DIR = Path("media")


class GenericWord():
    def __init__(self,
                 swedish: str,
                 english: str,
                 in_lexicon: bool = False,
                 media: str | None = None):
        self.swedish = swedish
        self.english = ', '.join(english) if isinstance(
            english, list) else english
        self.in_lexicon = in_lexicon
        if media:
            self.model = GENERIC_WORD_MODEL_WITH_FIELDS_WITH_MEDIA
            if not OUTPUT_DIR.exists():
                OUTPUT_DIR.mkdir()
            self.media = OUTPUT_DIR / f"{swedish}.mp3"
            if not self.media.exists():
                urlretrieve(media, self.media)
        else:
            self.media = None
            self.model = GENERIC_WORD_MODEL_WITH_FIELDS

    def anki_note(self, reversed: bool = False) -> dict:
        model = GENERIC_WORD_MODEL_WITH_FIELDS
        fields = [self.swedish, self.english] if not reversed else [
            self.english, self.swedish]
        if self.media and not reversed:
            model = GENERIC_WORD_MODEL_WITH_FIELDS_WITH_MEDIA
            fields.append(f"[sound:{self.media.name}]")
        return {
            "model": model,
            "fields": fields
        }

    @staticmethod
    def from_row(row: list) -> list["GenericWord"]:
        english = LEXICON.get(row[0], [])
        english = [trans for trans in english if 'dtrn' in trans]
        if english:
            return [GenericWord(
                row[0],
                trans['dtrn'],
                True,
                trans.get('iref')) for trans in english]
        elif len(row) == 2:
            return [GenericWord(row[0], row[1])]
        raise Exception(f"No translation for {row[0]}")


class Verb(GenericWord):
    def __init__(self,
                 infinitive: str,
                 present: str,
                 preteritum: str,
                 supinum: str,
                 imperative: str,
                 english: str,
                 in_lexicon: bool = False,
                 media: str | None = None):
        super().__init__(infinitive, english, in_lexicon, media)
        self.present = present
        self.preteritum = preteritum
        self.supinum = supinum
        self.imperative = imperative

    def anki_note(self, reversed=False):
        if reversed:
            return super().anki_note(reversed)
        model = VERB_MODEL
        fields = [self.swedish] + ["{{c"+str(i + 1)+"::"+str(e)+"}}" for i, e in enumerate([self.present,
                                                                                           self.preteritum, self.supinum, self.imperative, self.english])]
        if self.media:
            model = VERB_MODEL_WITH_MEDIA
            fields.append(f"[sound:{self.media.name}]")
        return {
            "model": model,
            "fields": fields
        }

    @staticmethod
    def from_row(row):
        english = LEXICON.get(row[0], [])
        english = [
            trans for trans in english if 'dtrn' in trans and trans['gr'] == 'vb']
        if english:
            return [Verb(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                trans['dtrn'],
                True,
                trans.get('iref')) for trans in english]
        elif len(row) == 6:
            return [Verb(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5])]
        raise Exception(f"No translation for {row[0]}")


def from_csv(csv_path: Path) -> list[GenericWord]:
    words = []
    with open(csv_path) as csv_file:
        reader = csv.reader(csv_file)
        next(reader)
        words = []
        if "verb" in csv_path.stem:
            for row in reader:
                words.extend(Verb.from_row(row))
        else:
            for row in reader:
                words.extend(GenericWord.from_row(row))
    return words
