import Exercises
from Workout import WorkoutObj

import Workout

# The Controller Class
class GymControllerObj():
    # creates the class itself to hold a workout_history list
    def __init__(self):
        self.workout_history = []
        
    # Used to create a workout object
    def add_workout(self):
        date = input(f"Enter the date: ")
        self.workout_history.append(WorkoutObj(date))

    # Prints out workout object information
    def print_workout(self):
       
        # Loops through all workouts
        for workout in self.workout_history:
            
            GymControllerObj.print_dividor()
            # Prints out the workout date
            print(f"\nWorkout Date: {workout.date}")
            GymControllerObj.print_dividor()
            # Loops through each exercise inside the workour
            for exercise in workout.workout_exercises:
                # Prints the exercise info
                print(f"\nName: {exercise.name}\nSets: {exercise.sets}\nReps {exercise.reps}\nWeight {exercise.weight}")  
                GymControllerObj.print_dividor()
            # Prints the total volume of the workout
            print(f"\nThe total workout volume is: {str(workout.volume_calculator())}")
            GymControllerObj.print_dividor()
            print(f"\n")
        
       


    # Function that converts inputs to ints and checks for errors
    def get_number_int(prompt):
        while True:
            # Takes user input
            user_input = input(prompt)
            try:
                #Tries to convert value to an int
                value = int(user_input)

                # If variable is less than 0 refreshes the loop
                if value <= 0:
                    print("Please enter a positive number")
                    continue

                # If number is valid returns it
                return value

            # If we get a vlaue Error we print a message
            except ValueError:
                print(f"invalif input: {user_input} is not a valid number. Try again")

    # Function that converts inputs to floats and checks for errors
    def get_number_float(prompt):

        # Loops around in case multipel fails
        while True:
            # Takes user input
            user_input = input(prompt)
            #tries to convert the input a float
            try:
                #Converts the user input
                value = float(user_input)

                # If variable is less than 0 refreshes the loop
                if value <= 0:
                    print("Please enter a positive number")
                    continue

                # If number is valid returns it
                return value

            # If we get a vlaue Error we print a message
            except ValueError:
                print(f"Invalid input: {user_input} is not a valid number. Try agaon")

    # Looks through all exerices to look for heavies weight pressed
    def print_personal_best(self):
        heaviest_weight = 0
        #runs though every workout saved
        for workout in self.workout_history:
            # Runs through every exercise in teh workout
            for exercise in workout.workout_exercises:   
                # Checks if the exercise weight is bigger than heaviest weight
                if exercise.weight > heaviest_weight:
                    # Assigns new weight
                    heaviest_weight = exercise.weight

        GymControllerObj.print_dividor()
        print(f"\nYour personal best weight was: {heaviest_weight} kg" )
        GymControllerObj.print_dividor()
        print(f"\n")


    # Used to print text dividors 
    def print_dividor():
        for num in range (1, 40):
                print("-", end="")