from pathlib import Path
from excel_to_csv import export_ods_to_csv
from word_type.factory import word_factory
from word_type.utils import OUTPUT_DIR
import genanki

output = export_ods_to_csv(Path("data/svensk_ord.ods"))
decks = []

for csv in output.iterdir():
    words = word_factory(csv)


    deck_name = "svenska::" + csv.stem.replace('-', '::')

    deck_sw_en = deck_name + "::sw-to-en"
    deck_en_sw = deck_name + "::en-to-sw"

    deck_id_sw_en = abs(hash(deck_sw_en)) % (10 ** 10)
    deck_id_en_sw = abs(hash(deck_en_sw)) % (10 ** 10)

    deck_sw_en = genanki.Deck(deck_id_sw_en, deck_sw_en)
    deck_en_sw = genanki.Deck(deck_id_en_sw, deck_en_sw)

    for word in words:
        if word.in_lexicon:
            deck_sw_en.notes.extend(word.anki_note())
            deck_en_sw.notes.extend(word.anki_note(True))
        else:
            print(f"Word {word.word_a} from {csv.stem} is not in in lexicon")

    decks.append(deck_sw_en)
    decks.append(deck_en_sw)

my_package = genanki.Package(decks)
my_package.media_files = map(str, OUTPUT_DIR.iterdir())
my_package.write_to_file('output.apkg')