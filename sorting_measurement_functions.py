import time
import random
import statistics as stat
import matplotlib.pyplot as plt
import math


# Exaggerated function/variable naming for pedagogical purposes

def bubble_sort(lst):
    # Sort the list once for each element in the list-1.
    for i in range(0, len(lst) - 1):
        # For each element (except the last element) in the list,
        # check if it is or is not greater than the element in the next position. Swap positions if greater.
        for j in range(len(lst) - 1):
            if lst[j] > lst[j + 1]:
                container = lst[j]
                lst[j] = lst[j + 1]
                lst[j + 1] = container
    return lst


def merge_sort(lst):
    if len(lst) > 1:
        # Determine left half, middle, and right half of the list.
        right = len(lst)//2
        left = lst[:right]
        middle = lst[right:]

        # Apply recursive merge sorting.
        merge_sort(left)
        merge_sort(middle)
        i = c = j = 0

        # Until the final position of the left set is reached,
        # evaluate value of each position in relation to the current value of middle,
        # then place the integer accordingly.
        while i < len(left) and j < len(middle):
            if left[i] < middle[j]:
                lst[c] = left[i]
                i += 1
            else:
                lst[c] = middle[j]
                j += 1
            c += 1
        # Run through positions on the right side of the middle integer.
        while i < len(left):
            lst[c] = left[i]
            c += 1
            i += 1
        while j < len(middle):
            lst[c] = middle[j]
            c += 1
            j += 1
    return lst


def merge_lists(lst1, lst2):
    if len(lst1) == 0:
        return lst2
    elif len(lst2) == 0:
        return lst1

    result = []
    i = 0
    j = 0

    while i < len(lst1) and j < len(lst2):
        if lst1[i] == lst2[j]:
            i += 1
        elif lst1[i] < lst2[j]:
            result.append(lst1[i])
            i += 1
        else:
            result.append(lst2[j])
            j += 1

    result += lst1[i:]
    result += lst2[j:]

    return result

def t_measurement_lst(index_pos_first_method=0, index_pos_last_method=2,
                      n_start_value=2, repetitions=5, measurement_count_instruction=None,
                      bubble_measurement_count=13, sort_measurement_count=23):
    """Select sorting methods 0-2, then get a tuple of lists containing n_values,
    and the n_value's corresponding measured time for the sorting operation. Each sorting method uses two lists,
     so there are in total six lists within the tuple. If all sorting methods are selected, then they are ordered:\n
     1. bubble_sort (list 0 and 1) -> 2. merge_sort (list 2 and 3) -> 3. python's .sort (list 4 and 5).\n\n

    n_start_value: assign the initial value of n for the amount of integers in the list.\n
    n_increments: assign the incremental increase for each n.\
    measurement_count: assign the amount of different n that shall be measured. Enter "None" to run each
    sorting method's default measurement_count value.\n
    repetitions: assign the amount of times that each measurement shall be controlled."""

    measurement_count = measurement_count_instruction
    n_and_measurements_lst = ()
    sorting_methods = (bubble_sort, merge_sort, "sort")
    selected_sorting_methods = sorting_methods[index_pos_first_method:index_pos_last_method+1]

    # Build a list of n values and a list of measured time values for each selected sorting method.
    for method in selected_sorting_methods:
        n = n_start_value
        n_value_lst = []
        time_measurement_lst = []
        if method == bubble_sort and measurement_count_instruction is None:
            measurement_count = bubble_measurement_count
        elif (method == merge_sort or method == "sort") and measurement_count_instruction is None:
            measurement_count = sort_measurement_count
        # Build the list with as many measurements as specified in the measurement_count variable.
        for count in range(measurement_count):
            time_measurement_lst_temp = []

            # For every n value, repeat the time measurement and append n_value's median time measurement value
            # into the time measurement list.
            for i in range(repetitions):
                random_int_lst = random.sample(range(n), n)  # generates a list of random integers between 0 and n-1.
                if method == "sort":
                    t0 = time.perf_counter_ns()
                    random_int_lst.sort()
                    t1 = time.perf_counter_ns()
                    t_measurement = t1-t0  # Time elapsed between start of sorting operation->end of sorting operation
                elif method == bubble_sort or method == merge_sort:
                    t0 = time.perf_counter_ns()
                    method(random_int_lst)
                    t1 = time.perf_counter_ns()
                    t_measurement = t1 - t0  # Time elapsed between start of sorting operation->end of sorting operation
                time_measurement_lst_temp.append(t_measurement)  # Append the time measurement into a temporary list
                # containing all repeated time measurements for the n_value that is being measured.

            n_value_lst.append(n)  # Append the current n_value to the n_value list.
            time_measurement_lst.append(stat.median(time_measurement_lst_temp))  # Add median value to
            # the time measurements list.
            n = n*2  # Increase the n_value according to the assigned increment.

        # Add the current sorting method's n_value_lst and time_measurement_lst to the tuple.
        n_and_measurements_lst += n_value_lst, time_measurement_lst
    return n_and_measurements_lst


