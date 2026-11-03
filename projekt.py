import time
import sys


# ==================================================================
# 1. SÜSTEEMI PARAMEETRID
# ==================================================================


# Arduino pin maping

forward_direction_pin = "D8"
back_direction_pin = "D9"
endswitch_pin = "D2"
pressure_sensor_pin = "A0"


# LN298 Motor driver pins for simulation
pwm_input1_pin = "forward"
pwm_input2_pin = "reverse"

# Messages 
motor_is_running_forward_messaage = "Motor is running forward "
motor_is_running_back_message = "Motor is running backwards "
motor_is_stopped_message =  "Motor is stopped "
motor_speed_message = "speed: "
command_completed_message = "Command completed "
diag_entered_diagnostiks = "Diagnostik options: "
error_1 = "Kontrolli soovitud survet"
error_2 = "Haarats suletud proovi avada."


# Motor commands
motor_run = "motor_run"
motor_stop = "motor_stop"
motor_forwards = "forward"
motor_backward = "back"
motor_speed = 30

max_pressure_for_griper = 50
delay_for_pressure = 0.3
pressure_on = True
pressure_off = False
grip_closed = False
pressure_memory = 0

close_girp = "1"
open_grip = "2"
check_diagnostics = "3"
exit = "4"


def pwm_out(pwm_pin:int, frequency:int, duty_cycle:int):
    after_dot = 2
    pinnumber = pwm_pin
    print("Signal out")
    # f = 1/T 3=6. sagedus
    # T = 1/f  periood
    period = 1/frequency
    on_time = round((period * (duty_cycle / 255)), after_dot)
    off_time = round((period - on_time),after_dot)
    times = 0

    while times < frequency:
        times += 1
        print("ON time= " + str(on_time) + " Off time= "+ str(off_time))


# ===================================================================
# 2. SÜSTEEMI JUHTIMISFUNKTSIOONID 
# ===================================================================
    

def run_motor(motor_enabled: bool, motor_direction: str, motor_speed: int):

    if motor_enabled:
        if motor_direction == motor_forwards:
            print(motor_is_running_forward_messaage)
            print(motor_speed_message + str(motor_speed))
        elif motor_direction == motor_backward:
            print(motor_is_running_back_message)
            print(motor_speed_message + str(motor_speed))
        elif motor_direction == motor_stop:
            motor_speed = 0
            print(motor_is_stopped_message)
            print(motor_speed_message + str(motor_speed))

# TODO motor softstart?  




def simulate_pressure(max_pressure: int, pressure_on: bool) -> int:  # :int :bool näitavad funktsiooni kutsujale mis tüüpi andmeid funktsioon vastu võtab -> näitab kutsujale mida tagasi saab

    pressure = 0

    if pressure_on:
        while pressure < max_pressure:
            pressure += 1
            time.sleep(delay_for_pressure)
            print(pressure)

    elif pressure_on != True:
        while max_pressure > pressure:
            max_pressure -=1
            time.sleep(delay_for_pressure)
            print(max_pressure)

    
    return pressure


# ===================================================================
# 3. SÜSTEEMI JUHTIMINE
# ===================================================================


def display_user_options ():

    print("--------------------------------------------------")
    print(" HAARDESEADME JUHTIMISMENÜÜ:")
    print(" 1. Haara detail kuni määratud surve saavutamiseni")
    print(" 2. Ava haarats (kuni lõpulülitini)")
    print(" 3. Kontrolli andurite diagnostikaolekut")
    print(" 4. Välju programmist")
    print("--------------------------------------------------")



while True:

    display_user_options()
    command_from_user = input("Sisesta valik 1...4 ")

    if command_from_user == close_girp and grip_closed == False:
        input_pressure = int(input("Sisestage sihtsurve (10-100): "))

        if input_pressure >= 10 and input_pressure <= 100:
            pressure_memory = input_pressure
            run_motor(True, motor_forwards, motor_speed)
            simulate_pressure(input_pressure, pressure_on)
            print(command_completed_message)
            grip_closed = True
        else:
            print(error_1.upper())

    elif command_from_user == open_grip and grip_closed == True:
        run_motor(True, motor_backward, motor_speed)
        simulate_pressure(pressure_memory + 1, pressure_off)
        run_motor(True, motor_stop, 0)
        print(command_completed_message)
        grip_closed = False

    elif command_from_user == check_diagnostics:
        print(diag_entered_diagnostiks)
        input_freq = int(input("Sisesta PWM sagedus: "))
        input_duty = int(input("Sisesta täitetegur: "))

        pwm_out(1, input_freq, input_duty)
    
    elif grip_closed:
        print(error_2.upper())

    elif command_from_user == exit:
        print("Süsteem välja lülitatud. Programm on lõpetatud.")
        sys.exit()







        
    


