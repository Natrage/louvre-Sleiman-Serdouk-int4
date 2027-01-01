import time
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
        if attemps == 2:
            print(puzzle['hint'])
        answer = input(puzzle['question'])
        if answer == puzzle['answer'] :
            success = True
        attemps += 1
    if success :
        detective['score'] += 10
        print('Bip !')
        time.sleep(0.5)
        print('The door of the camera room opens itself. ')
        time.sleep(1)
        print("« Well done detective ! Let's go inside. »")
        time.sleep(1)
        print('+10')
        return True
    else :
        detective['score'] -= 10
        print('You lost your patience trying to find the three-digit code and forced the door with a crowbar, which makes you dumb in front of the director...')
        time.sleep(1)
        print('-10 pts')
        return False

def keywords(detective) :
    attemps = 0
    success = False
    puzzle = _load_puzzle('P02')
    while attemps < 3 and not success:
        answer = input(puzzle['text'])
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

def inconsistency(detective, truth) :
    success = False
    puzzle = _load_puzzle('P03')
    attemps = 0
    for elt in puzzle :
        if puzzle[elt['type']] == truth['case'] :
            while attemps < 3 and not success:
                print(puzzle[elt['question']])
                time.sleep(1)
                time.sleep(0.5)
                for key,val in puzzle[elt['choices']].items() :
                    print(key, ":", val )
                time.sleep(3.7)
                answer = input("Choose the good answer between A, B and C : ")
                attemps += 1
                if _normalize(answer) == puzzle[elt['correct_answer']]:
                    success = True
                else :
                    detective['score'] -= 3
                    print('Wrong, try again')
                    if attemps == 2 :
                        print('The director begins to interrogate your logic...')
            if success :
                detective['score'] += 10
                print('+ 10 pts')
                return True
            else :
                print('The director helps you. You start to feel stupid in front of him...')
                print('-9 pts in total')
                return False

def timeline(detective) :
    attemps = 0
    success = False
    puzzle = _load_puzzle('P04')
    print(puzzle[elt['title']])
    time.sleep(1)
    print()
    time.sleep(1)
    even = random.shuffle[puzzle['events']]
    for letters in puzzle['events'] :
        print('Letter',letters['letter'],':')
        for evens in puzzle['events'] :
            print(evens['event'])
            time.sleep(2)
    print()
    print('Put the events displayed on the right order : ')
    time.sleep(1)
    while attemps < 3 and not success :
        if attemps == 2 :
            print(puzzle[['hint']])
            time.sleep(1)
            print("The director checks his watch...")
            time.sleep(0.5)
        answer = input()
        asn = ""
        while _normalize(char) in "ghijklmnopqrstuvwxyz" :
            answer = input('not a valid letter, try again : ')
        for char in answer :
            if char in "abcdef" :
                lower(char)
                asn += char
            else
        attemps += 1
        if _normalize(asn) == "abcdef" :
            success = True
        else :
            detective['score'] -= 3
            print('Wrong, try again')
    if success :
        detective['score'] += 10
        print('+10 pts')
        return True
    else :
        print('-9 pts in total')
        return False

