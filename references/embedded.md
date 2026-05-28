# Dictum Embedded / IoT Reference

Always use `--backend c` for microcontrollers.

## GPIO Blink (ESP32)

```dictum
program Blink:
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
end program
```

## I2C Sensor Read

```dictum
keep BusCfg as i2c config
put 21 into BusCfg.sda_pin
put 22 into BusCfg.scl_pin
put 400000 into BusCfg.speed
put 118 into BusCfg.address     # 0x76 = BME280

keep Bus as i2c handle
call dictum_i2c_init with BusCfg and Bus

keep Reading as sensor reading
call dictum_sensor_read with "temperature" and Bus giving Reading
if Reading.valid is equal to true then:
    print the text "Temp: " and Reading.value and "C" and newline
end if
call dictum_i2c_close with Bus
```

## WiFi + HTTP (ESP32)

```dictum
keep WifiCfg as wifi config
put "SSID" into WifiCfg.ssid
put "Password" into WifiCfg.password
put "station" into WifiCfg.mode
call dictum_wifi_connect with WifiCfg

use Http
keep Resp as text with value ""
call Http.get with "https://api.example.com" giving Resp
call dictum_wifi_disconnect
```

## RTOS Tasks

```dictum
action worker produces nothing:
    while true repeat:
        call dictum_task_sleep with 1000
    end while
end action

keep T as task handle
call dictum_task_create with worker and "w" and 4096 and 5 giving T
call dictum_task_sleep with 10000
call dictum_task_delete with T
```

## Target Platforms

| Platform | `--target` flag | WiFi | BLE |
|----------|----------------|------|-----|
| ESP32-S3 | `esp32s3` | ✅ | ✅ |
| STM32F4 | `stm32f4` | ❌ | ❌ |
| RP2040 | `rp2040` | ❌ | ❌ |
| nRF52840 | `nrf52840` | ❌ | ✅ |
