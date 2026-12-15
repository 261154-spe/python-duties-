# Port Report

start = int(input("Start port: "))
end = int(input("End port: "))

count = 0

for port in range(start, end + 1):

    if port <= 1023:
        print(port, ": system")
    elif port <= 49151:
        print(port, ": user")
    else:
        print(port, ": dynamic")

    count = count + 1

print("Ports checked:", count)