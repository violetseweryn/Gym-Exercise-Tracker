import Exercises
import GymController
class WorkoutObj():
    def __init__(self, in_date):
        self.date = in_date
        self.workout_exercises = []
        self.add_exercise()
        
    # Function used to create new exercises for the workout
    def add_exercise(self):
               
        # Loop used to create new exercises
        while True:
            # This block asks and assigns values by calling the error checking functions for number inputs
            name = input("Enter exercise name: ")
            sets = GymController.GymControllerObj.get_number_int("Enter how many sets: ")
            reps = GymController.GymControllerObj.get_number_int("Enter how many reps: ")
            weight = GymController.GymControllerObj.get_number_float("Enter weight: ")

            # Adds the created exercise to the list
            self.workout_exercises.append(Exercises.Exercise(name, sets, reps, weight))

            # Another menu to check if user wants to add another exercise
            choice = GymController.GymControllerObj.get_number_int(f"Would you like to add another exercise? \n1. Yes \n2. No\n")

            # If users picks no exit the function
            if choice == 2:
                break

    def volume_calculator(self):
        total_volume = 0
        for exercise in self.workout_exercises:
            total_volume += exercise.sets * exercise.reps * exercise.weight
        return total_volume
