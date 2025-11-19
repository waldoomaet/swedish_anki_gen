import genanki

GENERIC_WORD_MODEL_REV = genanki.Model(
    1457724414,
    'Simple Model Reversed',
    fields=[
        {'name': 'Question'},
        {'name': 'Answer'},
    ],
    templates=[
        {
            'name': 'Simple Model Reversed',
            'qfmt': '{{Answer}}',
            'afmt': '{{FrontSide}}<hr id="answer">{{Question}}',
        },
    ],
    model_type=genanki.Model.CLOZE
)

GENERIC_WORD_MODEL = genanki.Model(
    1607392319,
    'Simple Model',
    fields=[
        {'name': 'Question'},
        {'name': 'Answer'},
    ],
    templates=[
        {
            'name': 'Simple Model',
            'qfmt': '{{Question}}',
            'afmt': '{{FrontSide}}<hr id="answer">{{Answer}}',
        },
    ],
    model_type=genanki.Model.CLOZE
)

GENERIC_WORD_MODEL_WITH_MEDIA = genanki.Model(
    1091735104,
    'Simple Model with Media',
    fields=[
        {'name': 'Question'},
        {'name': 'Answer'},
        {'name': 'MyMedia'},
    ],
    templates=[
        {
            'name': 'Simple Model with Media',
            'qfmt': '{{Question}}<br>{{MyMedia}}',
            'afmt': '{{FrontSide}}<hr id="answer">{{Answer}}',
        },
    ],
    model_type=genanki.Model.CLOZE
)
