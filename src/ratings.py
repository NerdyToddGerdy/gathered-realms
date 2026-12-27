"""Difficulty, 1 to 5: Easy, Moderate, Hard, Brutal, Deadly.

A story with a level in its book is rated from that level (see rate()).
The two tables below are judgment calls for everything else.
"""

# stories the books call "any level", as (place, book)
STORY = {
    ('gardenstat','GS'):3, ('camp','FW'):3, ('brennan','R3'):3, ('kiara','R3'):4, ('lanius','R3'):4,
    ('zama','R3'):4, ('nexus','R3'):5, ('oldones','TG'):2, ('fenspirit','TG'):2, ('bogpeople','TG'):3,
    ('peat','TG'):4, ('swamplost','TG'):2, ('marsh','TG'):2, ('elfwedding','TG'):1, ('greathunt','TG'):4,
    ('cursedforest','TG'):3, ('thecircle','TG'):2, ('pass','TG'):3, ('topworld','TG'):4, ('holyground','TG'):4,
    ('farnorth','PG'):5, ('elvesport','KR'):1, ('drownedisle','KR'):2, ('g1','KR'):2, ('g6','KR'):2,
    ('w1','KR'):2, ('g2','KR'):2, ('w3','OB'):2, ('pass2','KR'):3, ('g3','KR'):3, ('g10','KR'):3,
    ('w2','KR'):3, ('g8','KR'):2, ('g8','OB'):4, ('falcutt','KR'):2, ('metropolis','KR'):2, ('g7','KR'):3,
    ('w6','KR'):1, ('drownedroad','KR'):3, ('g9','OB'):1, ('g4','KR'):1, ('g11','KR'):3, ('capital','OB'):2,
    ('farringdon','OB'):2, ('endloss','OB'):1, ('quickswood','KR'):2, ('kr1','OB'):2, ('kr4','KR'):2,
    ('kr8','OB'):2, ('albatross','OB'):3, ('allthatremains','OB'):1,
}

# town troubles from Fantasy Towns, in the order they are listed
TOWN = {
    'apuldram':'323', 'asterleigh':'312', 'brime':'312', 'charwelton':'212', 'colston':'232',
    'cratendune':'423', 'cumbria':'212', 'dartmoor':'323', 'draycott':'223', 'emberton':'312',
    'enstone':'213', 'flaunden':'321', 'fleet':'121', 'freake':'312', 'garendon':'222',
    'munden':'332', 'grimston':'232', 'hainstone':'332', 'hallowtree':'221', 'haughton':'433',
    'holt':'212', 'houndtor':'521', 'imber':'131', 'kelmarsh':'123', 'knave':'311',
    'lewarewich':'332', 'lavington':'122', 'meering':'242', 'midley':'131', 'mirabel':'213',
    'ossington':'233', 'overstone':'213', 'parbold':'111', 'rutland':'222', 'rycote':'421',
    'shalford':'223', 'stagenhoe':'111', 'stonea':'213', 'stormsworth':'232', 'strixton':'122',
    'throcking':'132', 'venonis':'211', 'vernemeton':'321', 'wainscarre':'313', 'wandon':'232',
    'westrill':'423', 'wollenwick':'232', 'wordwell':'122', 'worlingham':'312', 'wykeham':'232',
}


def rate(place, a):
    """Rate one story from its level range, or from STORY."""
    k = (place, a['b'])
    if k in STORY and not (k[0] == 'capital' and a['lv'] == '20'):
        return STORY[k]
    lo, hi = a['lr']
    mid = lo if a['lv'].endswith('+') else (lo + hi) / 2
    return 1 if mid <= 2 else 2 if mid <= 4 else 3 if mid <= 7 else 4 if mid <= 10 else 5


def apply(sites):
    for s in sites:
        for a in s['s']:
            if a.get('gm'):
                a['d'] = rate(s['id'], a)
            if a.get('leads'):
                a['ld'] = [int(x) for x in TOWN[s['id']]]
                assert len(a['ld']) == len(a['leads']), s['id']
