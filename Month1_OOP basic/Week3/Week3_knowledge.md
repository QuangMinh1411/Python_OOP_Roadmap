# Week 3 — Python OOP: Inheritance, super(), MRO và Mixin

## Mục tiêu học tập

- Hiểu rõ quan hệ **is-a** và cách dùng `super()` trong kế thừa đơn và đa kế thừa.
- Nắm vững thuật toán **MRO (C3 Linearization)** để dự đoán thứ tự tìm phương thức.
- Biết cách tách nhỏ tính năng tái sử dụng bằng **Mixin Classes**.

| Chủ đề | Câu hỏi cần giải quyết |
| --- | --- |
| Inheritance | Khi nào nên sử dụng quan hệ is-a? |
| super() | Làm thế nào để mở rộng hành vi đã có? |
| MRO | Python tìm kiếm phương thức theo thứ tự nào? |
| C3 Linearization | Python xác định thứ tự đó như thế nào? |
| Mixin | Làm thế nào để chia nhỏ và tái sử dụng chức năng? |

---

## 1. Quan hệ is-a và thiết kế kế thừa

### 1.1. Quan hệ is-a là gì?

Quan hệ **is-a** biểu diễn việc một kiểu đối tượng cụ thể là một loại của kiểu tổng quát hơn.

- Dog is an Animal.
- Car is a Vehicle.
- Manager is an Employee.
- PDFDocument is a Document.

```mermaid
classDiagram
    Animal <|-- Dog
    Animal <|-- Cat
    Animal <|-- Bird

    class Animal {
        +name
        +eat()
        +speak()
    }
    class Dog {
        +speak()
    }
    class Cat {
        +speak()
    }
    class Bird {
        +speak()
        +fly()
    }
```

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def speak(self):
        raise NotImplementedError


class Dog(Animal):
    def speak(self):
        print("Woof!")


class Cat(Animal):
    def speak(self):
        print("Meow!")


dog = Dog("Lucky")
cat = Cat("Mimi")

dog.eat()
dog.speak()
cat.eat()
cat.speak()
```

Kết quả:

```text
Lucky is eating
Woof!
Mimi is eating
Meow!
```

Class con kế thừa các hành vi chung và có thể override phương thức để cung cấp cách thực hiện chuyên biệt.

### 1.2. Kiểm tra quan hệ is-a

```python
print(isinstance(dog, Dog))     # True
print(isinstance(dog, Animal))  # True
print(isinstance(dog, Cat))     # False

print(issubclass(Dog, Animal))  # True
print(issubclass(Cat, Animal))  # True
print(issubclass(Animal, Dog))  # False

print(type(dog) is Animal)      # False
print(type(dog) is Dog)         # True
```

| Hàm/thuộc tính | Mục đích |
| --- | --- |
| `isinstance(obj, cls)` | Kiểm tra object có thuộc kiểu đã chỉ định, kể cả kiểu được kế thừa |
| `issubclass(cls1, cls2)` | Kiểm tra quan hệ kiểu con |
| `type(obj)` | Lấy kiểu trực tiếp của object |
| `cls.__bases__` | Lấy các class cha trực tiếp |
| `cls.__mro__` | Lấy thứ tự phân giải phương thức |

### 1.3. Polymorphism — Tính đa hình

Có thể sử dụng Dog và Cat thông qua cùng một giao diện Animal.

```python
def animal_speak(animal: Animal):
    animal.speak()


animals = [Dog("Lucky"), Cat("Mimi")]

for animal in animals:
    animal_speak(animal)
```

Kết quả:

```text
Woof!
Meow!
```

Hàm dựa vào hợp đồng hành vi của Animal. Cách thực hiện cụ thể phụ thuộc vào object. Type hint trong Python hỗ trợ tài liệu và kiểm tra kiểu tĩnh, không tự động cưỡng chế kiểu tại runtime.

### 1.4. Phân biệt is-a, has-a và can-do

| Quan hệ | Ý nghĩa | Kỹ thuật thường dùng |
| --- | --- | --- |
| Is-a | Là một loại của | Inheritance |
| Has-a | Sở hữu hoặc sử dụng thành phần | Composition |
| Can-do | Có khả năng thực hiện hành vi | Mixin, Protocol hoặc Composition |

Ví dụ một chiếc xe là Vehicle, có Engine và có thể phát nhạc.

```python
class Vehicle:
    def move(self):
        print("Moving")


class Engine:
    def start(self):
        print("Engine started")


class MusicMixin:
    def play_music(self):
        print("Playing music")


class Car(MusicMixin, Vehicle):
    def __init__(self):
        self.engine = Engine()


car = Car()
car.engine.start()
car.move()
car.play_music()
```

```mermaid
classDiagram
    Vehicle <|-- Car
    MusicMixin <|-- Car
    Car *-- Engine

    class Vehicle {
        +move()
    }
    class MusicMixin {
        +play_music()
    }
    class Car {
        +engine
    }
    class Engine {
        +start()
    }
```

`class Car(Engine)` hợp lệ về cú pháp. Về mô hình nghiệp vụ, Composition phù hợp với quan hệ chiếc xe sở hữu động cơ.

### 1.5. Liên hệ Liskov Substitution Principle (LSP)

Đối tượng class con cần có thể thay thế đối tượng class cha mà vẫn bảo toàn hợp đồng hành vi của class cha.

Ví dụ thiết kế có vấn đề:

```python
class Bird:
    def fly(self):
        print("Flying")


class Penguin(Bird):
    def fly(self):
        raise NotImplementedError
```

Penguin là một loài chim nhưng không đáp ứng cam kết fly() của thiết kế Bird trên. Ta có thể tách những khả năng chuyên biệt:

```python
class Bird:
    def eat(self):
        print("Eating")


class FlyMixin:
    def fly(self):
        print("Flying")


class SwimMixin:
    def swim(self):
        print("Swimming")


class Eagle(FlyMixin, Bird):
    pass


class Penguin(SwimMixin, Bird):
    pass


class Duck(FlyMixin, SwimMixin, Bird):
    pass
```

```mermaid
classDiagram
    Bird <|-- Eagle
    Bird <|-- Penguin
    Bird <|-- Duck
    FlyMixin <|-- Eagle
    FlyMixin <|-- Duck
    SwimMixin <|-- Penguin
    SwimMixin <|-- Duck
```

Bird giữ các hành vi chung, từng class con bổ sung những khả năng phù hợp.

---

## 2. Sử dụng super() trong kế thừa đơn

### 2.1. Override phương thức

```python
class Employee:
    def work(self):
        print("Working")


