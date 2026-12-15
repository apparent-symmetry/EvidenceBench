### Jack Naming Notes

Some Cardinal/VCV modules do not have any visual markings or text for certain input and output jacks. It happens with module synths. However, with software modules, it is usually resolved simply by hovering the mouse cursor over the jack you want to use and the name of it will appear beside your cursor. How to document this so that someone else, or an AI model could reasonably infer what jack is being referenced without the mouse-over information included can sometimes be difficult. 

In cb-001, I ran into this issue with the first 3 modules that I used, Master Clock x4, and 2 4Rounds modules, as well as the 16 Channel mscHack Mixer. Mousing over the first jacks in the Master Clock x4, the jacks in the SYNC/TRIGs columns, it starts with "#1 input" and then directly below that, it's "#17 output" and "#19 output" followed by "#18 output" and "#20 output". Looking something like this:

#1 Input
#17 Output - #19 Output
#18 Output - #20 Output

Beside that, to the right, in the CLOCK columns, it starts with "#1 output" and "#3 output" followed by "#2 output" and "#4 output". All together, looking like:

#1 Input
#17 Output - #19 Output  |  #1 Output - #3 Output
#18 Output - #20 Output  |  #2 Output - #4 Output

It becomes immediately clear how difficult it could be documenting these jacks in a way that someone else would reasonably know which jacks you are referring to while only relying on an image of the patch. I settled on naming them with "CLOCK" and then using a left to right, top to down numbering system, instead of a top left, left down, top right, right down numbering system. I'm sure this has something to do with my Western upbringing, but the top left to left bottom followed by the top right to right bottom documentation has never made sense to me. Because of this, during the first benchmark I settled on the following naming strategy;

#1 Output - #2 Output
#3 Output - #4 Output

And I figured that if I was consistent, that an AI model would be able to make sense of it, so long as it could reliably identify the color of each connected cord as well as the location of the input and output jacks, and I gave it documentation. But, how could I do this in the first turn when trying to establish a baseline of what each model knows? So, I have decided to fall back on what I know. At my last job, when there was an issue with AI models not correctly identifying something, I would make documentation and give it to them right away. So, that's what I will do here. These three modules are included in this directory along with an HTML file that can be opened and used to identify each official input and output jack by simply moving your mouse cursor over the jack in the image. If I include these with the first prompt, I believe it will offer a cleaner and easier to evaluate response each and every time. I am not doing this to try and 'trick' AI models, nor am I interested in writing the same evaluation benchmark after benchmark because every model gets the same inputs wrong every time.  

Moving on, the next module was 4Rounds. The input jacks are officially named simply "contest input" for every input jack in the outside ring. There are no numbers, and every jack in the outside ring has the same name if you mouse over them. Moving to the inside rings, the second largest ring has output jacks that are all named "Round 1 winner output." 
Originally, this did not make any sort of sense to me, as I considered the first inner ring to be the Round 2 ring. The ring inside of that has jacks that are all officially named "Round 2 winner output" with the inner-most ring's left and right jacks named "Round 3 winner output" and the jack with a crown above it named "Contest champion output." Again, nothing but the contest champion output made sense to me, as after the initial round, you're in round 2, I did not click with calling the second largest ring "Round 1 winner output," simply because you're now in round 2. So that's how I documented them in the first benchmark. Looking back, this was a mistake, as Gemini had a very difficult time with both 4Rounds modules, and just named them "Outer Ring" and every ring inside of that, it named them all "Inner Ring" with no differentiation between them. Qwen did something a little different, using "Outer ring" for the outer ring, and then assigning an o'clock time to it. However, it did not accurately do this, and labeled 9 o'clock jacks 4 o'clock jacks and 10 o'clock jacks 8 o'clock jacks, etc. It then did the same thing with the inner rings, assigning each one the name of "Inner ring" with nothing to differentiate between any of them. As the models were given the option to name the jacks before receiving my own documentation, I should have just used their naming system, but I worried that correctly using the o'clock labels would throw Qwen off too much, and the discrepancy wouldn't be able to be reconciled, and Gemini would have no idea what I was talking about since it did not use a standard clock naming scheme. Because of this, I landed on naming the outer ring "Round One", followed by "Round Two," "Round Three," and "Round Four," then assigning sequential numbers starting at 12 o'clock and moving clockwise, meaning that Round 1 had 16 jacks, Round 2 had 8 jacks, Round 3 had 4, Round 4 had 2, plus the crown output at 12 o'clock on the center ring. If I had used that jack, I would have simply named it "Crown output", and I hoped that the models would be able to tell what jacks were what based on the color of the wires used.
The official names looked something like this;

                   ●   ● ---outer ring contest input
                 ●       ● ---outer ring contest input
                  ●     ● ---inner ring round 1 winner output  
             ●     ●   ●     ● ---outer ring contest input
          ●    ●   ^   ^    ●    ● ---outer ring contest input
           inner ring round 2 winner outputs                   
          ●    ●   v   v    ●    ● ---outer ring contest input
             ●     ●   ●     ● ---outer ring contest input
                  ●     ● ---inner ring round 1 winner output
                 ●       ● ---outer ring contest input
                   ●   ● ---outer ring contest input


Last was the 16 Channel Mixer. I've used this module in past evaluations, and ran into the same issue that I did here. However, while trying not to cloud this evaluation with those previous ones, as they were with entirely different AI models, I tried to find additional reasons the models would have flagged the #25 and #26 input entries. Also knowing that I had to look at the mouseover data for these jacks before realizing the first input jacks on the R line, under the first L line of input jacks, were named "#25 input" and "#26 input", I never would have guessed this initially. Originally, I thought they were simply #1 L and #1 R, as the numbering across the top of the inputs only lists 1-16. However, knowing what they are labeled and why now makes some sense. The Level CV jacks are officially labeled "#49 input" through "#64 input", and the Pan CV jacks are "#65 input" through "#80 input". These being followed by the far right X and Y inputs being labeled "#81 input" and "#82 input" did throw me off at first, as when the first row reaches "#16 input" it jumps over to the AUX RETURN jacks, skipping to "#21 input" through "#24 input", and again on the row beneath that, skipping from "#40 input" as the 16th channel R input up to AUX RETURN's R inputs numbered "#45 input" through "#48 input". That skip because of the blank spot where a jack could fit but doesn't, makes more sense when you see that the Group Out jacks below were given access to their own AUX send and EQ controls. But it seems that there are some modules that I will never guess the input names correctly on the first time I see them, at least not until I mouse-over and see the official labeling.  

¯\_(ツ)_/¯