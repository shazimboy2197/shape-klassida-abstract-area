from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Kvadrat(Shape):
    def __init__(self, a):
        self.a = a

    def area(self):
        return self.a ** 2

class OltiBurchak(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5

class Doira(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r ** 2
```

Kodda `Shape` klassi abstract klass sifatida yaratilgan bo'lib, `area` metodini abstract metod sifatida belgilangan. Keyin `Kvadrat`, `OltiBurchak` va `Doira` klasslari `Shape` klassidan meros olgan bo'lib, `area` metodini implementatsiya qilgan.