class Developer(Employee):
    def work(self):
        print("Writing code")


Developer().work()
```

```text
Writing code
```

Phương thức Employee.work() không tự động thực thi khi Developer đã override nó.

### 2.2. Mở rộng phương thức bằng super()

```python
class Employee:
    def work(self):
        print("Working")


class Developer(Employee):
    def work(self):
        print("Preparing IDE")
        super().work()
        print("Writing code")


Developer().work()
```

Kết quả:

```text
Preparing IDE
Working
Writing code
```

Có thể thực hiện logic trước hoặc sau lời gọi super() để mở rộng hành vi được kế thừa.

### 2.3. super().__init__() và khởi tạo object

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language


dev = Developer(name="Quan", salary=3000, language="Python")
print(vars(dev))
```

```python
{'name': 'Quan', 'salary': 3000, 'language': 'Python'}
```

```mermaid
sequenceDiagram
    participant U as Caller
    participant D as Developer
    participant E as Employee

    U->>D: Developer(name, salary, language)
    D->>E: super().__init__(name, salary)
    Note over E: Khởi tạo name và salary
    E-->>D: return
    Note over D: Khởi tạo language
    D-->>U: Object đã khởi tạo
```

Nếu Developer tự định nghĩa constructor nhưng không khởi tạo Employee:

```python
class Developer(Employee):
    def __init__(self, name, salary, language):
        self.language = language


dev = Developer("Quan", 3000, "Python")
# print(dev.name)  # AttributeError
```

Khi class con override `__init__()`, Python không tự động gọi thêm constructor của class cha.

---

## 3. Sử dụng super() trong đa kế thừa

### 3.1. Bản chất của super()

Trong một instance method thông thường được định nghĩa trong class B, hai cách viết tương đương:

```python
super().process()
super(B, self).process()
```

`super()` là một proxy hỗ trợ tra cứu thuộc tính và phương thức. Kiểu thực tế của object xác định danh sách MRO, còn class định nghĩa phương thức xác định vị trí bắt đầu tra cứu ngay sau class đó.

### 3.2. Diamond Inheritance

```python
class A:
    def process(self):
        print("A")


class B(A):
    def process(self):
        print("B")
        super().process()


class C(A):
    def process(self):
        print("C")
        super().process()


class D(B, C):
    def process(self):
        print("D")
        super().process()


D().process()
print([cls.__name__ for cls in D.mro()])
```

```mermaid
flowchart TD
    A --> B
    A --> C
    B --> D
    C --> D
```

Kết quả:

```text
D
B
C
A
['D', 'B', 'C', 'A', 'object']
```

| Vị trí gọi super() | Phương thức được gọi tiếp theo |
| --- | --- |
| D | B.process() |
| B | C.process() |
| C | A.process() |
| A | Kết thúc vì không gọi super() |

Mặc dù B chỉ khai báo kế thừa A, super() trong B có thể tìm thấy C khi object thực tế thuộc D.

### 3.3. Hành vi phụ thuộc vào object thực tế

```python
B().process()  # B, A
D().process()  # D, B, C, A
```

| Object | MRO | super() trong B gọi đến |
| --- | --- | --- |
| B() | B → A → object | A |
| D() | D → B → C → A → object | C |

Bạn cũng có thể chỉ định vị trí bắt đầu bằng `super(B, obj)`.

### 3.4. Thứ tự thực thi trước và sau super()

```python
class A:
    def execute(self):
        print("A: execute")


class B(A):
    def execute(self):
        print("B: before")
        super().execute()
        print("B: after")


class C(A):
    def execute(self):
        print("C: before")
        super().execute()
        print("C: after")


class D(B, C):
    def execute(self):
        print("D: before")
        super().execute()
        print("D: after")


D().execute()
```

Kết quả:

```text
D: before
B: before
C: before
A: execute
C: after
B: after
D: after
```

```mermaid
sequenceDiagram
    participant D
    participant B
    participant C
    participant A

    Note over D: D before
    D->>B: super().execute()
    Note over B: B before
    B->>C: super().execute()
    Note over C: C before
    C->>A: super().execute()
    Note over A: A execute
    A-->>C: return
    Note over C: C after
    C-->>B: return
    Note over B: B after
    B-->>D: return
    Note over D: D after
```

| Vị trí logic | Thứ tự thực thi khi thành công |
| --- | --- |
| Trước super() | D → B → C |
| Phương thức cuối | A |
| Sau super() | C → B → D |

Sử dụng `try...finally` nếu cần bảo đảm việc dọn dẹp tài nguyên ngay cả khi phát sinh exception.

### 3.5. Vì sao nên dùng super() nhất quán?

Gọi trực tiếp class cha trong Diamond Inheritance có thể thực thi A hai lần:

```python
class A:
    def show(self):
        print("A")


class B(A):
    def show(self):
        print("B")
        A.show(self)


class C(A):
    def show(self):
        print("C")
        A.show(self)


class D(B, C):
    def show(self):
        print("D")
        B.show(self)
        C.show(self)


D().show()
```

```text
D
B
A
C
A
```

Sử dụng super() nhất quán, thống nhất chữ ký phương thức và có điểm kết thúc giúp các class phối hợp qua **Cooperative Multiple Inheritance**.

---

## 4. MRO và thuật toán C3 Linearization

### 4.1. MRO là gì?

**MRO (Method Resolution Order)** là thứ tự tra cứu các phương thức và thuộc tính trên hệ thống kế thừa. Đối với class Python thông thường, MRO được xác định bằng C3 Linearization.

```python
print(D.__bases__)     # Tuple các class cha trực tiếp
print(D.__mro__)       # Tuple MRO
print(D.mro())         # List MRO
print(" → ".join(cls.__name__ for cls in D.__mro__))
```

C3 biến đồ thị kế thừa thành danh sách tuyến tính. Các nguyên tắc:

1. Class con đứng trước class cha.
2. Bảo toàn thứ tự khai báo các class cha trực tiếp (Local Precedence Order).
3. Bảo toàn thứ tự tương đối trong MRO của các class cha (Monotonicity).
4. Mỗi class chỉ xuất hiện một lần.

Monotonicity nghĩa là nếu X đứng trước Y trong MRO của một class cha, X vẫn phải đứng trước Y trong MRO của các class con hợp lệ.

### 4.2. Công thức C3

Với `class X(A, B, C)`:

