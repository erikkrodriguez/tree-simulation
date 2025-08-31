import random


class land :
    def __init__(self, plot, quality, fpercent, wsaturation):
        self.plot = plot
        self.quality = quality
        self.fpercent = fpercent
        self.wsaturation = wsaturation

class Weather:
    def __init__(self, cloudcover, humidity):
        self.cloudcover = cloudcover
        self.humidty = humidity
chance = (Weather.humidity + Weather.cloudcover) / 2

rain = False

sun = (1 - Weather.cloudcover) * 100

def rain():
    if chance >= .7:
        return rain == True
    
def sunshine():
    print(f"You are getting {sun}% sunlight!")
            
test1 = Weather()






