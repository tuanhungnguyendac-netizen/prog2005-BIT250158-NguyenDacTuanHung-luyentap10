# bài 1


# bài 2
a = input('Nhập vào chuỗi: ')
a1 = input('Nhập vào 1 ký tự: ')
dem = 0
for i in a:
    if i == a1:
        dem = dem + 1
print(dem,'lần xuất hiện')

# bài 3
def giai_thua(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * giai_thua(n-1)
n = int(input('Nhập vào số: '))
ket_qua = giai_thua(n)
print('giai thừa của',n,'là:', ket_qua)

# bài 4
b = input('Nhập vào: ')
if b == '':
    print('lỗi vì bạn đã nhập chuỗi rỗng')
else:
    print('Độ dài chuỗi của bạn là:',len(b))

# Bài 5
from matplotlib import pyplot as plt
import numpy as np

x = np.arange(-5, 5, 0.0001)
y = x**2
z = x**3

plt.figure(figsize=(5.5, 2))
plt.subplot(1, 2, 1)  # 1 hàng, 2 cột, biểu đồ đầu tiên
plt.plot(x, y, 'b')  # Biểu đồ màu xanh
plt.subplot(1, 2, 2)  # 1 hàng, 2 cột, biểu đồ thứ hai
plt.plot(x, z, 'r')  # Biểu đồ màu đỏ
plt.show()

#Bài 6
chuoi = input("Nhập chuỗi: ")

chuoi_dao = ""
for i in range(len(chuoi) - 1, -1, -1):
    chuoi_dao += chuoi[i]

print("Chuỗi đảo ngược là:", chuoi_dao)

#bài 7
mat_ma = 'python123'
tap_rong = ""
while tap_rong != mat_ma:
    tap_rong = input('Nhập mật mã: ')
    if tap_rong != mat_ma:
        tap_rong = input('Sai mật khẩu vui lòng thử lại')
print('Chào mừng bạn đăng nhập thành công')

# bài 8,10



#bài 9
class Person:
    def __init__(self, name, age):
        if age < 0:
            raise ValueError("Tuổi không hợp lệ!")
        self._name = name
        self._age = age
    def get_name(self):
        return self._name
    def get_age(self):
        return self._age
    def set_name(self, name):
        self._name = name
    def __str__(self):
        return f"Tên: {self._name}, Tuổi: {self._age}"
    def introduce(self):
        return f"Xin chào, tôi là {self._name}"
    @classmethod
    def from_string(cls, data):
        name, age = data.split("-")
        return cls(name, int(age))
    @staticmethod
    def is_adult(age):
        return age >= 18
    def __eq__(self, other):
        return self._name == other._name and self._age == other._age
class Student(Person):
    def __init__(self, name, age, score):
        super().__init__(name, age)
        if score < 0 or score > 10:
            raise ValueError("Điểm phải từ 0 đến 10!")
        self._score = score
    def get_score(self):
        return self._score
    def set_score(self, score):
        if score < 0 or score > 10:
            raise ValueError("Điểm không hợp lệ!")
        self._score = score
    def __str__(self):
        return f"{super().__str__()}, Điểm: {self._score}"
    def rank(self):
        if self._score >= 8:
            return "Giỏi"
        elif self._score >= 5:
            return "Trung bình"
        else:
            return "Yếu"
    @classmethod
    def create_default(cls):
        return cls("Unknown", 18, 5)
    @staticmethod
    def is_valid_score(score):
        return 0 <= score <= 10


