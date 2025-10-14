# What is this project?

This is a project I created after finding a solution to track my office attendance that would not relying on me remebering to tick my presence on google calendare or anywhere else.

# Set up

First thing you need to do is to create a `config.py` file in the src folder
I set 2 constant:
WORK_WIFI -> The name of the wifi of your workplace
BASE_DIR -> The directory where the logged attendance dates will be recorded

# Launcd

To run this program automatically I used LaunchD [https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html]
(Unfortunatelly this means it would not work on a windows machine.)

To change the schedule go on `/schedule/com.mauro.attendance.plist` and make all the necessary changes for when you want it to run.

The `com.mauro.attendance.plist` is on this repo only for version control, when you want to actually schedule it you need to copy it to `~/Library/LaunchAgents/`.
I created a script for that so you can simply run `bin/reload`.

At the moment `com.mauro.attendance.plist` will run Run every weekday Mon to Fri at 11am.

I you want to manually trigger an execution, run this command `launchctl start com.mauro.attendance`

this is where i found the commnad to get the SSID
https://stackoverflow.com/questions/78994709/how-to-get-the-current-wi-fi-ssid-in-swift-on-macos

Similar thing for testing but remeber to unload the job after.

To check the list of processes run `launchctl list | grep com.mauro.attendance`

-       1       com.mauro.attendance.test
-       0       com.mauro.attendance

A positive number (like 1 for com.mauro.attendance.test): This is the Process ID (PID) of the running process. It means the service is currently loaded and actively running.
0 (like for com.mauro.attendance): This is a status code, not a PID. It usually means the service is loaded but not currently running. It might be stopped, or it's a "LaunchAgent" that runs on demand (e.g., when an event occurs, or at a specific time) but isn't active right now.

# Tests

To run the test remeber to

activate venv with `source venv/bin/activate`
run `pytest`
then `deactivate`

to check if venv is active `echo $VIRTUAL_ENV`

to run manually the program run `python3 -m src.main`

To have a better view of logs go on Console.app -> log reports -> launchd.log
