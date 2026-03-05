# Traffic Light Conditional Statement
light = input("Enter the traffic light color (red, yellow, green): ")

if light == "red":
    print("Stop")
elif light == "yellow":
    print("Prepare to stop")
elif light == "green":
    print("Go")
else:
    print("Invalid color")