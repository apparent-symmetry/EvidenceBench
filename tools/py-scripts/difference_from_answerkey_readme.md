### Script Notes \& Requirements:



#### Notes:



This script was used to compare the converted JSON answer keys to the AI model's JSON responses. In order to run the difference\_from\_answerkey.py script, just open Power Shell or whatever else you use to run Python scripts, and punch in "difference\_from\_ansewrkey.py" followed by your two file names, (ie "python difference\_from\_answerkey.py gemini\_response.JSON answer\_key.JSON") just make sure that both files use the name identifier fields and matching identifier values in their data (for instance, all of my compared files always had "CableID" as the first identifier field, and both files treated the CableIDs the same. This ensured that the cable listed under CableID001 in the answer key was also the same cable listed under CableID001 in the AI's response, same for CableID002, 003, 004, etc. Then, the script will return whatever data does not match up. 

Also make sure you place your answer key or the correct data file at the end of your terminal entry (just like the example above, "answer\_key.JSON" is the last file listed when running this script). The middle file should be whatever you want to compare to your answer key. This ensures and that will mark things that are present in the answer key, but not in the AI's response as "missing", entries that are in the AI's response but not in the answer key will be listed as "added" and entries that appear in both, but do not match will be listed under "changed". Lastly, outputs are named after the first file that you list when running the script - so, using my example, I would get a file back named "AIs\_response\_differences.JSON" and it appears in a folder named "output" that was placed in my main directory folder. If a file already exists with the same name as the output file, it attaches a numerical value at the end, starting at 1, rising by 1 each additional file that has the same name. That way, nothing gets overwritten.



#### Requirements:



Python 3.14 or later. Developed with Python 3.14.2. No third-party package dependencies.

