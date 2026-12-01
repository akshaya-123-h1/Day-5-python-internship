#second largest
numbers=[78,45,12,89,56,23,31,64]
unique_numbers= sorted(set(numbers))
if len(unique_numbers)>=2:
    print("Second largest:", unique_numbers[-2])
else:
    print("There is no Second largest distinct number.")
    
