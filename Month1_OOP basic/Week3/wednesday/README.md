# Bài thực hành Wednesday: Đa kế thừa và super()

Áp dụng đa kế thừa, MRO và `super()` trong [When Objects Are Alike](../when_objects_are_alike.md).

## Bài 1: Tái hiện và sửa Diamond Problem

Cả hai file đều định nghĩa bốn lớp `A`, `B(A)`, `C(A)`, `D(B, C)`:

```text
    A
   / \
  B   C
   \ /
    D
```

### Gọi trực tiếp lớp cha

Trong [diamond_without_super.py](diamond_without_super.py), `D.__init__()` gọi cả `B.__init__(self)` và `C.__init__(self)`. Mỗi nhánh lại gọi `A.__init__(self)`, nên phần khởi tạo chung chạy hai lần trên **cùng một đối tượng D**. Điều này có thể làm lặp thao tác đăng ký hoặc ghi đè trạng thái đã khởi tạo.

Chạy từ thư mục gốc dự án:

```powershell
python "Month1_OOP basic/Week3/wednesday/diamond_without_super.py"
```

Kết quả:

```text
MRO: D -> B -> C -> A -> object
D.__init__
B.__init__
A.__init__
C.__init__
A.__init__
A.__init__ calls: 2
```

MRO vẫn tồn tại, nhưng các lời gọi đích danh lớp cha ở đây không chuyển tiếp theo chuỗi MRO. Đây là lỗi do cách gọi hàm khởi tạo, không phải Python không xác định được phương thức cần gọi.

### Phối hợp bằng super()

Trong [diamond_with_super.py](diamond_with_super.py), mỗi lớp gọi `super().__init__()` đúng một lần, với chữ ký phương thức tương thích.

```powershell
python "Month1_OOP basic/Week3/wednesday/diamond_with_super.py"
```

Kết quả:

```text
MRO: D -> B -> C -> A -> object
D.__init__
B.__init__
C.__init__
A.__init__
A.__init__ calls: 1
```

`super()` tìm phương thức tiếp theo **sau lớp đang định nghĩa phương thức, trong MRO của đối tượng thực tế**. Với đối tượng `D`, `super()` trong `B.__init__()` gọi `C.__init__()`, dù `C` không phải lớp cha trực tiếp của `B`. Tiếp đó `C` chuyển tới `A`, rồi `A` chuyển tới `object.__init__()`.

Mọi dòng log đều được in trước lời gọi tiếp theo nên thứ tự hiển thị cũng là thứ tự đi vào các hàm khởi tạo. Biến thực thể `a_init_count` đếm số lần `A.__init__()` chạy; `getattr(..., 0)` giữ lại số đếm khi hàm bị gọi lặp.

Để chuỗi hoạt động đầy đủ, các lớp tham gia cần phối hợp dùng `super()` và chuyển tiếp tham số phù hợp. Chỉ sửa `D` sang `super()` trong khi `B` vẫn gọi trực tiếp `A` sẽ bỏ qua `C`.

## Bài 2: Truyền **kwargs qua chuỗi __init__ của ba lớp

Trong [cooperative_init.py](cooperative_init.py), `Contact(Person, EmailMixin)` kết hợp thông tin cá nhân và email. Cả ba lớp đều định nghĩa `__init__()` và gọi `super().__init__(**kwargs)` đúng một lần.

```python
class Contact(Person, EmailMixin):
    def __init__(self, *, phone: str, **kwargs) -> None:
        self.phone = phone
        super().__init__(**kwargs)
```

`*` yêu cầu truyền `phone` bằng tên. Python tách tham số được khai báo (`phone`) khỏi các keyword còn lại trước khi chạy thân hàm; `kwargs` chỉ chứa phần còn lại. Khi gọi `super().__init__(**kwargs)`, `**kwargs` bung từ điển thành các keyword arguments cho bước tiếp theo.

Với `Contact(name="Lan", email="lan@example.com", phone="0901234567")`:

| Bước theo MRO | Tham số lớp nhận riêng | kwargs chuyển tiếp |
| --- | --- | --- |
| `Contact.__init__` | `phone` | `name`, `email` |
| `Person.__init__` | `name` | `email` |
| `EmailMixin.__init__` | `email` | `{}` |
| `object.__init__` | Không có | Kết thúc chuỗi |

`Person` không kế thừa `EmailMixin`, nhưng `super()` trong `Person` vẫn chuyển đến `EmailMixin` khi đối tượng thực tế là `Contact`. Mỗi bước thao tác trên cùng một đối tượng, nên đối tượng cuối cùng có đủ `name`, `email`, `phone`.

Chạy từ thư mục gốc dự án:

```powershell
python "Month1_OOP basic/Week3/wednesday/cooperative_init.py"
```

Kết quả:

```text
MRO: Contact -> Person -> EmailMixin -> object
Contact: phone='0901234567', kwargs={'name': 'Lan', 'email': 'lan@example.com'}
Person: name='Lan', kwargs={'email': 'lan@example.com'}
EmailMixin: email='lan@example.com', kwargs={}
Contact: Lan, lan@example.com, 0901234567
```

Các lớp cần nhận phần tham số của mình, chuyển tiếp phần còn lại và có chữ ký tương thích. Đến `object.__init__()`, `kwargs` phải rỗng. Nếu truyền thêm keyword không lớp nào nhận, chẳng hạn `age=20`, chuỗi sẽ gây `TypeError` ở `object.__init__()`; không nên bỏ phần dư để che lỗi gõ sai tên tham số. Thiếu tham số bắt buộc như `email` cũng gây `TypeError` tại lớp cần tham số đó.
