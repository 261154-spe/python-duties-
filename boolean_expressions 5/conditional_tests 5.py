# conditional_tests 5
# Funcion: checks conditions and comparisons
# This program checks if conditions are True or False 
# It compres failed attempts and port numders 
# Output: True or False 

user = "wesam"
role = "viewer"
failed = 3
port = 12

print("Is the failed = 3? I predict True.")
print(failed == 3 ,"\n") 
print("Is the port = 123? I predict False.")
print(port == 123 ,"\n")
print("Is the port != 11? I predict True.") 
print(port != 11 ,"\n")
print("Is the failed > 2? I predict True.")
print(failed > 2 ,"\n")
print("Is the port >= 10? I predict True.")
print(port >= 10 ,"\n")
print("Is the failed == 2? I predict False.")
print(failed == 2 and port !=12 ,"\n")
print("Is the port ==13? I predict False.")
print(not(port == 13 ,"\n"))
print("Is the failed != 3? I predict False.")
print(failed != 3 ,"\n")
print("Is the port <= 15? I predict True.")
print(port <= 15 ,"\n")
print("Is the user admin? I predict False.")
print(user == "admin")