# SUV hierarchy
import abc

class Tractor:
    __metaclass__ = abc.ABCMeta

    def __init__(self):
        raise NotImplementedError()

    def getTractorName(self):
        raise NotImplementedError()

    def getTractorFeatures(self):
        raise NotImplementedError()

class LuxuryTractor(Tractor):
    def __init__(self, tName):
        self.__name = tName
    def getTractorName(self):
        return self.__name
    def getTractorFeatures(self):
        return "Luxury Tractor Features "

class NonLuxuryTractor(Tractor):
    def __init__(self, tName):
        self.__name = tName
    def getTractorName(self):
        return self.__name
    def getTractorFeatures(self):
        return "Non-Luxury Tractor Features "