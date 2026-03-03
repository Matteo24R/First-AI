import random

class Environment:
    def __init__(self, size, position, goal):
        self.size = size
        self.goal = goal
        self.position = position

    def reset(self):
        self.position = 0
        return self.position

    def step(self, action):

        new_position = self.position + action

        # Wand
        if new_position < 0 or new_position > self.size:
            return self.position, -10, False

        # Ziel
        if new_position == self.goal:
            self.position = new_position
            return self.position, 50, True

        # Normaler Schritt
        self.position = new_position
        return self.position, -1, False
            
env = Environment(10,0,8)        
    
actions = [-1, 1]

q_table = {}

for state in range(env.size + 1):
    q_table[state] = {}
    for action in actions:
        q_table[state][action] = 0

def choose_action(state, epsilon):
    if random.random() < epsilon:
        return random.choice(actions)
    else:
        return max(q_table[state], key=q_table[state].get)
    
def update_q(state, action, reward, new_state, alpha, gamma):
    old_value = q_table[state][action]
    future_best = max(q_table[new_state].values())

    new_value = old_value + alpha * (reward + gamma * future_best - old_value)

    q_table[state][action] = new_value




alpha = 0.1      
gamma = 0.9     
epsilon = 0.2   

episodes = 500

for episode in range(episodes):
    state = env.reset()
    done = False

    while not done:
        action = choose_action(state, epsilon)
        new_state, reward, done = env.step(action)

        update_q(state, action, reward, new_state, alpha, gamma)

        state = new_state

print("\n--- TESTPHASE ---")

state = env.reset()
done = False
epsilon = 0   

while not done:
    action = max(q_table[state], key=q_table[state].get)
    print("Position:", state, "Aktion:", action)

    new_state, reward, done = env.step(action)
    state = new_state

print("Ziel erreicht!")