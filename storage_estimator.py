# Input
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))              # int(): input() returns text
average_size_mb = float(input("Enter average file size in MB: "))  # float(): sizes can be decimals
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# Processing
total_mb = file_count * average_size_mb          # total storage in megabytes
total_gb = total_mb / 1024                       # 1 GB = 1024 MB
total_megabits = total_mb * 8                    # 1 byte = 8 bits, so MB -> megabits
transfer_seconds = total_megabits / upload_speed_mbps   # ideal time = data / speed
transfer_minutes = transfer_seconds / 60

# Output
print("The student name is:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)

# Optional challenge: backup copies
number_of_backup_copies = int(input("Enter number of backup copies: "))
total_with_backups_mb = total_mb * (1 + number_of_backup_copies)   # original + copies
print("Total storage with backups (MB):", total_with_backups_mb)

#New Feature
print("Total storage with backups (GB):", total_with_backups_mb / 1024)
