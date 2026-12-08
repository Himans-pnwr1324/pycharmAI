class TrafficLight_Agent:
    def __init__(self):
        self.state = ''
    def percive_act(self,timedone):
        if timedone:
            if self.state =='red':
                self.state = 'green'
            else:
                self.state = 'red'
        return self.state

agent = TrafficLight_Agent()
light = input('Enter the state of light: ')
print('Current state ',agent.state)
print('time Done ', agent.percive_act(True))
print('Time done ', agent.percive_act(False))
