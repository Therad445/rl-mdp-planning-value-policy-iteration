def get_action_value(mdp, state_values, state, action, gamma):
    """Compute Q(s, a) from current state values.

    Q(s, a) = sum_s' P(s'|s,a) * [R(s,a,s') + gamma * V(s')]
    """
    value = 0.0

    for next_state, prob in mdp.get_next_states(state, action).items():
        reward = mdp.get_reward(state, action, next_state)
        value += prob * (reward + gamma * state_values[next_state])

    return value
