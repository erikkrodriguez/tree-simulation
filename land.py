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
        self.humidity = humidity

testDay = Weather(.8,.7)        
chance = (testDay.cloudcover + testDay.humidity) / 2

sun = round(((1 - testDay.cloudcover) * 100),0)

def rain():
    if  chance >= .7:
        return print("It Rained")
    else :
        return print("It didn't rain")
    
    
def sunshine():
    print(f"You are getting {sun}% sunlight!")
            
rain()
sunshine()





