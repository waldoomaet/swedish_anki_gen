from word_type.generic_word import GenericWord
from typing import Literal
from xdxf import LEXICON


class Noun(GenericWord):
    def __init__(self,
                 singular: str,
                 plural: str,
                 en_or_ett: Literal['en', 'ett'],
                 english: str,
                 in_lexicon=False,
                 media=None):
        super().__init__(singular, english, in_lexicon, media)
        self.plural = plural
        self.en_or_ett = en_or_ett

    def anki_note(self, reversed=False):
        if reversed:
            return super().anki_note(reversed)
        return super().anki_note(reversed) + [
            GenericWord(self.word_a, self.plural,
                        media=self.media).anki_note_factory("Plural"),
            GenericWord(self.word_a, self.en_or_ett,
                        media=self.media).anki_note_factory("En or Ett")
        ]

    @staticmethod
    def from_row(row):
        if len(row) == 4:
            return [Noun(
                row[0],
                row[1],
                row[2],
                row[3])]
        
        english = LEXICON.get(row[0], [])
        english = [
            trans for trans in english
            if 'dtrn' in trans and
            'gr' in trans and
            trans['gr'] == 'nn']
        if english:
            return [Noun(
                row[0],
                row[1],
                row[2],
                trans['dtrn'],
                True,
                trans.get('iref')) for trans in english]
        
        raise Exception(f"No translation for noun {row[0]}")
