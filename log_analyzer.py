login_attempts = [
    "Success",
    "Failed",
    "Failed",
    "Success",
    "Failed",
    "Success"
]

total_attempts = len(login_attempts)
successful_logins = login_attempts.count("Success")
failed_logins = login_attempts.count("Failed")

print("Total Attempts:", total_attempts)
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)

print("\nWhy Monitoring Failed Logins is Important?")
print("Monitoring failed login attempts helps identify")
print("unauthorized access attempts, brute-force attacks,")
print("and suspicious activities in a system.")
