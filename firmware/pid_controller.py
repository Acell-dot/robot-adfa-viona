class PIDController:
    def __init__(self, kp, ki):
        self.kp = kp
        self.ki = ki

        self.integral = 0.0

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = setpoint - measurement

        # Proportional term
        p_term = self.kp * error

        # Integral term
        self.integral += error * dt
        i_term = self.ki * self.integral

        output = p_term + i_term

        return output