def plot_sorting_measurements_loglog(selected_sorting_methods, value_type, type_adjusted_xy_tuple):
    """Provide a tuple of lists containing n values and corresponding time measurement values.\n
    Assign first position and last position for the value type of interest:
    base values (pos 0), loglog values (pos 1), normalized values (pos 2)\n
    Assign first position and last position for the sorting method of interest:
    bubble sort (pos 0), merge sort (pos 1), python's .sort (pos 2).\n
    Build, but do not show plots for each assigned value type, and for each assigned sorting method.
    Maximum 9 plots for 3 value types and 3 sorting methods."""

    """Provide a tuple of lists containing n values and corresponding time measurement values. 
    Plot a log(x), log(y) for up to 3 sorting methods. .\n\n
    selected_sorting_methods = a tuple of strings describing the sorting method(s) presented in the graph.\n
    type_adjusted_xy_tuple = a tuple of lists containing 
    log(n-values) and log(processing time measurements) for each sorting method.\n"""
    pos = 0
    colors = "ro-", "go-", "bo-"
    color_pos = 0
    plt.figure()  # Påbörja figuren fig
    for sorting_method in selected_sorting_methods:
        x = type_adjusted_xy_tuple[pos]
        y = type_adjusted_xy_tuple[pos + 1]
        plt.plot(x, y, colors[color_pos], label=sorting_method)  # plotta data med cirklar och linjer i en av tre färger
        print(f"\nFor {sorting_method} {value_type}, these were the displayed values...\n"
              f"x-values:", x, "\ny-values:", y)
        color_pos += 1
        pos += 2
    plt.title("Log(x) by log(y) for: ")
    plt.xlabel('Count of integers within a list, log')
    plt.ylabel('Processing time, log')
    plt.legend()
    plt.xscale("log")
    plt.yscale("log")
    return


def plot_sorting_measurements(sorting_method, value_type, n_value_lst, time_measurement_lst):
    """ Plot a figure of processing time per integer count.\n\n
     sorting method = a string describing the sorting method that was used for generating the x and y data.\n
     n_value_lst = a list of the n-values that will be displayed on the x-axis.\n
     time_measurement_lst = a list of the processing time measurements that will be displayed on the y-axis.\n"""
    x = n_value_lst
    y = time_measurement_lst
    fig = plt.figure() #Påbörja figuren fig
    plt.plot(x, y, 'ro-', label='Processing time') #plotta data med röda cirklar och linjer
    plt.title("Processing time per integer count, "+sorting_method+" "+value_type)
    plt.xlabel('Count of integers within a list')
    plt.ylabel('Processing time')
    plt.legend()
    print(f"\nFor {sorting_method} {value_type}, these were the displayed values...\n"
          f"x-values:", n_value_lst, "\ny-values:", time_measurement_lst)
    return


def loglog_xy_tuple(xy_tuple):
    """Provide a tuple of lists containing n values and corresponding time measurement values.
    Get a tuple of lists where the values are converted to log-values. """
    loglog_tuple = ()
    # Build a tuple of values converted to log-values.
    for lst in xy_tuple:
        temp_lst = []
        for value in lst:
            temp_lst.append(math.log(value, 10))
        loglog_tuple += (temp_lst,)  # Clarification: comma "," is required when adding lists to a tuple.
    return loglog_tuple


