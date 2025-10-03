attendees =[name.strip() for name in input("Enter the names of attendees separated by commas:\n").split(",")]
for name in attendees:
  print("\n" + name + "\n")

  if input("Is this person attending? (Yes/No):").lower() =="yes":
   print("Attendance confirmed")
  else:
   print("Attendance not confirmed")
  print("------")