import sorting_measurement_functions as fu
import matplotlib.pyplot as plt

# Exaggerated instructions for pedagogical purposes

# Input values for generating the list of integers and measuring the time required for sorting the list.

n_start_value = 2  # Determines the amount of integers in the first sorting operation.
measurement_count = 6  # Determines how many measurements shall be taken. Enter None to get the recommended count.
repetitions = 5  # Determines how large the selection shall be for taking a median value of the time measurement
# of one n-value. Higher repetitions means that more sorting and measuring operations are performed for each n value,
# before the median measurement is selected and appended to the list of measurements.

# Selection of the sorting methods and value types that will be processed into the lists and plots.
# Three possible sorting methods from pos 0:2: bubble_sort[0], merge_sort[1], python's .sort[2]
# EXAMPLE: entering values 1 and 1 will result in only loglog values being listed and plotted.
index_pos_first_method = 0
index_pos_last_method = 2

# Selection of the value types that will be processed into the lists and plots.
# Three possible value types from pos 0:2: base values[0], loglog values[1], normalized values[2]
# Base values list the raw and unconverted n and time values.
# Normalized bubble sort converts time values to t/n², but n-values are left at their base.
# Merge sort and python's .sort converts time values to t/(n*log(n), but n-values are left at their base.
# EXAMPLE: entering values 2 and 2 will result in only normalized values being listed and plotted.
index_pos_first_value_type = 0
index_pos_last_type = 2

# Build a tuple containing selected value types that are sorted by the selected sorting methods.
xy_tuple = fu.t_measurement_lst(index_pos_first_method, index_pos_last_method, n_start_value, repetitions, measurement_count)

# Based on selection of value types and sorting methods, generate plot(s) showing corresponding
# time per amount of sorted integers.
fu.plot_multiple(index_pos_first_method, index_pos_last_method,
                 index_pos_first_value_type, index_pos_last_type, xy_tuple)

# Generate a formula t(n) that predicts run_time for each sorting method,
# and predict the run time for sorting
fu.time_prediction_formula_bubble((xy_tuple[0], xy_tuple[1]), 10**7, 10**10)
fu.run_time_predictor_merge_python_sort((xy_tuple[2], xy_tuple[3]), "merge_sort", 10**7, 10**10)
fu.run_time_predictor_merge_python_sort((xy_tuple[4], xy_tuple[5]), ".sort", 10**7, 10**10)

# Show plots
print("!!! Note that program execution (display of figures) proceeds until manually stopped !!!")
plt.show()