$$
L(X) = [X] + merge(L(A), L(B), L(C), [A,B,C])
$$

Công thức tổng quát:

$$
L(C) = [C] + merge(L(B_1), \ldots, L(B_n), [B_1, \ldots, B_n])
$$

| Ký hiệu | Ý nghĩa |
| --- | --- |
| L(C) | MRO của class C |
| L(Bᵢ) | MRO của class cha thứ i |
| [C] | Danh sách chứa class C |
| + | Phép nối danh sách |
| merge | Thuật toán hợp nhất danh sách |
| [B₁, ..., Bₙ] | Danh sách class cha trực tiếp theo thứ tự khai báo |

Điều kiện cơ sở: `L(object) = [object]`.

Danh sách cuối trong merge giữ thứ tự khai báo các class cha trực tiếp.

### 4.3. Head, Tail và Good Head

```python
sequence = ["A", "B", "C", "D"]
head = sequence[0]   # A
tail = sequence[1:]  # B, C, D
```

| Sequence | Head | Tail |
| --- | --- | --- |
| [A, B, C, D] | A | [B, C, D] |
| [B, C, D] | B | [C, D] |
| [C, D] | C | [D] |
| [D] | D | [] |

**Good Head** là phần tử đầu danh sách không nằm trong phần đuôi của bất kỳ danh sách nào đang xét.

Ví dụ:

```text
S1 = [A, B, C]
S2 = [D, A, E]
S3 = [D, B]
```

A xuất hiện trong Tail của S2, nghĩa là phải chọn D trước A. D không nằm trong Tail nào nên được chọn.

### 4.4. Quy trình merge

1. Loại bỏ danh sách rỗng.
2. Nếu không còn danh sách, trả về kết quả.
3. Duyệt Head từ danh sách đầu tiên đến cuối.
4. Nếu Head nằm trong Tail của bất kỳ danh sách nào, bỏ qua ứng viên đó tạm thời.
5. Khi tìm thấy Good Head đầu tiên, thêm nó vào kết quả.
6. Xóa ứng viên khỏi tất cả danh sách có nó ở Head, rồi xét lại từ đầu.
7. Nếu còn danh sách mà không có Good Head, phát sinh TypeError.

```mermaid
flowchart TD
    Start([Bắt đầu merge]) --> Clean["Loại bỏ danh sách rỗng"]
    Clean --> Empty{"Còn danh sách?"}
    Empty -->|Không| Done([Trả về kết quả])
    Empty -->|Có| First["Xét danh sách đầu tiên"]
    First --> Candidate["Lấy Head làm ứng viên"]
    Candidate --> Tail{"Ứng viên xuất hiện trong Tail bất kỳ?"}
    Tail -->|Không| Append["Thêm ứng viên vào kết quả"]
    Append --> Remove["Xóa khỏi mọi Head tương ứng"]
    Remove --> Clean
    Tail -->|Có| Next{"Còn danh sách chưa xét?"}
    Next -->|Có| Advance["Xét danh sách kế tiếp"]
    Advance --> Candidate
    Next -->|Không| Error["TypeError: Inconsistent MRO"]
```

### 4.5. Ví dụ tính MRO phức tạp bằng tay

```python
class A: pass
class B: pass
class C: pass

class D(A, B): pass
class E(B, C): pass
class F(A, C): pass

class G(D, E, F): pass
```

```mermaid
flowchart TD
    O[object] --> A
    O --> B
    O --> C
    A --> D
    B --> D
    B --> E
    C --> E
    A --> F
    C --> F
    D --> G
    E --> G
    F --> G
```

Quy ước O = object.

**Bước 1. Tính MRO của các class cơ sở và trung gian.**

```text
L(A) = [A, O]
L(B) = [B, O]
L(C) = [C, O]

L(D) = [D, A, B, O]
L(E) = [E, B, C, O]
L(F) = [F, A, C, O]
```

**Bước 2. Viết biểu thức merge của G.**

```text
L(G) = [G] + merge(
    [D, A, B, O],
    [E, B, C, O],
    [F, A, C, O],
    [D, E, F]
)
```

**Bước 3. Xét theo từng vòng.**

| Vòng | S1 | S2 | S3 | S4 | Ứng viên bị chặn | Chọn |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | D A B O | E B C O | F A C O | D E F | — | D |
| 2 | A B O | E B C O | F A C O | E F | A nằm trong Tail S3 | E |
| 3 | A B O | B C O | F A C O | F | A bị S3 chặn, B bị S1 chặn | F |
| 4 | A B O | B C O | A C O | ∅ | — | A |
| 5 | B O | B C O | C O | ∅ | — | B |
| 6 | O | C O | C O | ∅ | O nằm trong Tail S2 và S3 | C |
| 7 | O | O | O | ∅ | — | O |

Ở vòng 3, F phải đứng trước A và A phải đứng trước B nên cả A và B đều chưa thể chọn. Sau khi chọn F, quay lại đầu S1 và chọn A.

**Kết quả:**

```text
G → D → E → F → A → B → C → object
```

```python
print([cls.__name__ for cls in G.mro()])
```

```text
['G', 'D', 'E', 'F', 'A', 'B', 'C', 'object']
```

### 4.6. Ví dụ nâng cao với 10 class và nhiều nhánh chung

```python
class A: pass
class B: pass
class C: pass
class D: pass
class E: pass

class K1(A, B, C): pass
class K2(D, B, E): pass
class K3(D, A): pass

class Z(K1, K2, K3): pass
```

```mermaid
flowchart TD
    O[object] --> A
    O --> B
    O --> C
    O --> D
    O --> E
    A --> K1
    B --> K1
    C --> K1
    D --> K2
    B --> K2
    E --> K2
    D --> K3
    A --> K3
    K1 --> Z
    K2 --> Z
    K3 --> Z
```

Các class chia sẻ A, B, D và object giữa nhiều nhánh.

```text
L(K1) = [K1, A, B, C, O]
L(K2) = [K2, D, B, E, O]
L(K3) = [K3, D, A, O]

L(Z) = [Z] + merge(
    [K1, A, B, C, O],
    [K2, D, B, E, O],
    [K3, D, A, O],
    [K1, K2, K3]
)
```

