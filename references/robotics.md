# Dictum Robotics Reference

## Servo

```dictum
keep Servo as servo handle
call dictum_servo_init with 9 and 50 and Servo   # pin, freq_hz, handle
call dictum_servo_set_angle with Servo and 90
call dictum_task_sleep with 1000
call dictum_servo_detach with Servo
```

## PID Control Loop

```dictum
keep Pid as pid handle
call dictum_pid_init with 2.0 and 0.5 and 0.1 and Pid   # Kp, Ki, Kd
call dictum_pid_set_limits with Pid and 0.0 and 180.0

keep Target as fractional number with value 90.0
keep Dt as fractional number with value 0.01

repeat 1000 times using Tick:
    keep Actual as fractional number   # read from encoder
    keep Output as fractional number
    call dictum_pid_step with Pid and Target and Actual and Dt giving Output
    call dictum_servo_set_angle with Joint and Output
    call dictum_task_sleep with 10
end repeat
call dictum_pid_free with Pid
```

## Encoder

```dictum
keep Enc as encoder handle
call dictum_encoder_init with 10 and 11 and Enc   # pin_a, pin_b
keep Pos as whole number
call dictum_encoder_count with Enc giving Pos
call dictum_encoder_free with Enc
```

## Kinematics Helpers

```dictum
keep Clamped as fractional number
call dictum_kin_clamp with Value and 0.0 and 180.0 giving Clamped

keep Mapped as fractional number
call dictum_kin_map with Counts and 0.0 and 4096.0 and 0.0 and 180.0 giving Mapped
```

## Multi-Axis Pattern

```dictum
shape Joint holds:
    Servo as servo handle
    Encoder as encoder handle
    Pid as pid handle
    Target as fractional number
end shape

action update_joint takes J as ref Joint, Dt as fractional number produces nothing:
    keep Counts as whole number
    call dictum_encoder_count with J.Encoder giving Counts
    keep Actual as fractional number
    call dictum_kin_map with Counts and 0.0 and 4096.0 and 0.0 and 180.0 giving Actual
    keep Output as fractional number
    call dictum_pid_step with J.Pid and J.Target and Actual and Dt giving Output
    call dictum_servo_set_angle with J.Servo and Output
end action
```
