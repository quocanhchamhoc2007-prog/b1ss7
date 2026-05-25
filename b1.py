student_name = " nguYEn vAn a "

student_code = " rk-001-python "
email =" Student01@GMAIL.COM "
student_name.strip()
student_name.title()
student_code.strip()
student_code.upper()
email.strip()
email.lower()
print("Ho ten:", student_name)
print("Mã học vien:", student_code)
print("Email:", email)

#  lỗi ở đây là khoảng trắng 2 đầu còn sai vì dùng hàm thì phải khai báo 1 biến mới để nhận giá trị mới mà nó trả về hoặc viết thằng vào hàm print 
#  sửa code
student_name = " nguYEn vAn a "
student_code = " rk-001-python "
email =" Student01@GMAIL.COM "
print("--------------------------------------------")
print(student_name.strip().title())
print(student_code.strip().upper())
print(email.strip().lower())
