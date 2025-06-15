# 示例: 定义一个类并创建实例
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"我是 {self.name}, 我今年 {self.age} 岁。")


# 创建对象
p1 = Person("Alice", 25)
p1.introduce()
