import GymController

# Creates a controller object
controller = GymController.GymControllerObj()

print("To navigate the nemu enter a number corresponding to the option")
# Main program loop
def main_menu():
    program_on = True
    while(program_on):
        
       # Initial menu display 
        main_menu = (f"1. Log Workout \n2. Workout History \n3. Personal Best\n4. Exit Program\n")
        choice = GymController.GymControllerObj.get_number_int(main_menu)
        #Logic used to determine what the user intends to do
        if choice == 1:
            controller.add_workout()
        elif choice == 2:
            controller.print_workout()
        elif choice == 3:
            controller.print_personal_best()
        else :
            program_on = False




main_menu()