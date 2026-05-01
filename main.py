class MathDojo:
	def __init__(self):
		self.result = 0

	def add(self, num, *nums):
		self.result += num
		for n in nums:
			self.result += n
		return self
	def substract(self, num, *nums):
		self.result -= num
		for n in nums:
			self.result -= n
			return self

			# ---TESTING----
md = MathDojo()
x = md.add(2).add(2, 5, 1).substract(3, 2).result

print(x)
