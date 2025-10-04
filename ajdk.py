import time
import random
import threading

john_ai = 0
greg_ai = 0
gerg_ai = 0
timer = 0
game_end = False

cam_open = False

cam1_john = ""
cam2_john = ""
cam4_john = ""
cam1_greg = ""
cam3_greg = ""
cam5_greg = ""
cam1_gerg = ""
vent_gerg = ""

night_no = 1
options_dict = {
    "diff" : "N",
    "greg_pd" : "N",
}
addons_dict = {
    "nightmare" : "N",
    "aix2" : "N",
}

def menu():
    global night_no
    global options_dict
    global addons_dict

    print("\nFIVE NIGHTS AT JOHNS")
    print(f"[Start] Night {night_no} // [Options] // [Addons]")
    start = input("").capitalize()
    if start == "Start":
        start_game(night_no, options_dict, addons_dict)
    elif start == "Options":
        options()
    elif start == "Addons":
        addons()

def options():
    global options_dict
    print("Increase difficulty? (Y/N)")
    options_dict["diff"] = input("").upper()
    print("Greg permadeath? (Y/N)")
    options_dict["greg_pd"] = input("").upper()
    #print(options_dict)
    menu()

def addons():
    global addons_dict
    print("Nightmare mode? (Y/N)")
    addons_dict["nightmare"] = input("").upper()
    print("AI Level x2? (Y/N)")
    addons_dict["aix2"] = input("").upper()
    #print(addons_dict)
    menu()

def check_cams():
    global cam_open
    global cam_timer

    cam_timer = 0
    cam_open = True
    print("\nCamera on...\n")
    #print(f"cam open: {cam_open}")

    print(f"Cam 1:{cam1_john}{cam1_greg}{cam1_gerg}")
    print(f"Cam 2:{cam2_john}")
    print(f"Cam 3:{cam3_greg}")
    print(f"Cam 4:{cam4_john}")
    print(f"Cam 5:{cam5_greg}")
    print(f"Vent:{vent_gerg}")

