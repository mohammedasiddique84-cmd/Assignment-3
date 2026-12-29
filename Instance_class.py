class ClassInspector:
    @staticmethod
    def get_class_name(instance: object) -> str:
        return type(instance).__name__
    
class MyCustomClassInspector:
    pass

obj = MyCustomClassInspector()

print(ClassInspector.get_class_name(obj))
print(ClassInspector.get_class_name(42))      
print(ClassInspector.get_class_name([1, 2]))