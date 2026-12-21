class FirstClass:
	def setdata(self, value):
		self.data = value

	def display(self):
		print(self.data)

class SecondClass(FirstClass):
	def display(self):
		print(f'Current value = {self.data}')

class ThirdClass(SecondClass):
	def __init__(self, value):
		self.data = value

	def __add__(self, other):
		return ThirdClass(self.data + other)

	def __str__(self):
		return f'[ThirdClass: {self.data}]'

	def mul(self, other):
		self.data *= other

class Person:
	def __init__(self, name, jobs, age=None):
		self.name = name
		self.jobs = jobs
		self.age = age

	def info(self):
		return (self.name, self.jobs)

