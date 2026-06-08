class Exercise:
    def __init__(exe, exercise, weight, reps, sets, workout_date):
        exe.exercise = exercise
        exe.weight = weight
        exe.reps = reps
        exe.sets = sets
        exe.workout_date = workout_date
        
    def display_exercise(exe):

        print(exe.exercise)
        print(exe.weight)
        print(exe.reps)
        print(exe.sets)
        print(exe.workout_date)

    
    def display_progress(exe):
     if exe.reps >= 10:
        print("Increase weight")
     elif exe.reps >= 6:
        print("Maintain Weight")   
     else:
        print("lower weight")   
 
exercise = input("Exercise: ")   
weight = int(input("Weight: "))
reps = int(input("Reps: "))
set = int(input("Sets: "))
workout_date = input("Workout date: ")

Exercise1 = Exercise(exercise, weight, reps, set, workout_date)
Exercise2 = Exercise(exercise, weight, reps, set, workout_date)
Exercise3 = Exercise(exercise, weight, reps, set, workout_date)

Exercise1.display_exercise()    

Exercise1.display_progress() 

    
