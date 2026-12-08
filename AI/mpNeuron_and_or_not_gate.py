class McCullochPittsNeuron:
    def __init__(self, weights, threshold):
        self.weights = weights
        self.threshold = threshold

    def activate(self, inputs):
        if len(inputs) != len(self.weights):
            raise ValueError("Number of inputs must match number of weights")
        weighted_sum = sum(w * x for w, x in zip(self.weights, inputs))
        return 1 if weighted_sum >= self.threshold else 0


def AND_gate():
    neuron = McCullochPittsNeuron(weights=[1, 1], threshold=2)
    x1 = int(input("Enter input x1 (0 or 1): "))
    x2 = int(input("Enter input x2 (0 or 1): "))
    output = neuron.activate([x1, x2])
    print(f"Output: {output}")


def OR_gate():
    neuron = McCullochPittsNeuron(weights=[1, 1], threshold=1)
    x1 = int(input("Enter input x1 (0 or 1): "))
    x2 = int(input("Enter input x2 (0 or 1): "))
    output = neuron.activate([x1, x2])
    print(f"Output: {output}")


def NOT_gate():
    neuron = McCullochPittsNeuron(weights=[-1], threshold=0)
    x = int(input("Enter input x (0 or 1): "))
    output = neuron.activate([x])
    print(f"Output: {output}")


def main():
    while True:
        print("\n1. AND Gate  2. OR Gate  3. NOT Gate  4. Exit")
        choice = input("Enter choice: ")
        if choice == '1':
            AND_gate()
        elif choice == '2':
            OR_gate()
        elif choice == '3':
            NOT_gate()
        elif choice == '4':
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()