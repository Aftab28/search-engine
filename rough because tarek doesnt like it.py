class Example:

    category = "Python"

    def instance_method(self):
        return self.category

    @classmethod
    def class_method(cls):
        return cls.category

    @staticmethod
    def static_method():
        return "Hello Python"


obj = Example()

obj.instance_method()
Example.class_method()
Example.static_method()