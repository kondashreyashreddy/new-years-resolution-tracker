def user_input(resolutions):
  while True:
    res_input = input("Enter a new year's resolution (Press Enter to quit): ").strip()
    if not res_input:
      break
    date_input = input("Enter a date in the form of MM/DD/YYYY: ").strip()
    resolutions.setdefault(date_input, []).append(res_input)
    print(resolutions)
    
res_dict = {}
user_input(res_dict)
