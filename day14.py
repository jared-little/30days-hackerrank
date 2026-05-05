class Difference:
    def __init__(self, a):
        self.__elements = a

	# Add your code here
    def computeDifference(self):
        minimum = 101
        maximum = 0
        for number in self.__elements:
            if number > maximum: maximum = number
            if number < minimum: minimum = number

        self.maximumDifference = maximum - minimum
# End of Difference class

_ = input()
a = [int(e) for e in input().split(' ')]

d = Difference(a)
d.computeDifference()

print(d.maximumDifference)