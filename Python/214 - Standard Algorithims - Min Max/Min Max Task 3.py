# 1001Task3.py
# Standard Algorithms - Finding Min + Max

# Investigate and modify

runner_name = ["AS","CM","ZN","OR","FP"]
runner_num = [2191,1789,1046,3391,2192]
runner_time = [49.18,51.36,42.58,58.59,64.03]
money_raised = [312.50,240.75,210.00,278.90,180.00]

def displayNumbers (numbers):
  for x in range(len(numbers)):
    print  (numbers[x]," ",end="")
  return

def findingMin (numbers):
  min = runner_time[0]
  for i in range (1,len(runner_time)):
    if runner_time[i] < runner_time[0]:
        min = runner_time[i]
        position = i
  print(min)
  print("The lowest number (minimum) in the list is",min,".")
  return position

displayNumbers(runner_time)
position = findingMin(runner_time)
print("The runner who was fastest is:",runner_name[position])
print("Their runner number was",runner_num[position])
print("The amount raised for charity was",money_raised[position])