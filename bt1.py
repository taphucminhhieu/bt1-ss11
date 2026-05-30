# # Thông tin sản phẩm ban đầu
# product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# # Lấy mã sản phẩm
# product_code = product_info[1]

# # Lấy tên sản phẩm
# product_name = product_info[2]

# # Đếm số lượng thông tin sản phẩm
# product_length = product_info.length()

# # Cập nhật giá bán
# product_info[3] = 279000

# print("Mã sản phẩm:", product_code)
# print("Tên sản phẩm:", product_name)
# print("Số lượng thông tin sản phẩm:", product_length)
# print("Thông tin sản phẩm sau cập nhật:", product_info)


# phân tích code :
# Tuple product_info ban đầu có 4 phần tử 
# phần tử 'SP001'đang nằm ở index [0]
# đoạn mã  product_code = product_info[1] sai do : 
# nó bị nhầm index đang ra muốn in ra code thì phải là index [0]

# phần tử "Áo polo nam" đang nằm ở vị trí [1]
# product_name = product_info[2] đoạn này sai do đoạn này đang muốn lấy index [1] mà code thì là [2]

# product_length = product_info.length() ko có .length() chỉ có len()
# muốn đếm phần tử thì dùng len(name của tuble)

# product_info[3] = 279000 không hợp lệ là do  
# đoạn trên không thể trực tiếp sửa trong tuble mà chỉ đổi giữ liêu và in ra là số mới 


# sửa lỗi: 
# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
switch_list = list(product_info)

switch_list[3] = 279000

product_info = tuple(switch_list)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)
