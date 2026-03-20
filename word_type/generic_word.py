from pathlib import Path
from urllib.request import urlretrieve
from xdxf import LEXICON
from genanki import Note
from genanki_models import SHOW_MODEL, TYPE_IN_MODEL
from word_type.utils import OUTPUT_DIR
import re

class GenericWord():
    def __init__(self,
                 word_a: str,
                 word_b: str,
                 in_lexicon: bool = False,
                 media: str | Path | None = None):
        self.word_a = word_a
        if isinstance(word_b, list):
            self.force_show = True
            self.word_b = ', '.join(word_b)
        else:
            self.force_show = False
            self.word_b = word_b
        self.in_lexicon = in_lexicon
        if isinstance(media, str):
            if not OUTPUT_DIR.exists():
                OUTPUT_DIR.mkdir()
            self.media = OUTPUT_DIR / f"{word_a}.mp3"
            match = re.search(r"https?://[^/]+(?:/[^/]+)*/[^/]+\.[a-z0-9]+$", str(media))
            string = match.group()
            if match and not self.media.exists():
                urlretrieve(match.group(), self.media)
        else:
            self.media = media

    def anki_note_factory(self, 
                            prompt: str = 'Engelska', 
                            reversed: bool = False, 
                            show: bool = False) -> Note:
        if show or self.force_show:
            model = SHOW_MODEL
        else:
            model = TYPE_IN_MODEL
        
        fields = [
            self.word_a if not reversed else self.word_b, 
            self.word_b if not reversed else self.word_a, 
            prompt,
            f"[sound:{self.media.name}]" if self.media and not reversed else '']
        
        return Note(model, fields)
    
    def anki_note(self, reversed: bool = False) -> list[Note]:
        if reversed:
            return [self.anki_note_factory("Svenska", reversed=reversed, show=True)]
        return [self.anki_note_factory()]

    @staticmethod
    def from_row(row: list) -> list["GenericWord"]:
        if len(row) == 2:
            return [GenericWord(row[0], row[1])]
        
        english = LEXICON.get(row[0], [])
        english = [trans for trans in english if 'dtrn' in trans]
        if english:
            return [GenericWord(
                row[0],
                trans['dtrn'],
                True,
                trans.get('iref')) for trans in english]
        
        raise Exception(f"No translation for {row[0]}")