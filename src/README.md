# Symbolic Regression with Genetic Programming
This project implements symbolic regression using a genetic programming (GP) approach in Python. The goal is to evolve mathematical expressions that best fit a given dataset, minimizing the mean squared error (MSE) between predicted and target values.

## Features
- Custom tree-based representation of mathematical expressions
- Support for a wide range of unary and binary functions (sin, cos, log, exp, add, multiply, etc.)
- Safe mathematical operations to avoid invalid values (e.g., division by zero)
- Tournament selection, crossover, and three types of mutation (subtree, point, permutation)
- Population diversity check and validation of tree structure
- Configurable hyperparameters (population size, generations, mutation/crossover rates)
- Designed for use in Jupyter Notebooks for interactive experimentation

## Main Parameters
- `POPULATION_SIZE`: Number of individuals in the population (default: 500)
- `GENERATIONS`: Number of generations to evolve (default: 10)
- `TOURNAMENT_SIZE`: Number of individuals in tournament selection
- `MUTATION_RATE`: Probability of mutation
- `CROSSOVER_RATE`: Probability of crossover

## File Structure
- `src/symreg.ipynb`: Main notebook with all code and explanations
- `data/`: Folder containing `.npz` files with datasets
- `Node` class: Represents nodes in the expression tree
- `genetic_programming` function: Main evolutionary loop

## Notes
- For quick tests, use smaller population and fewer generations.
- For best results, increase population and generations, but expect longer runtimes.