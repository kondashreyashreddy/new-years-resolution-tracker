def line():
  print("--------------------------------------------------------------")

def user_input(resolutions):
  while True:
    line()
    res_input = input("Enter a new year's resolution (Press Enter to quit): ").strip()
    if not res_input:
      break
    date_input = input("Enter a date in the form of MM/DD/YYYY: ").strip()
    resolutions.setdefault(date_input, []).append(res_input)
    print(f"Added resolution {res_input} on {date_input}!")

def days_done(resolutions):
  line()
  if not resolutions:
    print("No resolutions have been added yet.")
    return
  task_days = {}
  for date, items in resolutions.items():
    for item in items:
      task_days.setdefault(item, set()).add(date)
  for task, dates in task_days.items():
    if len(dates) == 1:
      day_word = "Day"
    else:
      day_word = "Days"
    print(f"{task}: {len(dates)} {day_word} completed")

def home_screen(resolutions):
  while True:
    line()
    nav_input = input("Choose an option: \n1. Add New Year's Resolution\n2. View New Year's Resolution Tracker\n3. Check # Days Done Per Task\n4. Quit\nYour Input: ").strip()
    if nav_input == "1":
      user_input(resolutions)
    elif nav_input == "2":
      line()
      if not resolutions:
        print("No resolutions have been added yet.")
      else:
        for date, items in resolutions.items():
          print(f"{date}: {', '.join(items)}")
    elif nav_input == "3":
      days_done(resolutions)
    elif nav_input == "4":
      line()
      print("Goodbye!")
      line()
      break
    else:
      line()
      print("Please choose an option that references the given options.")
    
res_dict = {}
home_screen(res_dict)