def timer_clock():
    global cam1_gerg
    global cam1_greg
    global cam1_john
    global cam2_john
    global cam3_greg
    global cam4_john
    global cam5_greg
    global vent_gerg

    global dead
    global door1
    global door2
    global door1_toggle
    global door2_toggle
    global game_end

    global night_no
    global cam_open
    global cam_timer
    global death_cause

    global power

    door1 = ""
    door2 = ""
    timer = 0
    dead = False
    game_end = False
    death_cause = ""
    door1_timer = 0
    door2_timer = 0
    cam_timer = 0
    door1_close_timer = 0
    door2_close_timer = 0
    cam_close_timer = 0
    john_danger_timer = 0
    greg_danger_timer = 0
    gerg_danger_timer = 0

    timer_val = 360

    while timer != timer_val and game_end == False:
        time.sleep(1)
        '''print(door1_timer)
        print(door2_timer)
        print(cam_timer)'''

        timer += 1
        if door1_toggle == True:
            door1_timer+= 1
            door1_close_timer = 0
            if timer % 3 ==0:
                power -= 1
        else:
            door1_timer = 0
            door1_close_timer += 1
        if door1_timer >= 15-john_ai//2:
            door1_toggle = False
            print("\nDoor 1 Opened...\n")
        
        if door2_toggle == True:
            door2_timer+= 1
            door2_close_timer =0
            if timer % 3 ==0:
                power -= 1
        else:
            door2_timer = 0
            door2_close_timer += 1
        if door2_timer >= 15-john_ai//2:
            door2_toggle = False
            print("\nDoor 2 Opened...\n")

        if cam_open == True:
            cam_timer += 1
            cam_close_timer = 0
        else:
            cam_timer = 0
            cam_close_timer += 1
        if cam_timer >= 15-john_ai//2:
            cam_open = False
            print("\nCamera Off...\n")

        '''print(door1_close_timer)
        print(door2_close_timer)
        print(cam_close_timer)'''
        #print(f"{door1_close_timer}, {door2_close_timer}, {cam_close_timer}")

        if timer % 10 == 0:
            print(f"\n{timer} seconds have passed...\n")

        
        '''if (timer % 15 - john_ai//2) == 0:
            if door1_toggle or door2_toggle == True:
                door1_toggle = False
                door2_toggle = False
                print("\nDoor 1 and Door 2 Opened...\n")
                #print(door1_toggle)
                #print(door2_toggle)'''

        ''' if (timer % 20 - john_ai//2) == 0:
            if cam_open == True:
                cam_open = False
                print("\nCamera Off...\n")
                #print(f"cam open: {cam_open}")'''

        if timer % 5 == 0:
            if random.randint(1,20) <= john_ai:
                cam_pos[0] += 1
        if timer % 4 == 0:
            if random.randint(1,20) <= greg_ai:
                cam_pos[1] += 1
            if random.randint(1,20) <= gerg_ai:
                cam_pos[2] += 1

        if timer % 12 == 0:
            power -= 1
        #print(cam_pos)
            
        if cam_pos[0] == 1:
            cam1_john = " John"
            cam2_john = ""
            cam4_john = ""
        if cam_pos[0] == 2:
            cam1_john = ""
            cam2_john = " John"
            cam4_john = ""
        if cam_pos[0] == 3:
            cam1_john = ""
            cam2_john = ""
            cam4_john = " John"
        if cam_pos[0] == 4:
            cam1_john = ""
            cam2_john = ""
            cam4_john = ""
        '''if cam_pos[0] == 5:
            cam1_john = ""
            cam2_john = ""
            cam4_john = ""'''
    
        if cam_pos[1] == 1:
            cam1_greg = " Greg"
            cam3_greg = ""
            cam5_greg = ""
        if cam_pos[1] == 2:
            cam1_greg = ""
            cam3_greg = " Greg"
            cam5_greg = ""
        if cam_pos[1] == 3:
            cam1_greg = ""
            cam3_greg = ""
            cam5_greg = " Greg"
        if cam_pos[1] == 4:
            cam1_greg = ""
            cam3_greg = ""
            cam5_greg = ""
        '''if cam_pos[1] == 5:
            cam1_greg = ""
            cam3_greg = ""
            cam5_greg = ""'''

        if cam_pos[2] == 1:
            cam1_gerg = " Gerg"
            vent_gerg = ""
        '''if cam_pos[2] == 2:
            cam1_gerg = ""
            vent_gerg = " Gerg"'''
        
        '''if cam_pos[0] == 6:
            if door1_close_timer <= 8-night_no:
                cam_pos[0] = 1
                cam1_john = ""
                cam2_john = ""
                cam4_john = ""
                dead = False
            else:
                dead = True
                death_cause = "John"
        
        if cam_pos[1] == 6:
            if door2_close_timer <= 8-night_no:
                cam_pos[1] = 1
                cam1_greg = ""
                cam3_greg = ""
                cam5_greg = ""
                dead = False
            else:
                dead = True
                death_cause = "Greg"

        if cam_pos[2] == 3:
            if cam_close_timer <= 8-night_no:
                cam_pos[2] = 1
                cam1_gerg = " Gerg"
                vent_gerg = ""
                cam_open = False
                #print(f"cam open: {cam_open}")
            else:
                dead = True
                death_cause = "Gerg"'''
        
        if cam_pos[0] >= 5:
            john_danger_timer += 1
            if door1_close_timer >= 1:
                if john_danger_timer <= 5:
                    cam_pos[0] = 1
                    cam1_john = ""
                    cam2_john = ""
                    cam4_john = ""
                    dead = False
                    john_danger_timer = 0
                else:
                    dead = True
                    death_cause = "John"
            
        if cam_pos[1] >= 5:
            greg_danger_timer += 1
            if door2_close_timer >= 1:
                if greg_danger_timer <= 5:
                    cam_pos[1] = 1
                    cam1_john = ""
                    cam2_john = ""
                    cam4_john = ""
                    dead = False
                    greg_danger_timer = 0
                else:
                    dead = True
                    death_cause = "Greg"
        
        if cam_pos[2] >= 2:
            gerg_danger_timer += 1
            if cam_timer >= 1:

                print(f"\n{gerg_danger_timer}")
                print(cam_timer)

                if gerg_danger_timer <= 5:
                    cam_pos[2] = 1
                    cam1_gerg = " Gerg"
                    vent_gerg = ""
                    cam_open = False
                    gerg_danger_timer = 0
                else:
                    dead = True
                    death_cause = "Gerg"
        

        if power == 0:
            dead = True
            death_cause = "No more power."


        if dead == True:
            #print(f"\nYou died to {death_cause}...\n")
            game_end = True

    if timer == timer_val:
        print(f"\nNight {night_no} completed!\n")
        night_no += 1
        game_end = True
        return

