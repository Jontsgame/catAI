import numpy as np

class Perceptron:
    def __init__(self, feature_count, lr=0.1):
        self.weights = np.random.randn(feature_count)
        self.bias = 0.0
        self.lr = lr

    def predict(self, x):
        return np.dot(self.weights, x) + self.bias

    def train(self, x, target):
        y = self.predict(x)
        error = target - y
        self.weights += self.lr * error * x
        self.bias += self.lr * error
