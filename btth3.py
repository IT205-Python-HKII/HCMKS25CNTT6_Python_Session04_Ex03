total_invoice = int(input("Nhập số lượng hóa đơn trong ca: "))
max = None
min = None
for i in range(1, total_invoice + 1):
    value_invoice = float(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    if max is None or value_invoice > max:
        max = value_invoice
    if min is None or value_invoice < min:
        min = value_invoice
print("--- THỐNG KÊ HÓA ĐƠN RIKKEI STORE ---")
print("Hóa đơn có giá trị cao nhất: ", max, "VND")
print("Hóa đơn có giá trị thấp nhất: ", min, "VND")