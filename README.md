# THE LOG ANALYZER

## Objective

The Log Analyzer project was created to automate the detection of suspicious login attempts using Python. The program analyzes log files, tracks failed authentication attempts from different IP addresses, and identifies potentially suspicious activity based on configurable thresholds.
This project helped develop practical skills in Python automation, log analysis, file handling, and foundational cybersecurity detection techniques.

### Skills Learned

- Developed foundational understanding of Python Automation along with File handling.
- Developed critical thinking and deepened problem solving skills in Cybersecurity.

### Languages and Utilities

- Python 3.14.5
- Visual Studio Code Editor

## Program Walkthrough
1) Through File handling, an input log file is ingested into the open function to print each and every line of the log file
<br>
<img width="1422" height="1087" alt="Log analyzer page 1" src="https://github.com/user-attachments/assets/866eb3dd-8511-4c84-b776-0a7465ae9bb3" />
<br>
2) Each line containing "Failed login" is extracted from the file content of the log file, converted into lists with the first element of each list being extracted.
<br>
<br>
<img width="1313" height="966" alt="Log analyzer page 2" src="https://github.com/user-attachments/assets/93ff2b88-d6cd-4a21-92ba-739b1f2b4ae2" />
<br>
3) An empty dictionary named "failed_login_attempts" is defined to increase the IP address fail count by 1.
<br>
<br>
<img width="1390" height="873" alt="Log analyzer page 3" src="https://github.com/user-attachments/assets/dd4cc155-f444-442f-ac4b-80c5650248a0" />
<br>
4) A Threshold value is defined. As long as the total count is greater than threshold, suspicious IP addresses along with respective counts are displayed.
<br>
<br>
<img width="1358" height="911" alt="Login analyzer page 4" src="https://github.com/user-attachments/assets/bfab3fba-e1e6-4e79-ac64-723b772b6b7a" />
<br>
5) The code is refined by including the login summary along with a case where no suspicious IP addresses are detected via the addition of boolean values.
<br>
<br>
<img width="1360" height="753" alt="Log analyzer page 5" src="https://github.com/user-attachments/assets/13c1a815-12b1-4aa2-8ba9-73d151b9ce97" />
<br>
6) Through File handling, a report file can be created in which all the file content printed on the terminal, is now recorded within it.
<br>
<br>
<img width="1412" height="668" alt="Log analyzer page 6" src="https://github.com/user-attachments/assets/b3ba1c3c-089d-45eb-a4d0-d4db74d690cf" />
<br>
7) When the program is executed, a new file named report.txt is created.
<br>
<br>
<img width="1750" height="985" alt="Log analyzer page 7" src="https://github.com/user-attachments/assets/eed7ea00-e9e1-4066-8ecc-8c35f2938775" />
<br>
8) The report.txt file contains the Suspicious IP Addresses which failed to be authenticated along with their respective counts.
<br>
<br>
<img width="761" height="621" alt="Sample result" src="https://github.com/user-attachments/assets/d9961d7d-8ff6-4d21-8f58-409d05d10b29" />
<br>
9) The entire code is put inside a function with the intent of reusing the program with different log files.
The Program is Ready.
<br>
<br>
<img width="1532" height="935" alt="Log analyzer page 8" src="https://github.com/user-attachments/assets/852b0ded-6789-4806-b0bd-94178a58651e" />
<br>
10) As an example, a sample log file containing over 1000 IP Addresses with their respective authentication attempts is used.
<br>
<br>
<img width="1537" height="950" alt="log 1000" src="https://github.com/user-attachments/assets/d742d808-67eb-4611-9d90-bc9eefbbc741" />
<br>
11) The sample log file is ingested as an argument within the function head and the program is executed.
<br>
<br>
<img width="1645" height="898" alt="Putting the log_1000 inside" src="https://github.com/user-attachments/assets/eda4a218-29da-47f2-824f-794fb1ceca1b" />
<br>
12) After execution, a report by the name of 'report.txt' is generated in which the output containing the suspicious IP Addresses and their failed login attempts are shown respectively.
<br>
<br>
<img width="1317" height="741" alt="Resultant" src="https://github.com/user-attachments/assets/8a032fe1-acb4-42d9-80bf-c0a47d605735" />






