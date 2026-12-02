import csv
import matplotlib.pyplot as plt
#  Thực nghiệm 1: Ảnh hưởng của giá trị khởi tạo
# Phương trình: x^3 - 2x - 5 = 0

def f(x):
    return x**3 - 2*x - 5

def df(x):
    return 3*x**2 - 2

def newton_raphson(x0):
    x = x0

    for i in range(100):
        if abs(df(x)) < 1e-14:
            print("Dao ham gan bang 0")
            return None, i

        x_new = x - f(x) / df(x)

        if abs(x_new - x) < 1e-8 and abs(f(x_new)) < 1e-8:
            return x_new, i + 1

        x = x_new

    print("Khong hoi tu sau 100 vong lap")
    return None, 100
# Chạy thử với nhiều giá trị khởi tạo
# Đọc dữ liệu từ CSV để vẽ biểu đồ
x_values = []
iterations_values = []

with open("data/experiment_1.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        x_values.append(float(row["x0"]))
        iterations_values.append(int(row["so_vong_lap"]))

plt.plot(x_values, iterations_values, marker="o")
plt.xlabel("Gia tri khoi tao x0")
plt.ylabel("So vong lap")
plt.title("Anh huong cua x0 den so vong lap")
plt.grid(True)
plt.savefig("data/experiment_1.png")
plt.show()