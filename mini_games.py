import utils

def _load_puzzle(identifier) :
    puz = utils.load_file('puzzles.json')
    for elt in puz :
        if elt['id'] == identifier :
            puzzle = elt
            return puzzle
    return {}

def _normalize(text) :
    text = text.replace('é', 'e')
    text = text.replace('è', 'e')
    text = text.replace('ê', 'e')
    text = text.replace('ë', 'e')
    text = text.replace('ù', 'u')
    text = text.replace('û', 'u')
    text = text.replace('ç', 'c')
    text = text.replace('à', 'a')
    text = text.replace('â', 'a')
    text = text.replace('ï', 'i')
    return text

def logic_puzzle(detective) :
    attemps = 0
    success = False
    puzzle = _load_puzzle('P01')
    while attemps < 3 and not success :
        answer = input(puzzle['question'])
        if attemps == 2 :
            print(puzzle['hint'])
        if answer == puzzle['answer'] :
            success = True
        attemps += 1
    if success :
        detective['score'] += 10
        return True
    else :
        detective['score'] -= 10
        print('You lost your patience trying to find the three-digit code and forced the door with a crowbar, which makes you dumb in front of the director... -10')
        return False

def keywords(detective) :
    attemps = 0
    success = False
    puzzle = _load_puzzle('P02')
    while attemps < 3 and not success:
        answer = input(puzzle['question'])
        if attemps == 2:
            print(puzzle['hint'])
        if _normalize(answer) == puzzle['answer']:
            success = True
        attemps += 1
    if success:
        detective['score'] += 10
        return True
    else:
        detective['score'] -= 10
        return False

