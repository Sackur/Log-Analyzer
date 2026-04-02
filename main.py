import pandas as pd
import re
import matplotlib.pyplot as plt

#Function to parse the log file
def parse_log_file(file_path):
    log_entries = []
    with open(file_path, 'r') as file:
        for line in file:
            #Use regex to extract data
            match = re.match(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}), (\w+), (.+)', line)  
            if match:     
                timestamp, level, message = match.groups()
                log_entries.append({'timestamp': timestamp, 'level': level, 'message': message})
    return pd.DataFrame(log_entries)

#Parsing the log file
log_df = parse_log_file('./log files/logs.txt')
print(log_df)

level_counts = log_df['level'].value_counts()
print(level_counts)

#Convert timestamp to datetime
log_df['timestamp'] = pd.to_datetime(log_df['timestamp'])

#Counting log messages per minute
log_df.set_index('timestamp', inplace=True)
log_counts_per_minute = log_df.resample('T').count()

#Plotting the log counts
plt.figure(figsize=(10,5))
plt.plot(log_counts_per_minute.index, log_counts_per_minute['level'], marker='o')
plt.title('Log Entries Over Time')
plt.xlabel('Timastamp')
plt.ylabel('LOg Entries Count')
plt.grid(True)
plt.show()

error_logs = log_df[log_df['level'] == 'ERROR']
print(error_logs)