def normalize_xy_tuple(index_pos_first_method=0, index_pos_last_method=2, xy_tuple=()):
    """Provide a tuple of lists containing n values and corresponding time measurement values.\n
    Assign first position and last position for the sorting method of interest:
    bubble sort (pos 0), merge sort (pos 1), python's .sort (pos 2).\n
    Get a tuple of lists where the values are converted to normalized values."""
    normalized_tuple = ()
    lst_pos = 0

    # Define eligible sorting methods, plus select only the ones specified by function parameters regarding index pos.
    sorting_methods = "bubble_sort", "merge_sort", "python's .sort"
    selected_sorting_methods = sorting_methods[index_pos_first_method:index_pos_last_method+1]

    # Pair sorting method with its appropriate conversion of time measurements,
    # then add the list of n values and the list of appropriately converted time measurements to normalized_tuple.
    for sorting_method in selected_sorting_methods:
        temp_lst = []
        n_value_lst = xy_tuple[lst_pos]
        time_measurement_lst = xy_tuple[lst_pos+1]

        # Depending on the sorting method, make a temporary list of appropriately converted time measurements.
        if sorting_method == "bubble_sort":
            for time_measurement in time_measurement_lst:
                n = n_value_lst[time_measurement_lst.index(time_measurement)]  # From the n_value_lst, fetch the value
                # that is on the same index position as the iterated time_measurement value.
                temp_lst.append(time_measurement / (n**2))

            normalized_tuple += (n_value_lst, temp_lst)

        elif sorting_method == "merge_sort" or sorting_method == "python's .sort":
            for time_measurement in time_measurement_lst:
                n = n_value_lst[time_measurement_lst.index(time_measurement)]  # From the n_value_lst, fetch the value
                # that is on the same index position as the iterated time_measurement value.
                temp_lst.append(time_measurement / (n * math.log(n, 10)))

        # Add the n_value_lst + the temporary list with appropriately converted time measurements to normalized_tuple.
            normalized_tuple += (n_value_lst, temp_lst)
        lst_pos += 2

    return normalized_tuple


def plot_multiple(index_pos_first_method=0, index_pos_last_method=2,
                  index_pos_first_type=0, index_pos_last_type=2, xy_tuple=()):
    """Provide a tuple of lists containing n values and corresponding time measurement values.\n
    Assign first position and last position for the value type of interest:
    base values (pos 0), loglog values (pos 1), normalized values (pos 2)\n
    Assign first position and last position for the sorting method of interest:
    bubble sort (pos 0), merge sort (pos 1), python's .sort (pos 2).\n
    Build, but do not show plots for each assigned value type, and for each assigned sorting method.
    Maximum 9 plots for 3 value types and 3 sorting methods."""

    # Define value type and sorting method selection.
    sorting_methods = "bubble_sort", "merge_sort", "python's .sort"
    selected_sorting_methods = sorting_methods[index_pos_first_method:index_pos_last_method+1]
    value_types = "base values", "loglog", "normalized"
    selected_value_types = value_types[index_pos_first_type:index_pos_last_type+1]
    # For each value type, build a plot for each sorting method.
    # The plot is constructed slightly differently depending on the value type.
    for value_type in selected_value_types:
        type_adjusted_xy_tuple = xy_tuple
        print("type_adjusted_xy_tuple", "type_adjusted_xy_tuple")
        pos = 0
        if value_type == "base values":
            for sorting_method in selected_sorting_methods:
                n_value_lst = type_adjusted_xy_tuple[pos]
                time_measurement_lst = type_adjusted_xy_tuple[pos+1]
                plot_sorting_measurements(sorting_method, value_type, n_value_lst, time_measurement_lst)
                pos += 2

        elif value_type == "loglog":
            plot_sorting_measurements_loglog(selected_sorting_methods, value_type, type_adjusted_xy_tuple)

        elif value_type == "normalized":
            type_adjusted_xy_tuple = normalize_xy_tuple(index_pos_first_method, index_pos_last_method, xy_tuple)
            for sorting_method in selected_sorting_methods:
                n_value_lst = type_adjusted_xy_tuple[pos]
                time_measurement_lst = type_adjusted_xy_tuple[pos+1]
                plot_sorting_measurements(sorting_method, value_type, n_value_lst, time_measurement_lst)
                pos += 2
    return


