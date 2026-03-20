import genanki

SHOW_MODEL = genanki.Model(
    1607392319,
    'Show Model',
    fields=[
        {'name': 'Word_a'},
        {'name': 'Word_b'},
        {'name': 'Prompt'},
        {'name': 'Media'},
    ],
    templates=[
        {
            'name': 'Show Model',
            'qfmt': """
            {{Word_a}}
            {{#Media}}
              {{Media}}
            {{/Media}}<br>
            {{Prompt}}?
            """,
            'afmt': '{{FrontSide}}<hr id="answer">{{Word_b}}',
        },
    ]
)

TYPE_IN_MODEL = genanki.Model(
    1091735104,
    'Type-in Model',
        fields=[
        {'name': 'Word_a'},
        {'name': 'Word_b'},
        {'name': 'Prompt'},
        {'name': 'Media'},
    ],
    templates=[
        {
            'name': 'Type-in Model',
            'qfmt': """
            {{Word_a}}
            {{#Media}}
              {{Media}}
            {{/Media}}<br>
            {{Prompt}}: {{type:Word_b}}
            """,
            'afmt': '{{FrontSide}}<hr id="answer">{{type:Word_b}}',
        },
    ]
)
