import Pyro5.api
@Pyro5.api.expose
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b


daemon = Pyro5.api.Daemon()
uri = daemon.register(Calculator)

print("Remote Object URI:", uri)
print("Server is ready...")

daemon.requestLoop()