| Vòng | S1 | S2 | S3 | S4 | Ứng viên bị chặn | Chọn |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | K1 A B C O | K2 D B E O | K3 D A O | K1 K2 K3 | — | K1 |
| 2 | A B C O | K2 D B E O | K3 D A O | K2 K3 | A bị S3 chặn | K2 |
| 3 | A B C O | D B E O | K3 D A O | K3 | A và D bị S3 chặn | K3 |
| 4 | A B C O | D B E O | D A O | ∅ | A bị S3 chặn | D |
| 5 | A B C O | B E O | A O | ∅ | — | A |
| 6 | B C O | B E O | O | ∅ | — | B |
| 7 | C O | E O | O | ∅ | — | C |
| 8 | O | E O | O | ∅ | O bị S2 chặn | E |
| 9 | O | O | O | ∅ | — | O |

Ở vòng 7, C và E đều là Good Head. C được chọn trước vì S1 được xét trước S2.

```text
Z → K1 → K2 → K3 → D → A → B → C → E → object
```

```python
assert [c.__name__ for c in Z.mro()] == [
    "Z", "K1", "K2", "K3", "D", "A", "B", "C", "E", "object"
]
```

Có thể nhìn C3 dưới góc độ các ràng buộc thứ tự. Trong sơ đồ dưới, mũi tên có nghĩa là class ở đầu phải xuất hiện trước class ở cuối trong MRO.

```mermaid
flowchart TD
    Z --> K1
    K1 --> K2
    K1 --> A
    K2 --> K3
    K2 --> D
    K3 --> D
    D --> A
    D --> B
    A --> B
    B --> C
    B --> E
    C --> O[object]
    E --> O
    A --> O
```

C3 tương tự việc sắp xếp topo trên các ràng buộc được tạo bởi MRO của class cha và thứ tự khai báo trực tiếp, với quy tắc ưu tiên Good Head đầu tiên.

### 4.7. Class cha trực tiếp không nhất thiết được chọn hết trước tổ tiên

```python
class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass
class E(C): pass
class F(D, E): pass
```

```mermaid
flowchart TD
    A --> B
    A --> C
    B --> D
    C --> D
    C --> E
    D --> F
    E --> F
```

```text
L(F) = [F] + merge(
    [D, B, C, A, O],
    [E, C, A, O],
    [D, E]
)
```

| Vòng | Ứng viên bị chặn | Chọn |
| --- | --- | --- |
| 1 | — | D |
| 2 | — | B |
| 3 | C xuất hiện trong Tail [E, C, A, O] | E |
| 4 | — | C |
| 5 | — | A |
| 6 | — | O |

```text
F → D → B → E → C → A → object
```

Dù E là class cha trực tiếp của F, B xuất hiện trước E. B là Good Head đầu tiên sau D. Ví dụ này cho thấy C3 khác thứ tự duyệt BFS.

### 4.8. MRO Conflict — Khi không tồn tại Good Head

```python
class A: pass
class B: pass

class X(A, B): pass
class Y(B, A): pass

try:
    class Z(X, Y): pass
except TypeError as exc:
    print(exc)
```

MRO của X và Y:

```text
L(X) = [X, A, B, O]
L(Y) = [Y, B, A, O]
```

Sau khi chọn X, Y, còn lại:

```text
S1 = [A, B, O]
S2 = [B, A, O]
```

- A bị Tail của S2 chặn.
- B bị Tail của S1 chặn.

```mermaid
flowchart LR
    A -->|"X yêu cầu A trước B"| B
    B -->|"Y yêu cầu B trước A"| A
```

Không tồn tại Good Head, Python phát sinh TypeError ngay khi định nghĩa class. Thay đổi thứ tự X và Y trong Z vẫn giữ mâu thuẫn giữa hai MRO cha.

### 4.9. Tự triển khai C3 Linearization

```python
def c3_merge(sequences):
    sequences = [list(seq) for seq in sequences]
    result = []

    while True:
        sequences = [seq for seq in sequences if seq]

        if not sequences:
            return result

        for seq in sequences:
            candidate = seq[0]

            blocked = any(
                any(candidate is item for item in other[1:])
                for other in sequences
            )

            if not blocked:
                break
        else:
            raise TypeError("Cannot create a consistent MRO")

        result.append(candidate)

        for seq in sequences:
            if seq[0] is candidate:
                seq.pop(0)


def c3_linearization(cls):
    if cls is object:
        return [object]

    bases = cls.__bases__
    parent_mros = [c3_linearization(base) for base in bases]

    return [cls] + c3_merge(parent_mros + [list(bases)])
```

Ví dụ kiểm tra với G ở mục 4.5:

```python
assert c3_linearization(G) == list(G.__mro__)
print([cls.__name__ for cls in c3_linearization(G)])
```

Phiên bản phục vụ học tập này chưa tối ưu hiệu năng và không mô phỏng metaclass tùy chỉnh mro().

### 4.10. Phân biệt MRO và thứ tự gọi phương thức

Với MRO của G:

```text
G → D → E → F → A → B → C → object
```

Giả sử chỉ G, E, A, C định nghĩa run() và phối hợp super() cho đến C:

```mermaid
sequenceDiagram
    participant G
    participant E
    participant A
    participant C

    G->>E: super().run()
    E->>A: super().run()
    A->>C: super().run()
    C-->>A: return
    A-->>E: return
    E-->>G: return
```

| Class | Có định nghĩa run()? | Thực thi |
| --- | --- | --- |
| G | Có | 1 |
| D | Không | — |
| E | Có | 2 |
| F | Không | — |
| A | Có | 3 |
| B | Không | — |
| C | Có | 4 |
| object | Không | — |

Nếu E.run() không gọi super().run(), chuỗi xử lý dừng tại E.

**MRO xác định thứ tự tra cứu. Chuỗi gọi phương thức phụ thuộc vào code thực tế, giá trị trả về và exception.**

### 4.11. Debug MRO

```python
def inspect_mro(cls, method_name=None):
    for index, base in enumerate(cls.__mro__):
        marker = (
            " <-- defined here"
            if method_name and method_name in base.__dict__
            else ""
        )
        print(f"{index}: {base.__name__}{marker}")
```

`inspect_mro(MyClass, "process")` cho biết các class trực tiếp định nghĩa process(). Đọc code từng phương thức để dự đoán luồng super().

---

## 5. Mixin Classes

### 5.1. Mixin là gì?

Mixin là class được thiết kế để cung cấp một chức năng cụ thể có thể tái sử dụng qua kế thừa. Python không có từ khóa Mixin riêng.

Mixin thường có trách nhiệm rõ ràng, hạn chế trạng thái, tuân theo hợp đồng của class sử dụng và được đặt tên với hậu tố Mixin.

