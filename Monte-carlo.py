import math
import random

class RaceGame:
    def __init__(self, total, turn):
        self.total = total
        self.turn = turn

    def get_moves(self):
        if self.total >= 21:
            return []
        left = 21 - self.total
        max_move = 4
        if left < 4:
            max_move = left
        moves = []
        for i in range(1, max_move + 1):
            moves.append(i)
        return moves

    def do_move(self, amount):
        next_turn = 2 if self.turn == 1 else 1
        return RaceGame(self.total + amount, next_turn)

    def is_done(self):
        return self.total >= 21

    def get_score(self, player):
        if self.total >= 21:
            if self.turn != player:
                return 1
            return 0
        return 0

class MctsNode:
    def __init__(self, state, parent=None, move=None):
        self.state = state
        self.parent = parent
        self.move = move
        self.kids = []
        self.visits = 0
        self.wins = 0
        self.untried = state.get_moves()

    def calc_ucb(self):
        if self.visits == 0:
            return 999999
        ratio = self.wins / self.visits
        explore = math.sqrt(2 * math.log(self.parent.visits) / self.visits)
        return ratio + explore

def run_mcts(start, iters):
    if start.is_done():
        return None

    root = MctsNode(start)

    for i in range(iters):
        current = root
        sim = start

        while not current.untried and current.kids:
            best_kid = current.kids[0]
            best_score = best_kid.calc_ucb()
            for k in current.kids[1:]:
                score = k.calc_ucb()
                if score > best_score:
                    best_score = score
                    best_kid = k
            current = best_kid
            sim = sim.do_move(current.move)

        if current.untried:
            pick = random.choice(current.untried)
            current.untried.remove(pick)
            sim = sim.do_move(pick)
            new_kid = MctsNode(sim, current, pick)
            current.kids.append(new_kid)
            current = new_kid

        while not sim.is_done():
            possible = sim.get_moves()
            sim = sim.do_move(random.choice(possible))

        outcome = sim.get_score(start.turn)

        while current is not None:
            current.visits += 1
            current.wins += outcome
            current = current.parent

    best_kid = root.kids[0]
    for k in root.kids[1:]:
        if k.visits > best_kid.visits:
            best_kid = k
    return best_kid.move

game = RaceGame(15, 1)
best_choice = run_mcts(game, 2000)
print("MCTS picked move:", best_choice)