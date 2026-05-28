#!/usr/bin/env python3
"""
dictum-snippet — generate starter scaffold for common Dictum program types.

Usage:
  python scripts/snippet.py <kind>

Kinds: hello, http, json, file, tcp, tls, llm, speech, diffusion,
       gpio, i2c, servo, robot, wifi, sensor, thread

Output: Dictum source code (print to stdout, ready to save as .dict)
"""
import sys

SNIPPETS = {
'hello': '''program Hello:
    keep Name as text with value "World"
    print the text "Hello, " and Name and newline
end program''',

'http': '''program HttpClient:
    use Http
    use Json

    keep Url as text with value "https://httpbin.org/json"
    keep Response as text with value ""

    attempt
        call Http.get with Url giving Response
    on failure with Err
        print the text "Request failed: " and Err and newline
        produce success with nothing
    end attempt

    keep Data as whole number
    call Json.parse with Response giving Data
    keep Title as text with value ""
    call Json.get_string with Data and "slideshow" giving Title
    print the text Title and newline
    call Json.destroy with Data
end program''',

'json': '''program JsonDemo:
    use Json

    keep Raw as text with value "{\\"name\\":\\"Alice\\",\\"age\\":30,\\"active\\":true}"
    keep Data as whole number
    call Json.parse with Raw giving Data

    keep Name as text with value ""
    keep Age as whole number with value 0
    keep Active as truth value with value false

    call Json.get_string with Data and "name" giving Name
    call Json.get_int with Data and "age" giving Age
    call Json.get_bool with Data and "active" giving Active

    print the text "Name: " and Name and newline
    print the text "Age: " and Age and newline

    keep Out as text with value ""
    call Json.stringify with Data giving Out
    print the text Out and newline
    call Json.destroy with Data
end program''',

'file': '''program FileDemo:
    use File

    keep Path as text with value "output.txt"
    keep Ok as truth value with value false

    call File.write with Path and "Hello from Dictum!\\n" giving Ok
    if Ok is equal to true then:
        print the text "Written successfully" and newline
    end if

    keep Content as text with value ""
    call File.read with Path giving Content
    print the text Content and newline

    keep Exists as truth value with value false
    call File.exists with Path giving Exists
    print the text "Exists: " and Exists and newline
end program''',

'tcp': '''program TcpClient:
    use Net

    keep Host as text with value "example.com"
    keep Port as whole number with value 80
    keep Sock as whole number with value 0

    attempt
        call Net.connect with Host and Port giving Sock
    on failure with Err
        print the text "Connect failed: " and Err and newline
        produce success with nothing
    end attempt

    call Net.send with Sock and "GET / HTTP/1.0\\r\\nHost: example.com\\r\\n\\r\\n"

    keep Data as text with value ""
    call Net.receive with Sock giving Data
    print the text Data and newline
    call Net.close with Sock
end program''',

'llm': '''program LlmDemo:
    keep Cfg as llm config
    put "cpu" into Cfg.backend
    put 2048 into Cfg.context_size
    put 4 into Cfg.threads

    keep Model as llm handle
    attempt
        call dictum_llm_load with "model.gguf" and Cfg and Model
    on failure with Err
        print the text "Load failed: " and Err and newline
        produce success with nothing
    end attempt

    keep Reply as text with value ""
    call dictum_llm_chat with Model and "user" and "Hello!" giving Reply
    print the text Reply and newline

    call dictum_llm_kv_clear with Model
    call dictum_llm_unload with Model
end program''',

'gpio': '''program BlinkDemo:
    keep Cfg as pin config
    put 2 into Cfg.number
    put "output" into Cfg.mode

    keep Led as pin handle
    call dictum_pin_setup with Cfg and Led

    repeat 10 times using I:
        call dictum_pin_write with Led and true
        call dictum_task_sleep with 500
        call dictum_pin_write with Led and false
        call dictum_task_sleep with 500
    end repeat

    call dictum_pin_release with Led
end program''',

'servo': '''program ServoDemo:
    keep Arm as servo handle
    call dictum_servo_init with 9 and 50 and Arm

    call dictum_servo_set_angle with Arm and 0
    call dictum_task_sleep with 500
    call dictum_servo_set_angle with Arm and 90
    call dictum_task_sleep with 500
    call dictum_servo_set_angle with Arm and 180
    call dictum_task_sleep with 500

    call dictum_servo_detach with Arm
end program''',

'robot': '''program RobotArm:
    shape Joint holds:
        Servo as servo handle
        Target as fractional number
    end shape

    keep Base as Joint
    call dictum_servo_init with 9 and 50 and Base.Servo
    put 90.0 into Base.Target

    keep Shoulder as Joint
    call dictum_servo_init with 12 and 50 and Shoulder.Servo
    put 45.0 into Shoulder.Target

    call dictum_servo_set_angle with Base.Servo and Base.Target
    call dictum_servo_set_angle with Shoulder.Servo and Shoulder.Target
    call dictum_task_sleep with 2000

    call dictum_servo_detach with Base.Servo
    call dictum_servo_detach with Shoulder.Servo
end program''',

'wifi': '''program WifiDemo:
    keep WifiCfg as wifi config
    put "MyNetwork" into WifiCfg.ssid
    put "MyPassword" into WifiCfg.password
    put "station" into WifiCfg.mode

    attempt
        call dictum_wifi_connect with WifiCfg
    on failure with Err
        print the text "WiFi failed: " and Err and newline
        produce success with nothing
    end attempt

    use Http
    keep Response as text with value ""
    attempt
        call Http.get with "https://api.example.com" giving Response
    on failure with Err
        print the text "HTTP failed: " and Err and newline
    end attempt
    print the text Response and newline

    call dictum_wifi_disconnect
end program''',

'sensor': '''program SensorNode:
    keep BusCfg as i2c config
    put 21 into BusCfg.sda_pin
    put 22 into BusCfg.scl_pin
    put 400000 into BusCfg.speed
    put 118 into BusCfg.address

    keep Bus as i2c handle
    call dictum_i2c_init with BusCfg and Bus
    call dictum_sensor_calibrate with "temperature" and 0

    repeat 100 times using Cycle:
        keep Reading as sensor reading
        call dictum_sensor_read with "temperature" and Bus giving Reading

        if Reading.valid is equal to true then:
            print the text "Temp: " and Reading.value and "C" and newline
        end if

        call dictum_task_sleep with 5000
    end repeat

    call dictum_i2c_close with Bus
end program''',

'thread': '''program ThreadDemo:
    action worker produces nothing:
        repeat 5 times using I:
            print the text "Worker tick " and I and newline
            call dictum_task_sleep with 200
        end repeat
        produce success with nothing
    end action

    keep T as thread handle
    call dictum_thread_start with worker giving T
    call dictum_task_sleep with 1500
    call dictum_thread_join with T
    print the text "Done" and newline
end program''',
}

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print('Available snippets:', ', '.join(sorted(SNIPPETS)))
        return 0
    kind = sys.argv[1].lower()
    if kind not in SNIPPETS:
        sys.stderr.write(f'Unknown snippet: {kind!r}. Available: {", ".join(sorted(SNIPPETS))}\n')
        return 1
    print(SNIPPETS[kind])
    return 0

if __name__ == '__main__':
    sys.exit(main())
