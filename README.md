
# RL MDP Planning: Value Iteration and Policy Iteration

Educational implementation and analysis of classical planning algorithms for finite Markov Decision Processes.

The project covers Bellman equations, contraction mapping intuition, custom MDP construction, Value Iteration, Policy Iteration, FrozenLake experiments, and convergence comparison.

## Contents

* Bellman operator contraction proof
* Custom finite MDP inspired by the "Inception" setting
* MDP simulation with hand-written policy agents
* Value Iteration
* Policy Iteration
* Policy evaluation via solving a linear system
* FrozenLake experiments with different slip probabilities
* Comparison of VI and PI convergence
* Bonus example where Value Iteration changes policy slowly

## Repository structure

```text
.
├── notebooks/
│   └── mdp_planning_value_policy_iteration.ipynb
├── reports/
│   └── mdp_planning_report.html
├── src/
│   └── mdp_get_action_value.py
├── scripts/
│   └── download_course_mdp.py
├── assets/
├── requirements.txt
├── .gitignore
└── README.md
```

## Main results

| Environment              | Value Iteration | Policy Iteration | Start value |
| ------------------------ | --------------: | ---------------: | ----------: |
| Custom MDP               |  103 iterations |     3 iterations |      3.7899 |
| FrozenLake 4x4, slip=0   |    7 iterations |     7 iterations |      0.5905 |
| FrozenLake 4x4, slip=0.1 |   17 iterations |     6 iterations |      0.4902 |
| FrozenLake 8x8, slip=0.2 |   34 iterations |     8 iterations |      0.1408 |

Policy Iteration converges in fewer outer iterations on most tested MDPs, while Value Iteration is simpler and updates values directly through Bellman optimality backups.

## How to run

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the course helper file:

```bash
python scripts/download_course_mdp.py
```

Open the notebook:

```bash
jupyter notebook notebooks/mdp_planning_value_policy_iteration.ipynb
```

## Notes

This repository is based on a reinforcement learning coursework assignment and was cleaned up for portfolio presentation. The focus is on clarity, reproducibility, and understanding of classical MDP planning methods.
