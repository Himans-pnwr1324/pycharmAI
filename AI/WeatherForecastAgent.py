class WeatherAgent:
    def __init__(self):
        self.records = []

    def record(self, weather):
        self.records.append(weather)

    def predict(self):
        if self.records.count("rainy") > self.records.count("sunny"):
            return "rainy"
        else:
            return "sunny"


weather = WeatherAgent()
weather.record("rainy")
weather.record("sunny")
weather.record("rainy")
print("Prediction:", weather.predict())