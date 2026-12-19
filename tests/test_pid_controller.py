import unittest
from firmware.pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_pid_output(self):
        pid = PIDController(kp=2.0, ki=0.5, kd=1.0)

        output = pid.update(
            setpoint=10,
            measurement=8,
            dt=1
        )

        self.assertAlmostEqual(output, 7.0)

    def test_zero_dt_raises_value_error(self):
        pid = PIDController(kp=1.0, ki=0.1, kd=0.01)

        with self.assertRaises(ValueError):
            pid.update(setpoint=10, measurement=8, dt=0)

    def test_integral_anti_windup(self):
        pid = PIDController(
            kp=1.0,
            ki=1.0,
            kd=0.0,
            integral_limit=5.0
        )

        pid.update(setpoint=10, measurement=0, dt=1)

        self.assertEqual(pid.integral, 5.0)


if __name__ == "__main__":
    unittest.main()