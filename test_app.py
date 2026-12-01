import unittest
from app import app, calculate_shipping_cost, COST_PER_TON


class TestShippingApp(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_valid_weights(self):
        self.assertEqual(calculate_shipping_cost(1), 1500.0)
        self.assertEqual(calculate_shipping_cost(2.5), 3750.0)
        self.assertEqual(calculate_shipping_cost(10), 15000.0)
        self.assertEqual(calculate_shipping_cost("3"), 4500.0)

    def test_boundary_min_positive_weight(self):
        self.assertEqual(calculate_shipping_cost(0.01), round(0.01 * COST_PER_TON, 2))

    def test_custom_tariff(self):
        self.assertEqual(calculate_shipping_cost(4, cost_per_ton=2000), 8000.0)

    def test_invalid_weights_raise_exception(self):
        with self.assertRaises(ValueError):
            calculate_shipping_cost(0)
        with self.assertRaises(ValueError):
            calculate_shipping_cost(-5)
        with self.assertRaises(ValueError):
            calculate_shipping_cost("abc")
        with self.assertRaises(ValueError):
            calculate_shipping_cost(None)
        with self.assertRaises(ValueError):
            calculate_shipping_cost(True)

    def test_invalid_tariff_raises_exception(self):
        with self.assertRaises(ValueError):
            calculate_shipping_cost(5, cost_per_ton=0)
        with self.assertRaises(ValueError):
            calculate_shipping_cost(5, cost_per_ton=-100)

    @unittest.expectedFailure
    def test_expected_failure_wrong_result(self):
        self.assertEqual(calculate_shipping_cost(2), 9999.0)

    def test_web_api_positive(self):
        response = self.client.get("/api/calculate?weight=2")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["total_cost"], 3000.0)

    def test_web_api_negative(self):
        response = self.client.get("/api/calculate?weight=-2")
        self.assertEqual(response.status_code, 400)

    def tearDown(self):
        pass


if __name__ == "__main__":
    unittest.main()