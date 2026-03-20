from word_type.generic_word import GenericWord
from xdxf import LEXICON


class Adjective(GenericWord):
    def __init__(self,
                 singular: str,
                 plural: str,
                 english: str,
                 in_lexicon=False,
                 media=None):
        super().__init__(singular, english, in_lexicon, media)
        self.plural = plural

    def anki_note(self, reversed=False):
        if reversed:
            return super().anki_note(reversed)
        return super().anki_note(reversed) + [
            GenericWord(self.word_a, self.plural,
                        media=self.media).anki_note_factory("Plural")
        ]

    @staticmethod
    def from_row(row):
        if len(row) == 3:
            return [Adjective(
                row[0],
                row[1],
                row[2])]
        
        english = LEXICON.get(row[0], [])
        english = [
            trans for trans in english
            if 'dtrn' in trans and
            'gr' in trans and
            trans['gr'] == 'jj']
        if english:
            return [Adjective(
                row[0],
                row[1],
                trans['dtrn'],
                True,
                trans.get('iref')) for trans in english]

        raise Exception(f"No translation for adjective {row[0]}")
