from pathlib import Path
from excel_to_csv import export_ods_to_csv
from generic_word import from_csv, OUTPUT_DIR
import genanki

output = export_ods_to_csv(Path("data/svensk_ord.ods"))
decks = []

for csv in output.iterdir():
    # if "verb" in csv.stem:
    #     pass
    # else:
    words = from_csv(csv)

    deck_name = csv.stem.replace('-', '::')

    deck_sw_en = deck_name + "::sw-to-en"
    deck_en_sw = deck_name + "::en-to-sw"

    deck_id_sw_en = abs(hash(deck_sw_en)) % (10 ** 10)
    deck_id_en_sw = abs(hash(deck_en_sw)) % (10 ** 10)

    deck_sw_en = genanki.Deck(deck_id_sw_en, deck_sw_en)
    deck_en_sw = genanki.Deck(deck_id_en_sw, deck_en_sw)

    for word in words:
        if word.in_lexicon:
            deck_sw_en.add_note(genanki.Note(**word.anki_note()))
            deck_en_sw.add_note(genanki.Note(**word.anki_note(True)))
        else:
            print(f"Word {word.q} from {csv.stem} is not in in lexicon")

    decks.append(deck_sw_en)
    decks.append(deck_en_sw)

my_package = genanki.Package(decks)
my_package.media_files = map(str, OUTPUT_DIR.iterdir())
my_package.write_to_file('anki-desktop-docker/anki_data/output.apkg')