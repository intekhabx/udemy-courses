device_status = "active";
temperature = 50;

if (device_status == "active"):
    if (temperature > 35):
        print("Warning: High temperature");
    else:
        print("Temperature normal");
else:
  print("Device is offline");