| Mixin | Trách nhiệm |
| --- | --- |
| LoggingMixin | Ghi log |
| JsonMixin | Chuyển đổi JSON |
| ValidationMixin | Kiểm tra dữ liệu |
| CacheMixin | Cache dữ liệu |
| RetryMixin | Thử lại khi gặp lỗi |
| TimestampMixin | Quản lý thời gian |
| PermissionMixin | Kiểm tra quyền |
| AuditMixin | Theo dõi lịch sử thao tác |

### 5.2. Mixin độc lập — Bổ sung phương thức mới

```python
import json


class JsonMixin:
    def to_json(self):
        return json.dumps(
            self.to_dict(),
            ensure_ascii=False,
            indent=4,
        )


class LoggingMixin:
    def log(self, message):
        print(f"[{type(self).__name__}] {message}")


class User(JsonMixin, LoggingMixin):
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
        }


user = User("Quan", "quan@example.com")
user.log("User created")
print(user.to_json())
```

```text
[User] User created
{
    "name": "Quan",
    "email": "quan@example.com"
}
```

```mermaid
classDiagram
    JsonMixin <|-- User
    LoggingMixin <|-- User

    class JsonMixin {
        +to_json()
    }
    class LoggingMixin {
        +log(message)
    }
    class User {
        +name
        +email
        +to_dict()
    }
```

JsonMixin yêu cầu class sử dụng cung cấp to_dict(). Việc xác định trường trong to_dict() giúp kiểm soát dữ liệu được serialize.

### 5.3. Cooperative Mixin — Mở rộng cùng một phương thức

```python
from datetime import datetime, timezone


class BaseRepository:
    def save(self, data):
        print("Saving data")
        return data


class LoggingMixin:
    def save(self, data):
        print("[LOG] Start")
        result = super().save(data)
        print("[LOG] Success")
        return result


class ValidationMixin:
    def save(self, data):
        print("[VALIDATION] Checking data")

        if not data.get("name"):
            raise ValueError("Name is required")

        return super().save(data)


class TimestampMixin:
    def save(self, data):
        print("[TIMESTAMP] Adding timestamp")

        data = {
            **data,
            "updated_at": datetime.now(timezone.utc),
        }

        return super().save(data)


class UserRepository(
    LoggingMixin,
    ValidationMixin,
    TimestampMixin,
    BaseRepository,
):
    pass


repo = UserRepository()
result = repo.save({"name": "Quan"})
print(result)
```

Kết quả log:

```text
[LOG] Start
[VALIDATION] Checking data
[TIMESTAMP] Adding timestamp
Saving data
[LOG] Success
```

Kết quả trả về chứa name và updated_at (datetime UTC hiện tại).

MRO:

```text
UserRepository → LoggingMixin → ValidationMixin
→ TimestampMixin → BaseRepository → object
```

```mermaid
flowchart TD
    U["UserRepository.save()"] --> L[LoggingMixin]
    L --> V{ValidationMixin}
    V -->|Không hợp lệ| X["Raise ValueError"]
    V -->|Hợp lệ| T[TimestampMixin]
    T --> B["BaseRepository.save()"]
    B --> R["Return result"]
    R --> S["Logging: Success"]
```

### 5.4. Tái sử dụng bằng các tổ hợp Mixin khác nhau

```python
class ProductRepository(
    LoggingMixin, TimestampMixin, BaseRepository,
):
    pass


class CustomerRepository(ValidationMixin, BaseRepository):
    pass


class OrderRepository(
    LoggingMixin, ValidationMixin, TimestampMixin, BaseRepository,
):
    pass
```

| Repository | Logging | Validation | Timestamp | Save |
| --- | :---: | :---: | :---: | :---: |
| UserRepository | ✓ | ✓ | ✓ | ✓ |
| ProductRepository | ✓ | — | ✓ | ✓ |
| CustomerRepository | — | ✓ | — | ✓ |
| OrderRepository | ✓ | ✓ | ✓ | ✓ |

```mermaid
classDiagram
    LoggingMixin <|-- ProductRepository
    TimestampMixin <|-- ProductRepository
    BaseRepository <|-- ProductRepository
    ValidationMixin <|-- CustomerRepository
    BaseRepository <|-- CustomerRepository
    LoggingMixin <|-- OrderRepository
    ValidationMixin <|-- OrderRepository
    TimestampMixin <|-- OrderRepository
    BaseRepository <|-- OrderRepository
```

### 5.5. Thứ tự Mixin rất quan trọng

```python
class ServiceA(LoggingMixin, ValidationMixin, BaseRepository):
    pass


class ServiceB(ValidationMixin, LoggingMixin, BaseRepository):
    pass


class ServiceC(BaseRepository, LoggingMixin, ValidationMixin):
    pass
```

| Class | Hành vi |
| --- | --- |
| ServiceA | Ghi log trước, validate rồi lưu |
| ServiceB | Validate trước, ghi log rồi lưu |
| ServiceC | Lưu ngay do BaseRepository.save() kết thúc chuỗi |

Nếu dữ liệu không hợp lệ, ServiceA đã ghi log bắt đầu trước lỗi. ServiceB phát sinh lỗi trước khi đến LoggingMixin.

**Khuyến nghị:** Đặt các Mixin mở rộng hành vi trước Base Class cung cấp phương thức kết thúc chuỗi. Kiểm tra MRO và các ràng buộc phụ thuộc giữa Mixin.

---

## 6. Sử dụng __init__() trong Mixin

### 6.1. Constructor không tương thích

```python
class NameMixin:
    def __init__(self, name):
        self.name = name


class EmailMixin:
    def __init__(self, email):
        self.email = email


class User(NameMixin, EmailMixin):
    pass


# User(name="Quan", email="quan@example.com")
# TypeError: NameMixin.__init__() got an unexpected keyword argument 'email'
```

Nếu chỉ truyền name, EmailMixin.__init__() cũng không được gọi.

### 6.2. Cooperative Constructor — Keyword-only arguments và **kwargs

```python
class NameMixin:
    def __init__(self, *, name, **kwargs):
        print("NameMixin initialized")
        self.name = name
        super().__init__(**kwargs)


class EmailMixin:
    def __init__(self, *, email, **kwargs):
        print("EmailMixin initialized")
        self.email = email
        super().__init__(**kwargs)


class AgeMixin:
    def __init__(self, *, age, **kwargs):
        print("AgeMixin initialized")
        self.age = age
        super().__init__(**kwargs)


class User(NameMixin, EmailMixin, AgeMixin):
    pass


user = User(name="Quan", email="quan@example.com", age=30)
print(vars(user))
```

