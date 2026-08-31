### Script Notes \& Requirements:



#### Notes:



This script was used to compared converted JSON answer keys to the AI model's JSON responses. When running this difference\_from\_answerkey.py script, just open Power Shell or whatever else you use to run Python scripts, and enter difference\_from\_ansewrkey.py followed by your two file names, (ie "python difference\_from\_answerkey.py AIs\_response.JSON MyAnswerKey.JSON") just make sure that both files use the name identifier fields and matching identifier values in their data (for instance, all of my compared files always had "CableID" as the first identifier field, and both files treated the CableIDs the same... so the cable that was CableID001 in the answer key was also the same cable listed as CableID001 in the AI's response, same for CableID002, 003, 004, ect... Then the script will return whatever data does not match up. Make sure that you place the answer key or the correct data file in the 2nd slot, or listed 2nd, (as you can see in my previous example, "MyAnswerKey.JSON" is the 2nd listed file when running this script). The first file should be whatever you want to compare to your answer key, or correct file, and that way the output will mark things that are present in the answer key, but not in the AI's response as "missing", entries that are in the AI's response but not in the answer key will be listed as "added" and entries that appear in both, but do not match will be listed under "changed". Lastly, outputs are named after the first file that you list when running the script - so, using my example, I would get a file back named "AIs\_response\_differences.JSON" and it appears in a folder named "output", found in your main directory folder. If a file already exists with the same name as the file it would output, it attaches a numerical value to the end, starting at 1 and rising by 1 for each additional file that is named exactly the same. That way, nothing gets overwritten. 

#### Requirements:

Python 3.14 or later. Developed with Python 3.14.2. No third-party package dependencies.

