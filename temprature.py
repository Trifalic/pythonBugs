class TemperatureConverter:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return (self.celsius * (9 / 5)) + 32

    def __str__(self):
        return f"{self.celsius}°C = {self.to_fahrenheit()}°F"


# Test code
temp = TemperatureConverter(100)
print(temp)  # Expected: 100°C = 212°F