Kết quả:

```text
NameMixin initialized
EmailMixin initialized
AgeMixin initialized
{'name': 'Quan', 'email': 'quan@example.com', 'age': 30}
```

| Class | Tham số nhận | Xử lý | Chuyển tiếp |
| --- | --- | --- | --- |
| NameMixin | name, email, age | name | email, age |
| EmailMixin | email, age | email | age |
| AgeMixin | age | age | {} |
| object | {} | Không cần tham số | Kết thúc |

```mermaid
flowchart TD
    U["User(name, email, age)"] --> N["NameMixin: nhận name"]
    N -->|"email, age"| E["EmailMixin: nhận email"]
    E -->|"age"| A["AgeMixin: nhận age"]
    A -->|"kwargs rỗng"| O["object.__init__()"]
```

Dấu `*` yêu cầu truyền tham số theo tên. Mỗi Mixin xử lý tham số của mình rồi chuyển tiếp phần còn lại. Khi đến object.__init__(), các tham số bổ sung cần được xử lý hết. Nếu tham số bị viết sai tên hoặc không được tiếp nhận, Python có thể báo lỗi ở cuối chuỗi.

---

## 7. Bài tập tổng hợp — OrderService

### 7.1. Yêu cầu và thiết kế

Xây dựng service xử lý đơn hàng có khả năng:

- Kiểm tra dữ liệu đơn hàng.
- Ghi log quá trình xử lý.
- Áp dụng giảm giá.
- Tính tổng tiền.
- Tái sử dụng từng chức năng cho service khác.

```mermaid
classDiagram
    BaseOrderService <|-- OrderService
    LoggingMixin <|-- OrderService
    ValidationMixin <|-- OrderService
    DiscountMixin <|-- OrderService

    class BaseOrderService {
        +process(order)
    }
    class LoggingMixin {
        +process(order)
    }
    class ValidationMixin {
        +process(order)
    }
    class DiscountMixin {
        +discount_rate
        +process(order)
    }
```

### 7.2. Code hoàn chỉnh

Ví dụ sử dụng số tiền nguyên theo đơn vị VNĐ và tỷ lệ giảm giá phần trăm nguyên.

```python
class BaseOrderService:
    def process(self, order):
        print("[BASE] Calculating total")

        subtotal = order["price"] * order["quantity"]
        discount = order.get("discount", 0)

        return {
            **order,
            "subtotal": subtotal,
            "total": subtotal - discount,
        }


class LoggingMixin:
    def process(self, order):
        print("[LOG] Start processing")

        try:
            result = super().process(order)
        except Exception as exc:
            print(f"[LOG] Failed: {exc}")
            raise

        print("[LOG] Processing completed")
        return result


class ValidationMixin:
    def process(self, order):
        print("[VALIDATION] Checking order")

        if order.get("price", 0) <= 0:
            raise ValueError("Invalid price")

        if order.get("quantity", 0) <= 0:
            raise ValueError("Invalid quantity")

        return super().process(order)


class DiscountMixin:
    def __init__(self, *, discount_rate=0, **kwargs):
        if not 0 <= discount_rate <= 100:
            raise ValueError("Invalid discount rate")

        self.discount_rate = discount_rate
        super().__init__(**kwargs)

    def process(self, order):
        print("[DISCOUNT] Applying discount")

        subtotal = order["price"] * order["quantity"]
        discount = subtotal * self.discount_rate // 100

        order = {**order, "discount": discount}
        return super().process(order)


class OrderService(
    LoggingMixin,
    ValidationMixin,
    DiscountMixin,
    BaseOrderService,
):
    pass
```

### 7.3. Sử dụng

```python
service = OrderService(discount_rate=10)

order = {
    "product": "Keyboard",
    "price": 1000000,
    "quantity": 2,
}

result = service.process(order)
print(result)
```

Kết quả:

```text
[LOG] Start processing
[VALIDATION] Checking order
[DISCOUNT] Applying discount
[BASE] Calculating total
[LOG] Processing completed
```

```python
{
    "product": "Keyboard",
    "price": 1000000,
    "quantity": 2,
    "discount": 200000,
    "subtotal": 2000000,
    "total": 1800000,
}
```

```mermaid
sequenceDiagram
    participant L as LoggingMixin
    participant V as ValidationMixin
    participant D as DiscountMixin
    participant B as BaseOrderService

    Note over L: Start processing
    L->>V: super().process(order)
    Note over V: Validate price and quantity
    V->>D: super().process(order)
    Note over D: Apply 10% discount
    D->>B: super().process(order)
    Note over B: Calculate total
    B-->>D: result
    D-->>V: result
    V-->>L: result
    Note over L: Processing completed
```

### 7.4. Phân tích MRO

```python
print([cls.__name__ for cls in OrderService.mro()])
```

```text
['OrderService', 'LoggingMixin', 'ValidationMixin',
 'DiscountMixin', 'BaseOrderService', 'object']
```

| Class | Định nghĩa __init__()? | Định nghĩa process()? |
| --- | :---: | :---: |
| OrderService | — | — |
| LoggingMixin | — | ✓ |
| ValidationMixin | — | ✓ |
| DiscountMixin | ✓ | ✓ |
| BaseOrderService | — | ✓ |
| object | ✓ | — |

Khi khởi tạo object:

```text
DiscountMixin.__init__()
object.__init__()
```

Khi gọi process():

```text
LoggingMixin.process()
ValidationMixin.process()
DiscountMixin.process()
BaseOrderService.process()
```

### 7.5. Kiểm tra dữ liệu không hợp lệ

```python
try:
    service.process({
        "product": "Keyboard",
        "price": 1000000,
        "quantity": -1,
    })
except ValueError:
    pass
```

Kết quả log:

```text
[LOG] Start processing
[VALIDATION] Checking order
[LOG] Failed: Invalid quantity
```

Exception được LoggingMixin ghi nhận rồi raise lại. DiscountMixin và BaseOrderService không được gọi.

```mermaid
flowchart TD
    L["LoggingMixin: Start"] --> V{"Dữ liệu hợp lệ?"}
    V -->|Không| E["Raise ValueError"]
    E --> F["LoggingMixin: Failed"]
    F --> R["Raise lại exception"]
    V -->|Có| D[DiscountMixin]
    D --> B[BaseOrderService]
    B --> S["LoggingMixin: Completed"]
```

