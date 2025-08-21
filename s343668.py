import numpy as np

def f1(x: np.ndarray) -> np.ndarray:
    return np.sin(x[0])

def f2(x: np.ndarray) -> np.ndarray:
    return np.sinh(np.cosh(0.50339 * x[1]) + ((0.99304 - x[2]) + (x[0] * 0.93155))) + np.sinh(x[1])

def f3(x: np.ndarray) -> np.ndarray:
    return np.sinh(0.83316 - x[1]) - np.abs(np.abs(np.abs((-0.18480 / x[2]) / (x[0] - x[2]))))

def f4(x: np.ndarray) -> np.ndarray:
    return np.sin(np.sin(np.sinh(x[1]))) + np.exp(np.sinh(np.sin(0.90249) * np.cos(x[1])))

def f5(x: np.ndarray) -> np.ndarray:
    return (x[1] / np.log(np.sin(np.tan(x[1] * x[0]))) ** np.exp(x[1]))

def f6(x: np.ndarray) -> np.ndarray:
    return x[1] / (np.cosh(-0.34108) - np.sinh(0.43094))

def f7(x: np.ndarray) -> np.ndarray:
    return np.cosh(np.cosh(np.cosh(np.tanh(-0.28005) + np.sin(x[1]))))

def f8(x: np.ndarray) -> np.ndarray:
    return (((np.exp(x[0]) ** (np.sin(x[0] - x[3]) / np.log(np.log(x[1])) ** np.abs(np.abs(x[5] + x[2])))) ** np.sin(np.sqrt(np.tanh(x[4]))) + np.sin(((x[1] ** x[0]) - np.tan(x[1])) / np.sin((x[0] ** x[5])))) ** (np.tan((np.sinh(x[2]) ** np.sinh(x[0]))) - (np.abs(np.tanh(x[2])) ** np.sinh(x[3] + x[1])) ** np.sin((np.exp(np.sinh(x[2])) + x[4]) + (np.abs(x[3]) + (x[0] - x[5])))))