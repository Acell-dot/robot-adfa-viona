# PID Controller

## Description

This project implements a basic PID (Proportional-Integral-Derivative)
controller using Python.

The controller calculates an output based on the difference between
the desired value (setpoint) and the measured value.

## PID Formula

The PID controller uses the following formula:

u(t) = Kp * e(t) + Ki * integral(e(t)) + Kd * de(t)/dt

Where:
- Kp: Proportional gain
- Ki: Integral gain
- Kd: Derivative gain
- e(t): Error between setpoint and measurement
- dt: Time interval

## Usage

Create a PID controller:

```python
from firmware.pid_controller import PIDController

pid = PIDController(
    kp=2.0,
    ki=0.5,
    kd=1.0
)

#Calculate the controller

output = pid.update(
    setpoint=10,
    measurement=8,
    dt=1
)

print(output)