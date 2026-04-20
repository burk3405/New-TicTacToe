# CSIT 461- Intro to AI/Knowledge Engineering
# Shahin Mehdipour Ataee
# SUNY Fredonia
# Spring 2026

# Assignment #4- New Tic-Tac-Toe
# Aaron Burkett
# 4/14/2026


# Algorithm: MiniMax with Alpha-Beta Pruning & Depth Limit

# I needed to implement a depth limit so that the program would finish. I was not able to successfully run the computer's turns without this depth limit.


board = ['----',
         '----',
         '----',
         '----']

humanTurn = True

start = {}
start['board'] = ''.join(board)
start['nextTurn'] = humanTurn

MAX_DEPTH = 4 # Edit this; higher number = stronger ai, lower number = faster. For now, keep number between 3-5.

def main():
    while True:
        state = start.copy()

        while not isTerminal(state):
            printState(state)

            state = askHuman(state)

            printState(state)

            if isTerminal(state):
                break

            children = successors(state)
            for child in children:
                child['value'] = value(child, -1000, 1000, 0)

            state = max(children, key=lambda x: x['value']).copy()
            children.clear()

        printState(state)

        h, c = score(state)
        printScore(h, c)

        if h > c:
            print("***Game Over! You Win!***")
        elif c > h:
            print("***Game Over! Computer Wins!***")
        else:
            print("***Game Over! Tie!***")

        again = input("***Play again? (y, n): ")
        if again.lower() != 'y':
            break


def askHuman(state):
    newState = {}

    while True:
        xy = input("You are O. Enter row,col (1-4): ")
        try:
            x, y = int(xy[0]) - 1, int(xy[2]) - 1
        except:
            print("***Invalid Input! Please select a valid option.***")
            continue

        if (0 <= x < 4 and 0 <= y < 4 and state['board'][x * 4 + y] == '-'):
            break
        else:
            print("***Invalid Input! Please select a valid option.***")

    boardLst = list(state['board'])
    boardLst[x * 4 + y] = 'O'

    newState['board'] = ''.join(boardLst)
    newState['nextTurn'] = not humanTurn
    return newState


def isComplete(state):
    return '-' not in state['board']


def isTerminal(state):
    return isComplete(state)


def printState(state):
    board = state["board"]

    print("\nCurrent Board:")
    print("-----------------")
    for i in [0, 4, 8, 12]:
        print("|", " | ".join(board[i:i+4]), "|")
        print("-----------------")

    h, c = score(state)
    printScore(h, c)

    if state['nextTurn'] == humanTurn:
        print(">> Your turn (O)")
    else:
        print(">> Computer's turn (X)")
    print()


def printScore(h, c):
    print(f"***Score: {h}-{c} (Human-Computer)***")


def score(state):
    board = state['board']
    h = 0
    c = 0

    grid = [list(board[i:i+4]) for i in range(0, 16, 4)]

    # Horizontals (3 in a row)
    for r in range(4):
        for c_idx in range(2):
            line = grid[r][c_idx:c_idx+3]
            if line == ['O']*3:
                h += 1
            elif line == ['X']*3:
                c += 1

    # Verticals (3 in a col)
    for c_idx in range(4):
        for r in range(2):
            line = [grid[r+i][c_idx] for i in range(3)]
            if line == ['O']*3:
                h += 1
            elif line == ['X']*3:
                c += 1

    # Diagonals (North-West to South-East)
    for r in range(2):
        for c_idx in range(2):
            line = [grid[r+i][c_idx+i] for i in range(3)]
            if line == ['O']*3:
                h += 1
            elif line == ['X']*3:
                c += 1

    # Diagonals (North-East to South-West)
    for r in range(2):
        for c_idx in range(2, 4):
            line = [grid[r+i][c_idx-i] for i in range(3)]
            if line == ['O']*3:
                h += 1
            elif line == ['X']*3:
                c += 1

    # 2x2 Cubes
    for r in range(3):
        for c_idx in range(3):
            square = [
                grid[r][c_idx],
                grid[r][c_idx+1],
                grid[r+1][c_idx],
                grid[r+1][c_idx+1]
            ]
            if square == ['O']*4:
                h += 1
            elif square == ['X']*4:
                c += 1

    return h, c

# MiniMax Algorithm
def value(state, alpha=-1000, beta=1000, depth=0):
    stateCopy = state.copy()

    if isTerminal(stateCopy):
        return utility(stateCopy)

    if depth >= MAX_DEPTH:
        return heuristic(stateCopy)

    if stateCopy['nextTurn'] == humanTurn:
        return min_value(stateCopy, alpha, beta, depth)
    else:
        return max_value(stateCopy, alpha, beta, depth)


def max_value(state, alpha, beta, depth):
    v = -1000

    for successor in successors(state):
        v = max(v, value(successor, alpha, beta, depth + 1))

        if v >= beta:
            return v  # Beta cutoff

        alpha = max(alpha, v)

    return v


def min_value(state, alpha, beta, depth):
    v = +1000

    for successor in successors(state):
        v = min(v, value(successor, alpha, beta, depth + 1))

        if v <= alpha:
            return v  # Alpha cutoff

        beta = min(beta, v)

    return v


def utility(state):
    h, c = score(state)
    return c - h  # Maximize the computer advantage

# Heuristic Function
def heuristic(state):
    board = state['board']
    h_score, c_score = score(state)

    # Base score difference (same as utility idea)
    value = (c_score - h_score) * 10

    grid = [list(board[i:i+4]) for i in range(0, 16, 4)]

    # Bonus for "potential" lines (2 in a row with empty space)
    def evaluate_line(line):
        if line.count('X') == 2 and line.count('-') == 1:
            return +3
        if line.count('O') == 2 and line.count('-') == 1:
            return -3
        return 0

    # Horizontal
    for r in range(4):
        for c in range(2):
            value += evaluate_line(grid[r][c:c+3])

    # Vertical
    for c in range(4):
        for r in range(2):
            line = [grid[r+i][c] for i in range(3)]
            value += evaluate_line(line)

    # Diagonal SE
    for r in range(2):
        for c in range(2):
            line = [grid[r+i][c+i] for i in range(3)]
            value += evaluate_line(line)

    # Diagonal SW
    for r in range(2):
        for c in range(2, 4):
            line = [grid[r+i][c-i] for i in range(3)]
            value += evaluate_line(line)

    return value



def successors(state):
    successors = []

    if isTerminal(state):
        return successors

    for i in range(len(state['board'])):
        if state['board'][i] == '-':
            successor = {}
            successor['nextTurn'] = not state['nextTurn']

            board = list(state['board'])

            if state['nextTurn'] == humanTurn:
                board[i] = 'O'
            else:
                board[i] = 'X'

            successor['board'] = ''.join(board)
            successor['value'] = 0

            successors.append(successor)

    return successors


main()
