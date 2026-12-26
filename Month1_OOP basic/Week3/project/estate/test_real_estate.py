"""Kiểm tra trạng thái giao dịch khi thay đổi thứ tự hoặc số lượng mixin."""

import unittest

if __package__:
    from . import real_estate as estate
else:
    import real_estate as estate


class PropertyTests(unittest.TestCase):
    def test_status_follows_mro(self) -> None:
        class SaleFirst(estate.SaleMixin, estate.RentalMixin, estate.Property):
            pass

        for item in (
            estate.House("N01", "Nguyễn Du", 120, floors=3),
            estate.Apartment("CH01", "An Bình", 68.5, floor=8),
            SaleFirst("N02", "Trần Phú", 80),
        ):
            with self.subTest(model=type(item).__name__):
                registry = estate.PropertyRegistry()
                registry.add(item)
                self.assertEqual(item.status, "Còn trống")
                self.assertEqual(registry.available(), [item])

                lease = item.rent("Lan", 12_000_000, 6)
                self.assertEqual(lease.total_rent, 72_000_000)
                self.assertEqual(item.status, "Đang cho thuê")
                self.assertEqual(registry.available(), [])
                with self.assertRaisesRegex(ValueError, "Đang cho thuê"):
                    item.sell("Minh", 2_500_000_000)
                self.assertIs(item.transaction, lease)

                item.end_lease()
                self.assertEqual(item.status, "Còn trống")
                self.assertEqual(registry.available(), [item])

                sale = item.sell("Minh", 2_500_000_000)
                self.assertEqual(item.status, "Đã bán")
                self.assertEqual(registry.available(), [])
                with self.assertRaisesRegex(ValueError, "Đã bán"):
                    item.rent("Lan", 12_000_000, 6)
                with self.assertRaises(ValueError):
                    item.end_lease()
                self.assertIs(item.transaction, sale)

    def test_each_mixin_can_delegate_directly_to_property(self) -> None:
        class RentalOnly(estate.RentalMixin, estate.Property):
            pass

        class SaleOnly(estate.SaleMixin, estate.Property):
            pass

        rental = RentalOnly("N01", "Nguyễn Du", 120)
        sale = SaleOnly("CH01", "An Bình", 68.5)
        self.assertEqual(rental.status, "Còn trống")
        self.assertEqual(sale.status, "Còn trống")
        rental.rent("Lan", 12_000_000, 6)
        sale.sell("Minh", 2_500_000_000)
        self.assertEqual(rental.status, "Đang cho thuê")
        self.assertEqual(sale.status, "Đã bán")


if __name__ == "__main__":
    unittest.main()
