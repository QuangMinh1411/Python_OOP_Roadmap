"""Bài 1: Xử lý các exporter đồng nhất nhờ Duck Typing.

Tham chiếu Ch3_when_objects_are_alike.md, mục 2.5 và 7.1.
Ví dụ mô phỏng việc xuất bằng print(), chưa tạo tệp PDF/CSV/JSON.
"""


class PdfExporter:
    def export(self, data: object) -> None:
        print(f"PDF: {data}")


class CsvExporter:
    def export(self, data: object) -> None:
        print(f"CSV: {data}")


class JsonExporter:
    def export(self, data: object) -> None:
        print(f"JSON: {data}")


def export_all(exporters, data: object) -> None:
    """Gọi export(data) trên từng đối tượng theo thứ tự được truyền vào.

    Chỉ cần đối tượng có phương thức export(data) phù hợp; không cần
    kế thừa chung lớp cha hay kiểm tra kiểu bằng isinstance().
    """
    for exporter in exporters:
        exporter.export(data)


def main() -> None:
    data = [{"name": "An", "score": 9}, {"name": "Binh", "score": 8}]
    exporters = [PdfExporter(), CsvExporter(), JsonExporter()]
    export_all(exporters, data)


if __name__ == "__main__":
    main()
