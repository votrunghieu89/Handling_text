from abc import ABC as ab,abstractmethod as a
import numpy as np
import pandas as pd

class Animal(ab):
    def __init__(self,name,hair_color,eye):
        self.__name = name
        self.__hair_color=hair_color
        self.__eye=eye
    @property
    def getName(self):
        return self.__name
    @property
    def getHair_color(self):
        return self.__hair_color
    @property
    def getEye(self):
        return  self.__eye
    @a
    def make_sound(self):
        print("Animal is making a sound")