### 7.6. Tái sử dụng chức năng

```python
class RegularOrderService(
    LoggingMixin, ValidationMixin, BaseOrderService,
):
    pass


class PromotionOrderService(
    LoggingMixin, ValidationMixin, DiscountMixin, BaseOrderService,
):
    pass
```

| Service | Validation | Logging | DiscountMixin |
| --- | :---: | :---: | :---: |
| RegularOrderService | ✓ | ✓ | — |
| PromotionOrderService | ✓ | ✓ | ✓ |

Lưu ý: ví dụ tập trung vào cơ chế kế thừa. Hệ thống thực tế cần kiểm tra kiểu dữ liệu, phạm vi giá trị, kiểm soát trường discount do bên gọi cung cấp và xác định quy tắc làm tròn tiền.

---

## 8. Sai lầm thường gặp và cách lựa chọn giải pháp

| Sai lầm | Hậu quả | Cách khắc phục |
| --- | --- | --- |
| Dùng kế thừa chỉ để tái sử dụng code | Quan hệ class thiếu hợp lý | Xem xét Composition hoặc Mixin |
| Cho rằng super() luôn gọi class cha trực tiếp | Dự đoán sai luồng xử lý | Kiểm tra MRO |
| Quên gọi super() | Chuỗi xử lý bị ngắt | Gọi super() trong cooperative methods |
| Quên return giá trị từ super() | Mất giá trị trả về | Bảo toàn kết quả |
| Gọi trực tiếp class cha | Có thể gọi trùng hoặc bỏ qua Mixin | Sử dụng super() nhất quán |
| Base Class kết thúc chuỗi đứng trước Mixin | Mixin có thể không được thực thi | Kiểm tra thứ tự kế thừa |
| Constructor không tương thích | TypeError | Keyword-only arguments và **kwargs |
| Mutable class attribute ngoài ý muốn | Các instance chia sẻ trạng thái | Khởi tạo trạng thái riêng trong __init__ |
| Mixin có quá nhiều trách nhiệm | Khó tái sử dụng | Tách nhỏ theo chức năng |
| Nhiều Mixin sửa cùng một thuộc tính | Ghi đè trạng thái | Xác định rõ trách nhiệm quản lý dữ liệu |
| Thiếu phương thức kết thúc chuỗi | AttributeError từ super() | Cung cấp class kết thúc phù hợp |
| Quá nhiều tầng kế thừa | Khó debug, bảo trì | Cân nhắc Composition |

### Chọn Inheritance, Mixin, Composition hoặc Decorator

| Kỹ thuật | Khi phù hợp |
| --- | --- |
| Inheritance | Có quan hệ is-a và hợp đồng hành vi rõ ràng |
| Mixin | Nhiều class cần khả năng chung gắn với instance hoặc chuỗi kế thừa |
| Composition | Cần quản lý dependency, trạng thái, cấu hình hoặc thay đổi thành phần linh hoạt |
| Decorator | Cần bao bọc hành vi của hàm hoặc phương thức |

```mermaid
flowchart TD
    S["Cần tái sử dụng hoặc bổ sung hành vi"] --> I{"Có quan hệ is-a và hợp đồng phù hợp?"}
    I -->|Có| H[Inheritance]
    I -->|Không| C{"Cần kết hợp thành phần có trạng thái hoặc dependency?"}
    C -->|Có| P[Composition]
    C -->|Không| F{"Hành vi bổ trợ gắn với class?"}
    F -->|Có| M[Mixin]
    F -->|Không| D["Hàm tiện ích hoặc Decorator"]
```

Các kỹ thuật có thể kết hợp với nhau tùy thiết kế hệ thống.

---

## 9. Bài tập tự kiểm tra kiến thức

### Bài 1 — Dự đoán kết quả super()

```python
class A:
    def run(self):
        print("A")


class B(A):
    def run(self):
        print("B1")
        super().run()
        print("B2")


class C(A):
    def run(self):
        print("C1")
        super().run()
        print("C2")


class D(C, B):
    pass


D().run()
```

Câu hỏi:

1. MRO của D là gì?
2. Thứ tự in ra màn hình?
3. Điều gì thay đổi nếu đổi thành D(B, C)?

<details>
<summary>Đáp án bài 1</summary>

MRO:

```text
D → C → B → A → object
```

Kết quả:

```text
C1
B1
A
B2
C2
```

Nếu đổi thành D(B, C), MRO là D → B → C → A → object và kết quả:

```text
B1
C1
A
C2
B2
```

</details>

### Bài 2 — Tính C3 Linearization

```python
class A: pass
class B(A): pass
class C(A): pass
class D(B): pass
class E(B, C): pass
class F(C): pass
class G(D, E, F): pass
```

```mermaid
flowchart TD
    A --> B
    A --> C
    B --> D
    B --> E
    C --> E
    C --> F
    D --> G
    E --> G
    F --> G
```

Hãy tự tính MRO của G.

<details>
<summary>Đáp án bài 2</summary>

```text
L(D) = [D, B, A, O]
L(E) = [E, B, C, A, O]
L(F) = [F, C, A, O]

L(G) = [G] + merge(
    [D, B, A, O],
    [E, B, C, A, O],
    [F, C, A, O],
    [D, E, F]
)
```

| Vòng | Ứng viên bị chặn | Chọn |
| --- | --- | --- |
| 1 | — | D |
| 2 | B | E |
| 3 | — | B |
| 4 | A, C | F |
| 5 | A | C |
| 6 | — | A |
| 7 | — | O |

```text
G → D → E → B → F → C → A → object
```

B được chọn trước F dù F là class cha trực tiếp của G.

</details>

### Bài 3 — Thiết kế DocumentService bằng Mixin

Xây dựng:

- BaseDocumentService cung cấp save().
- LoggingMixin ghi log trước và sau khi lưu.
- ValidationMixin kiểm tra title không rỗng.
- TimestampMixin bổ sung thời gian lưu.
- PermissionMixin kiểm tra quyền ghi dữ liệu.

| Class | Logging | Validation | Timestamp | Permission |
| --- | :---: | :---: | :---: | :---: |
| PublicDocument | ✓ | ✓ | ✓ | — |
| PrivateDocument | ✓ | ✓ | ✓ | ✓ |
| DraftDocument | ✓ | — | ✓ | — |

Yêu cầu sử dụng super() để các Mixin phối hợp, dự đoán MRO trước khi chạy và kiểm tra trường hợp thiếu quyền lưu.

