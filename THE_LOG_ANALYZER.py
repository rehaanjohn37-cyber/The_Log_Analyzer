# Log Analyzer made with Python

# Putting everything inside a function with the intent of being reused anytime and anywhere
def log_analyzer(log_file): 

    failed_login_attempts = {} # Defining an empty dictionary which can store failed login attempts.

    # Putting the input file 'log.txt' inside open function using the with keyword

    with open(log_file, "r") as file:
        for line in file:
            if "Failed login" in line:  # This extracts those lines of the file content containing "Failed login" only.

    # Extracted lines are converted into lists with each list on a new line
    # The first element of each list referred to as ip (IP Address) is extracted as shown below:
                ip = line.split(" - ")[0]

                if ip not in failed_login_attempts: # if there is no existence of an IP address, then mark that IP address count as 1.
                    failed_login_attempts[ip] = 1
                else:
                    failed_login_attempts[ip] += 1 # if IP Address already exists, increase the IP Address count by 1.

    # Defining a threshold value to set a baseline for the number of failed login attempts to be detected.

    try:
        threshold = int(input("Enter the minimum number of login attempts: ")) 
    except:
        print("Enter a valid number.")
        return


    # Displaying the count for each and every IP Address
    print(f"Login activity Summary:")
    for ip, count in failed_login_attempts.items():
            print(f"{ip} --> {count} login attempts")

    # Displaying the failed login attempts in a readable format as long as total count > the minimum set value

    found = False   # So far there are no suspicious activities detected
    print(f"\n⚠️  Suspicious activity detected:")
    for ip, count in failed_login_attempts.items():
        if count > threshold:
            print(f"{ip} --> {count} failed login attempts")
            found = True # Suspicious activity is detected.

    # If there are no suspicious activities detected:
    if not found:
        print("No Suspicious Activity detected.") # If total count of IP < the standard threshold value, print this output

    # All the Suspicious activities are now recorded within a report created by using file handling.
    with open("report.txt", "w", encoding="utf-8") as report:
        found = False  # So far no suspicious activity is detected
        report.write("⚠️ Suspicious Activity detected:\n")

        for ip, count in failed_login_attempts.items():
            if count > threshold:
                report.write(f"{ip} - {count} failed login attempts.\n")
                found = True # Suspicious activity is detected

        if not found:  # If there are no suspicious activities detected
            report.write("No Suspicious Activity detected.") # If total count of IP < the set Threshold count

    return failed_login_attempts # The following data can be used for the remaining steps of Incident reponse.

log_analyzer("log.txt") # Log files are ingested here.
