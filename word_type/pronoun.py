from word_type.generic_word import GenericWord
from xdxf import LEXICON


class Pronoun(GenericWord):
    def __init__(self,
                 pronoun: str,
                 possessive: str,
                 reflexive: str,
                 english: str,
                 in_lexicon=False,
                 media=None):
        super().__init__(pronoun, english, in_lexicon, media)
        self.possessive = possessive
        self.reflexive = reflexive

    def anki_note(self, reversed=False):
        if reversed:
            return super().anki_note(reversed)
        return super().anki_note(reversed) + [
            GenericWord(self.word_a, self.possessive,
                        media=self.media).anki_note_factory("Possesiva"),
            GenericWord(self.word_a, self.reflexive,
                        media=self.media).anki_note_factory("Reflexiva")
        ]

    @staticmethod
    def from_row(row):
        if len(row) == 4:
            return [Pronoun(
                row[0],
                row[1],
                row[2],
                row[3])]
        
        english = LEXICON.get(row[0], [])
        english = [trans for trans in english if 'dtrn' in trans]
        if english:
            return [Pronoun(
                row[0],
                row[1],
                row[2],
                trans['dtrn'],
                True,
                trans.get('iref')) for trans in english]
        
        raise Exception(f"No translation for pronoun {row[0]}")
