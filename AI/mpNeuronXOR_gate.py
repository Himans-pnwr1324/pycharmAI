class McCullochPittsNeuron:
    def __init__(self, weights, threshold):
        self.weights = weights
        self.threshold = threshold

    def activate(self, inputs):
        if len(inputs) != len(self.weights):
            raise ValueError("Number of inputs must match number of weights")
        weighted_sum = sum(w * x for w, x in zip(self.weights, inputs))
        return 1 if weighted_sum >= self.threshold else 0


def XOR_gate():
    neuron1 = McCullochPittsNeuron(weights=[1, -1], threshold=0)
    neuron2 = McCullochPittsNeuron(weights=[-1, 1], threshold=0)
    neuron3 = McCullochPittsNeuron(weights=[1, 1], threshold=1)

    x1 = int(input("Enter input x1 (0 or 1): "))
    x2 = int(input("Enter input x2 (0 or 1): "))

    h1 = neuron1.activate([x1, x2])
    h2 = neuron2.activate([x1, x2])

    output = neuron3.activate([h1, h2])

    print(f"XOR({x1}, {x2}) = {output}")


def main():
    while True:
        print("\n1. XOR Gate  2. Exit")
        choice = input("Enter choice: ")
        if choice == '1':
            XOR_gate()
        elif choice == '2':
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