def start_game(night, options, addons):
    global john_ai
    global greg_ai
    global gerg_ai
    global door1
    global door2
    global door1_toggle
    global door2_toggle
    global game_running
    global game_end
    global timer
    global dead
    global cam_pos
    global cam1_john
    global cam2_john
    global cam4_john
    global cam1_greg
    global cam3_greg
    global cam5_greg
    global cam1_gerg
    global vent_gerg
    global death_cause
    global power

    cam1_john = ""
    cam2_john = ""
    cam4_john = ""
    cam1_greg = ""
    cam3_greg = ""
    cam5_greg = ""
    cam1_gerg = ""
    vent_gerg = ""

    power = 0

    diff_increase = 0
    greg_permadeath = False
    nightmare = False
    aix2 = 1
    door1 = ""
    door2 = ""
    door1_toggle = False
    door2_toggle = False
    power = 100

    timer = 0
    game_end = False
    dead = False
    cam_pos = [1, 1, 1]

    if options["diff"] == "Y":
        diff_increase = 3
    if options["greg_pd"] == "Y":
        greg_permadeath = True
    if addons["nightmare"] == "Y":
        nightmare = True
    if addons["aix2"] == "Y":
        aix2 = 2

    sex = [
        [3,1,1],
        [5,2,3],
        [7,3,2],
        [11,7,5],
        [13,10,13]
    ]

    john_ai = sex[night - 1][0]*aix2 + diff_increase
    greg_ai = sex[night - 1][1]*aix2 + diff_increase
    gerg_ai = sex[night - 1][2]*aix2 + diff_increase

    if john_ai >20:
        john_ai = 20
    if greg_ai >20:
        greg_ai = 20
    if gerg_ai >20:
        gerg_ai = 20
    if nightmare == True:
        john_ai = 20
        greg_ai = 20
        gerg_ai = 20

    #print(f"{john_ai}, {greg_ai}, {gerg_ai}.")
    if nightmare == False:
        print(f"\n\nNight {night}.\n")
    else:
        print(f"\n\nThis is your Nightmare.\n")

    timerthread = threading.Thread(target=timer_clock)
    timerthread.start()
    
    while game_end == False:
        act = input(f"cams - cc // door 1 - d1 // door 2 - d2 // toggle door 1 - dd1 // toggle door 2 - dd2 // power: {power}% : ")
        if act == "cc":
            check_cams()
        elif act == "d1":
            if cam_pos[0] == 5:
                print(f"Door 1: John")
            else:
                print("Door 1: ")
        elif act == "d2":
            if cam_pos[1] == 5:
                print(f"Door 2: Greg")
            else:
                print("Door 2: ")
        elif act == "dd1":
            if door1_toggle == False:
                door1_toggle = True
                print("\nDoor 1 Closed...\n")
            else:
                door1_toggle = False
                print("\nDoor 1 Opened...\n")
            #print(door1_toggle)
        elif act == "dd2":
            if door2_toggle == False:
                door2_toggle = True
                print("\nDoor 2 Closed...\n")
            else:
                door2_toggle = False
                print("\nDoor 2 Opened...\n")
            #print(door2_toggle)
    
    print(f"You died to {death_cause}. Game over.")
    menu()

menu()