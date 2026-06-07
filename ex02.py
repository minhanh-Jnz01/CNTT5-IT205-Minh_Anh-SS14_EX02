'''
1. Biến total_points được khai báo ở dòng 2 là biến toàn cục (Global) hay cục bộ (Local)? Tại sao?
-> Biến toàn cục vì nó được khai báo từ đầu và có thể được nhìn thấy từ bất kỳ đâu trong tệp mã nguồn (module).

2. Hãy giải thích thông báo lỗi: UnboundLocalError: local variable 'total_points' referenced before assignment. 
Tại sao Python lại coi total_points bên trong hàm là biến cục bộ (local variable) dù bên ngoài đã khai báo rồi?
-> Trình biên dịch python khi đọc biến total_points sẽ tự ngầm hiểu rằng nó là biến cục bộ mới, khi ấy biến chưa có 
giá trị nên việc tính toán sẽ gây ra lỗi tham chiếu. Tuân thủ theo ưu tiên sắp xếp cục bộ thì biến toàn cục bên
ngoài sẽ bị bỏ qua gây nên lỗi như trên
3.Nếu chúng ta chỉ muốn đọc (print) biến total_points bên trong hàm thay vì thay đổi (gán) nó thì chương trình 
có bị lỗi không?
-> Nếu chỉ đọc total_points mà không gán giá trị thì chỉu in màn hình con số 150 
 và biến này chỉ mang giá trị ban đầu là 100 gây sai lệch kết quá cuối cùng nó mang lại
4. Cách sửa 1: Từ khóa (keyword) nào trong Python giúp chúng ta khai báo bên trong hàm rằng: "Hãy sử dụng và 
thay đổi biến toàn cục ở bên ngoài, đừng tạo biến cục bộ mới"? Viết lại dòng lệnh đó.
-> Sử dụng từ khóa global để cho trình biên dịch không tạo biến cục bộ mới và sử dụng biến toàn cục bên ngoài hàm 
code đã sửa:
def add_reward_points(points_earned):
    global total_points
    total_points = total_points + points_earned
    print("Đã cộng thêm",points_earned, "điểm.")
5. Cách sửa 2 (Clean code hơn - Ưu tiên): Thay vì can thiệp trực tiếp vào biến toàn cục, một hàm tốt (pure function) 
nên nhận tham số đầu vào (tổng điểm cũ, điểm mới) và dùng lệnh gì để trả về tổng điểm đã cộng?
-> Dùng lệnh return trả về giá trị: 

def add_reward_points(points_earned):
    total_points = 100
    total_points = total_points + points_earned
    print("Đã cộng thêm",points_earned, "điểm.")
    return total_points
# Khách mua hàng được thưởng 50 điểm
final_total = add_reward_points(50)
# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", final_total )

'''

# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
# total_points = 100

# Hàm cộng điểm thưởng
# def add_reward_points(points_earned):
#     # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
#     global total_points
#     total_points = total_points + points_earned
#     print("Đã cộng thêm",points_earned, "điểm.")

def add_reward_points(total_points, points_earned):

    total_points = total_points + points_earned
    print("Đã cộng thêm",points_earned, "điểm.")
    return total_points

# Khách mua hàng được thưởng 50 điểm
final_total = add_reward_points(100, 50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", final_total )