def time_prediction_formula_bubble(xy_tuple=(), n1=10**7, n2=10**10):
    """Provide a tuple of lists containing bubble sort's n values and corresponding time measurement values.\n
    Provide two integer values n1 and n2,
    then get the sorting method's time complexity coefficient based on the provided values value formula.\n
    Also get as well as predictions for how long it would take to sort an amount n1 and n2."""

    # Normalize values to find k value.
    normalized_tuple = normalize_xy_tuple(0, 0, xy_tuple)
    k_value_lst = normalized_tuple[1]
    k_value_sum = 0

    # Get the average k value.
    for k in k_value_lst:
        k_value_sum += k
    general_k = k_value_sum / len(k_value_lst)
    bubble_formula = f"t(n) = {general_k} * n²"

    # Print formula and sorting time predictions.
    formula_statement = f"\nThe run time for sorting a list of numbers using the bubble_sort function can be predicted " \
                        f"by the formula t(n) = k * n².\n" \
                        f"k is on average {general_k} for the provided values {xy_tuple}.\n" \
                        f"Hence {bubble_formula}."
    n1_prediction = general_k * n1**2
    n2_prediction = general_k * n2**2
    n1_prediction_statement = f"\nWhen n = {n1}, the formula predicts a bubble_sort run time of {n1_prediction} ns.\n" \
                              f"The corresponding time in seconds is {n1_prediction*10**-9} seconds " \
                              f"or {(n1_prediction*10**-9)/(3.154*10**7)} years."
    n2_prediction_statement = f"\nWhen n = {n2}, " \
                              f"the formula predicts a bubble_sort run time of {n2_prediction} ns.\n"\
                              f"The corresponding time in seconds is {n2_prediction*10**-9} seconds " \
                              f"or {(n2_prediction*10**-9)/(3.154*10**7)} years."
    print(formula_statement, n1_prediction_statement, n2_prediction_statement)
    return general_k


def run_time_predictor_merge_python_sort(xy_tuple=(), sorting_method="merge_sort or .sort", n1=10**7, n2=10**10):
    """Provide a tuple of lists containing bubble sort's n values and corresponding time measurement values.\n
    Provide two integer values n1 and n2,
    then get the sorting method's time complexity coefficient based on the provided values value formula.\n
    Also get as well as predictions for how long it would take to sort an amount n1 and n2."""

    normalized_tuple = normalize_xy_tuple(1, 1, xy_tuple)
    k_value_lst = normalized_tuple[1]
    k_value_sum = 0

    # Get the average k value.
    for k in k_value_lst:
        k_value_sum += k
    general_k = k_value_sum / len(k_value_lst)
    merge_or_python_sort_formula = f"t(n) = {general_k}(n * log(n))"

    # Print formula and sorting time predictions.
    formula_statement = f"\nThe run time for sorting a list of numbers using the merge_sort function, " \
                        f"or using python's .sort function can be predicted by the formula t(n) = k(n * log(n)).\n" \
                        f"k is on average {general_k} for the provided values {xy_tuple}.\n" \
                        f"Hence {merge_or_python_sort_formula}."
    n1_prediction = general_k * (n1 * math.log(n1, 10))
    n2_prediction = general_k * (n2 * math.log(n2, 10))
    n1_prediction_statement = f"\nWhen n = {n1}, " \
                              f"the formula predicts a {sorting_method} run time of {n1_prediction} ns.\n"\
                              f"The corresponding time in seconds is {n1_prediction*10**-9} seconds."
    n2_prediction_statement = f"\nWhen n = {n2}, " \
                              f"the formula predicts a {sorting_method} run time of {n2_prediction} ns.\n"\
                              f"The corresponding time in seconds is {n2_prediction*10**-9} seconds."
    print(formula_statement, n1_prediction_statement, n2_prediction_statement)
    return general_k

