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



