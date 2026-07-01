#ok im gonna attempt to do the passcode shit
while True:
    code = input("Enter a code (or type quit to exit): ")
    if code.lower() in ("quit", "exit"):
        print("Bye")
        break

    if code == "wsddd":
        print("Flamethrower")
    elif code == "ssaaw":
        print("Smokescreen")
    elif code == "sswd":
        print("Resupply drop")
    elif code == "add":
        print("Laser Beam")
    elif code == "ddd":
        print("Concenrated Shot")
    else:
        print("Unknown code")
