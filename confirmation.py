from VariablePrinter import VarPrint

class testclass(VarPrint):
    def __init__(self):
        super().__init__()
        self.a = 123
        self.b = 1.009 
        self.c = "Hello, World!"
        self.d = False
        self.e = iter([1, 2, 3])
        self.f = self.f()
        self.g = ["apple", self.c, "cherry"]
        self.h = (10, [20,30], 30, 40)
        self.i = range(0, 10, 2)
        self.j = b"hello"
        self.k = bytearray(b"hello")
        self.l = memoryview(b"hello")
        self.m = {1,2,3,4,5}
        self.n = frozenset([1, 2, 3])
        self.o = {"name": "Alice", "age": 25}
        self.p = None

    def f(self):
            yield 1
            yield 2
            yield 3

    def testmethod(self):
        self.Varcheck(self.e)

vp = testclass()
vp.testmethod()