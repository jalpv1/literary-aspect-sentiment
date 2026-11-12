narrative_structure = [
    'plot', 'pacing', 'prose', 'ending', 'theme', 'storyline', 'worldbuilding',
    'climax', 'conclusion', 'foreshadowing', 'arc', 'dialogue', 'narrative',
    'perspective', 'prequel', 'sequel', 'trilogy', 'series', 'installment',
    'chapters', 'chapter', 'subplot', 'resolution', 'structure', 'timeline',
    'flashback', 'flashforward', 'pov', 'point-of-view', 'exposition',
    'opening', 'finale', 'cliffhanger', 'narration', 'interludes',
    'vignettes', 'segments', 'progression', 'coherence', 'consistency',
    'logic', 'plausibility', 'continuity', 'hook', 'premise',
    'unreliable-narrator', 'omniscient', 'first-person', 'third-person',
    'stream-of-consciousness', 'nonlinear', 'fragmented', 'episodic',
    'parallelism', 'callback'
]

characterization = [
    'protagonist', 'antagonist', 'characters', 'characterization',
    'development', 'backstory', 'motivation', 'persona', 'archetype',
    'anti-hero', 'ensemble', 'narrator', 'relationships', 'interactions', 
    'conflict', 'dynamics', 'rapport'
]

writing_style = [
    'writing', 'style', 'voice', 'tone', 'diction', 'syntax',
    'vocabulary', 'language', 'grammar', 'sentences',
    'readability', 'flow', 'clarity', 'phrasing', 'wording',
    'dialogue', 'monologue', 'banter', 'conversations'
]

literary_devices = [
    'imagery', 'symbolism', 'metaphor', 'analogy', 'allegory',
    'irony', 'satire', 'allusion', 'motif', 'trope', 'cliché',
    'deus-ex-machina', 'juxtaposition', 'intertextuality',
    'metanarrative', 'frame-story', 'alliteration',
    'theme', 'message', 'meaning', 'subtext'
]

genre_context = [
    'genre', 'fiction', 'nonfiction', 'fantasy', 'romance',
    'thriller', 'dystopian', 'mystery', 'memoir', 'biography',
    'science', 'history', 'mythology', 'philosophy', 'politics',
    'context', 'setting', 'lore', 'universe', 'environment',
    'volume', 'book', 'part', 'section', 'audiobook', 'translation'
]

def create_map():
    full_category_map = {}
    for word in narrative_structure: full_category_map[word] = 'Narrative & Structure'
    for word in characterization: full_category_map[word] = 'Characterization'
    for word in writing_style: full_category_map[word] = 'Writing & Style'
    for word in literary_devices: full_category_map[word] = 'Literary Devices & Themes'
    for word in genre_context: full_category_map[word] = 'Genre & Setting'
    return full_category_map

