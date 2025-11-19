import xml.etree.ElementTree as ET
from pathlib import Path

def get_lexicon(path: Path):
    tree = ET.parse(path)
    root = tree.getroot()
    return get_lexicon_as_dict(root[1])

def get_lexicon_as_dict(lexicon: ET.Element) -> dict:
    lexicon_dict = {}
    for ar in lexicon:
        word = ""
        data = {}
        for item in ar.iter():
            if item.tag == 'k':
                word = item.text.replace('|','')
            if item.tag not in ['k', "ar"]:
                if item.tag not in data:
                    if item.tag == 'iref':
                        data[item.tag] = item.attrib['href']
                    else:
                        data[item.tag] = item.text
                else:
                    if not isinstance(data[item.tag], list):
                        data[item.tag] = [data[item.tag]]
                    data[item.tag].append(item.text)
        if word in lexicon_dict:
            lexicon_dict[word].append(data)
        else:
            lexicon_dict[word] = [data]
    return lexicon_dict

LEXICON = get_lexicon("data/folkets_sv_en_public.xdxf")
