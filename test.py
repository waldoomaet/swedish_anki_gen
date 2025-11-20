import genanki

# --- MODEL ---

model = genanki.Model(
  1607392319,
  'Swedish Verb Cloze Type',
  model_type=genanki.Model.CLOZE,
  fields=[
    {'name': 'Infinitive'},
    {'name': 'Present'},
    {'name': 'Preteritum'},
    {'name': 'Supinum'},
    {'name': 'English'},
  ],
  templates=[
    {
      'name': 'Cloze Card',
      'qfmt': """
Infinitive: {{Infinitive}}<br>
{{#c1}}
    Present: {{type:cloze:Present}}<br>
{{/c1}}
{{#c2}}
    Preteritum: {{type:cloze:Preteritum}}<br>
{{/c2}}
{{#c3}}
    Supinum: {{type:cloze:Supinum}}<br>
{{/c3}}
{{#c4}}
    English: {{type:cloze:English}}
{{/c4}}
      """,
      'afmt': """
{{FrontSide}}<hr id="answer">
{{#c1}}
    Present: {{type:cloze:Present}}<br>
{{/c1}}
{{#c2}}
    Preteritum: {{type:cloze:Preteritum}}<br>
{{/c2}}
{{#c3}}
    Supinum: {{type:cloze:Supinum}}<br>
{{/c3}}
{{#c4}}
    English: {{type:cloze:English}}
{{/c4}}
      """,
    },
  ],
)

# --- DECK ---

deck = genanki.Deck(
  2059400110,
  'Swedish Verb Example (Working Cloze Type)'
)

# --- NOTE (skriva example) ---

note = genanki.Note(
  model=model,
  fields=[
    'skriva',
    '{{c1::skriver}}',
    '{{c2::skrev}}',
    '{{c3::skrivit}}',
    '{{c4::to write}}',
  ]
)

deck.add_note(note)

# --- PACKAGE ---
genanki.Package(deck).write_to_file(
    'anki-desktop-docker/anki_data/swedish_verbs.apkg')
