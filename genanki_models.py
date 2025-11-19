import genanki

GENERIC_WORD_MODEL_WITH_FIELDS = genanki.Model(
    1607392319,
    'Generic Model With Fields',
    fields=[
        {'name': 'Swedish'},
        {'name': 'English'},
    ],
    templates=[
        {
            'name': 'Simple Model with Fields',
            'qfmt': '{{Swedish}} {{type:English}}',
            'afmt': '{{FrontSide}}<hr id="answer">{{type:English}}',
        },
    ]
)

VERB_MODEL = genanki.Model(
    2029439462,
    'Verb Model With Fields',
    fields=[
        {'name': 'Infinitive'},
        {'name': 'Present'},
        {'name': 'Preteritum'},
        {'name': 'Supinum'},
        {'name': 'Imperative'},
        {'name': 'English'},
    ],
    templates=[
        {
            'name': 'Verb Model with Fields',
            'qfmt': """
            {{Infinitive}} <br>
            Engelska: {{type:English}} <br>
            Presens: {{type:Present}} <br>
            Preteritum: {{type:Preteritum}}<br>
            Supinum: {{type:Supinum}}<br>
            Imperative: {{type:Imperative}}
            """,
            'afmt': """
            {{Infinitive}}<hr id="answer">
            Engelska: {{type:English}} <br>
            Presens: {{type:Present}} <br>
            Preteritum: {{type:Preteritum}}<br>
            Supinum: {{type:Supinum}}<br>
            Imperative: {{type:Imperative}}
            """,
        },
    ]
)

VERB_MODEL_WITH_MEDIA = genanki.Model(
    1991822322,
    'Verb Model With Fields With Media',
    fields=[
        {'name': 'Infinitive'},
        {'name': 'Present'},
        {'name': 'Preteritum'},
        {'name': 'Supinum'},
        {'name': 'Imperative'},
        {'name': 'English'},
        {'name': 'MyMedia'},
    ],
    templates=[
        {
            'name': 'Verb Model With Fields With Media',
            'qfmt': """
            {{Infinitive}}<br>{{MyMedia}} <br>
            Engelska: {{type:English}} <br>
            Presens: {{type:Present}} <br>
            Preteritum: {{type:Preteritum}}<br>
            Supinum: {{type:Supinum}}<br>
            Imperative: {{type:Imperative}}
            """,
            'afmt': """
            {{Infinitive}}<hr id="answer">
            Engelska: {{type:English}} <br>
            Presens: {{type:Present}} <br>
            Preteritum: {{type:Preteritum}}<br>
            Supinum: {{type:Supinum}}<br>
            Imperative: {{type:Imperative}}
            """,
        },
    ]
)

GENERIC_WORD_MODEL_WITH_FIELDS_WITH_MEDIA = genanki.Model(
    1091735104,
    'Generic Model With Fields With Media',
    fields=[
        {'name': 'Swedish'},
        {'name': 'English'},
        {'name': 'MyMedia'},
    ],
    templates=[
        {
            'name': 'Generic Model With Fields With Media',
            'qfmt': '{{Swedish}}<br>{{MyMedia}} {{type:English}}',
            'afmt': '{{FrontSide}}<hr id="answer">{{type:English}}',
        },
    ]
)
