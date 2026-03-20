from word_type.generic_word import GenericWord
from xdxf import LEXICON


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
        return super().anki_note(reversed) + [
            GenericWord(self.word_a, self.present,
                        media=self.media).anki_note_factory("Presens"),
            GenericWord(self.word_a, self.preteritum,
                        media=self.media).anki_note_factory("Preteritum"),
            GenericWord(self.word_a, self.supinum,
                        media=self.media).anki_note_factory("Supinum"),
            GenericWord(self.word_a, self.imperative,
                        media=self.media).anki_note_factory("Imperative"),
        ]

    @staticmethod
    def from_row(row):
        if len(row) == 6:
            return [Verb(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5])]
        
        english = LEXICON[row[0]] if row[0] in LEXICON else LEXICON.get(row[4], [])
        english = [
            trans for trans in english
            if 'dtrn' in trans and
            'gr' in trans and
            trans['gr'] == 'vb']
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
        
        raise Exception(f"No translation for verb {row[0]}")