<details>
<summary>Đáp án gợi ý bài 3</summary>

```python
from datetime import datetime, timezone


class BaseDocumentService:
    def save(self, data):
        return data


class LoggingMixin:
    def save(self, data):
        print("[LOG] Start")
        result = super().save(data)
        print("[LOG] Success")
        return result


class ValidationMixin:
    def save(self, data):
        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title is required")
        return super().save(data)


class TimestampMixin:
    def save(self, data):
        return super().save({
            **data,
            "saved_at": datetime.now(timezone.utc),
        })


class PermissionMixin:
    def __init__(self, *, can_write=False, **kwargs):
        self.can_write = can_write
        super().__init__(**kwargs)

    def save(self, data):
        if not self.can_write:
            raise PermissionError("Write access denied")
        return super().save(data)


class PublicDocument(
    LoggingMixin, ValidationMixin, TimestampMixin, BaseDocumentService
):
    pass


class PrivateDocument(
    LoggingMixin, PermissionMixin, ValidationMixin,
    TimestampMixin, BaseDocumentService
):
    pass


class DraftDocument(LoggingMixin, TimestampMixin, BaseDocumentService):
    pass


assert PublicDocument().save({"title": "Week 3"})["title"] == "Week 3"
assert "saved_at" in DraftDocument().save({})
assert "saved_at" in PrivateDocument(can_write=True).save({"title": "Private"})

try:
    PrivateDocument().save({"title": "Private"})
except PermissionError:
    print("Write access denied")
```

MRO của PrivateDocument:

```text
PrivateDocument → LoggingMixin → PermissionMixin
→ ValidationMixin → TimestampMixin → BaseDocumentService → object
```

Ví dụ trên mô phỏng quyền bằng biến Boolean.

</details>

### Bài 4 — Phát hiện xung đột MRO

```python
class A: pass
class B: pass
class C: pass

class X(A, B): pass
class Y(B, C): pass
class Z(C, A): pass

# class Final(X, Y, Z): pass
```

Liệu Python có tạo được class Final không?

<details>
<summary>Đáp án bài 4</summary>

Không. Sau khi chọn X, Y, Z, còn ba danh sách:

```text
[A, B, O]
[B, C, O]
[C, A, O]
```

A, B và C đều xuất hiện trong Tail của một danh sách khác, tạo ra chu trình A → B → C → A. Không có Good Head nên Python phát sinh TypeError.

```mermaid
flowchart LR
    A --> B
    B --> C
    C --> A
```

</details>

---

## 10. Tổng kết, cheat sheet và checklist

### 10.1. Bảng ghi nhớ

| Khái niệm | Bản chất |
| --- | --- |
| Inheritance | Xây dựng class mới dựa trên class đã có |
| Is-a | Quan hệ kiểu con và kiểu cha |
| Has-a | Quan hệ sở hữu thành phần |
| Polymorphism | Cùng giao diện, nhiều cách thực thi |
| Override | Định nghĩa lại hành vi kế thừa |
| super() | Proxy tra cứu theo MRO từ sau class chỉ định |
| MRO | Thứ tự phân giải phương thức |
| C3 Linearization | Thuật toán xác định MRO mặc định |
| Mixin | Class cung cấp chức năng bổ trợ tái sử dụng |
| Cooperative Inheritance | Các class phối hợp thông qua super() |
| Composition | Kết hợp chức năng thông qua các object thành phần |

### 10.2. Quy trình tính MRO bằng tay

```text
L(object) = [object]

L(X) = [X] + merge(
    L(A), L(B), L(C),
    [A, B, C]
)
```

1. Vẽ sơ đồ kế thừa, giữ thứ tự khai báo class cha trực tiếp.
2. Tính MRO từ class cơ sở lên class con.
3. Viết công thức merge với danh sách class cha trực tiếp ở cuối.
4. Chọn Good Head đầu tiên từ trái sang phải.
5. Xóa khỏi mọi Head tương ứng và lặp lại từ đầu.
6. Nếu không có Good Head mà vẫn còn danh sách, MRO không nhất quán.
7. Kiểm chứng bằng `MyClass.__mro__` hoặc `MyClass.mro()`.

### 10.3. Best practices cho Mixin

- Mỗi Mixin có một trách nhiệm rõ ràng.
- Dùng hậu tố Mixin để thể hiện mục đích thiết kế.
- Xác định hợp đồng phương thức hoặc thuộc tính cần cung cấp.
- Sử dụng super() nhất quán trong chuỗi phối hợp.
- Thống nhất chữ ký phương thức và chuyển tiếp tham số.
- Bảo toàn kết quả trả về khi mở rộng hành vi.
- Tránh mutable class attributes khi cần trạng thái riêng theo instance.
- Kiểm tra MRO khi thay đổi thứ tự kế thừa.
- Cân nhắc Composition đối với dependency và trạng thái phức tạp.

### 10.4. Checklist đánh giá mức độ thành thạo

- [ ] Phân biệt được is-a, has-a và can-do.
- [ ] Hiểu sự khác nhau giữa isinstance(), issubclass() và type().
- [ ] Biết override và mở rộng phương thức bằng super().
- [ ] Giải thích được vì sao super() có thể tìm phương thức của class cùng cấp.
- [ ] Tự tính được MRO bằng C3 Linearization.
- [ ] Giải thích được Good Head, Head và Tail.
- [ ] Phát hiện được trường hợp MRO Conflict.
- [ ] Dự đoán được thứ tự thực thi trước và sau super().
- [ ] Thiết kế được Mixin độc lập và Cooperative Mixin.
- [ ] Phối hợp nhiều constructor bằng keyword-only arguments và **kwargs.
- [ ] Biết lựa chọn giữa Inheritance, Mixin và Composition.

### 10.5. Ba ý cốt lõi

1. **Is-a** giúp quyết định có nên sử dụng kế thừa.
2. **C3 Linearization và MRO** xác định thứ tự tìm kiếm phương thức, còn **super()** chuyển tiếp việc xử lý theo thứ tự đó.
3. **Mixin** giúp phân tách chức năng thành những thành phần nhỏ có thể tái sử dụng và kết hợp linh hoạt.

---

Ghi chú: Mở file bằng trình xem Markdown hỗ trợ Mermaid để render các sơ đồ. Các ví dụ Python sử dụng Python 3 và chủ yếu là các ví dụ minh họa độc lập theo từng mục.

