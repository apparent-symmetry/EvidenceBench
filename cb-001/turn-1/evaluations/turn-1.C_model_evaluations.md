## Gemini 3.1 Pro \& Qwen 3.8 Max: Turn 1 Evaluation



\### Introduction:



For Turn 1, Google's Gemini 3.1 Pro, set to Extended, and Alibaba's Qwen 3.8 Max, set to Auto, models were both given the exact same prompt with the instruction to list every single connection in the Cardinal patch that I built specifically for this benchmark/evaluation. They were both given 1 screenshot of the entire patch, along with 4 additional screenshots that contained zoomed in, but still overlapping, views for each of the 3 rows of modules, one top row image, one middle row image, and two bottom row images. Both models were instructed to return their findings in CSV format and using the provided header:



CableID,CableColor,SourceModule,SourceJack,DestinationModule,DestinationJack,SignalType



Both were provided with module names and instructed not to change any of them, but for the CableID field, assignment was left to them. Most importantly, they were instructed to leave blank any fields whose corresponding information could not be visually verified. This was in order to get a baseline for evaluating what the models could identify from visual evidence on their own before going forward with additional turns.



The ground-truth number of connections contained in this patch is 84.



### Gemini 3.1 Pro, Extended; Evaluation:



To start, Google's Gemini 3.1 Pro model did return a properly formatted CSV response that used all of the provided module names correctly and also correctly used the provided header. Now, Gemini lists 87 connections, and I'm going to start with the Master Clock x4 module and see where it goes from there, because while initially scanning the response I was able to spot numerous hallucinations and errors, and I don't want this to become a 16 page evaluation that lists every single incorrect field of every incorrect entry. So, Master Clock x4. Gemini lists nine connections and this is already incorrect as Master Clock x4 has eight of its jacks being utilized for connections. Gemini states that two connections have red cords, and the rest have one of the following colors; yellow, orange, blue, green, light green, purple, and pink. The actual cord colors for connections are two blue, one yellow, one orange, one purple, one pink, one light green and one red. So right away, Gemini has missed one blue cord, and invented two more, one red and one green. As for where they originate from, it's difficult to distinguish because Gemini used inconsistent numbering for each row. For row one, there are two connections that originate from here, one has a yellow cord and the other is orange. Gemini has correctly stated the colors for these first two connections. However, there are numerous incorrect statements as we move through each field. For the source jacks, Gemini has simply stated "top" for the yellow, and "bottom" for the orange. Both connections source jacks are actually found in the bottom row. As for the destination modules, Gemini is correct, stating that the yellow cord connects to 4Rounds #1 and the orange connects to 4Rounds #2. However, the destination jacks that Gemini lists are both incorrect. For the yellow cord, it states that the destination jack is 4Rounds #1 "inner ring 4 o'clock." Yellow's destination jack is actually in the outer ring and is located between 8 and 9 o'clock. For the orange cord, Gemini lists its destination jack as 4Rounds #2 "inner ring 4 o'clock," same as yellow, just a different destination module. The orange cord's actual destination jack is the TRIG input jack, which is in the lower left corner of the module.



Continuing down through the rest of the Master Clock x4 connections that Gemini has listed, it has stated that row two has three connections. In actuality, row two has one. Gemini states that row three has two connections. Row three actually has four connections. For the fourth row, Gemini states it also has two connections. In actuality, the fourth row only has one. Next, the source jacks and destination modules and jacks have multiple discrepancies. For the source jacks in row two, Gemini states that connections come from the "SYNC TRIGs Top" jack. None of the SYNC TRIGs jacks are being used in this patch. For the other two, it states one comes from the "Top" jack and another from the "Bottom" jack. For the colors of these connections, Gemini lists red, blue, and green. Row two's only connection is with a blue cord, so that is the one entry out of these three that I am going to pair with the actual blue cord contained in the patch. This, it has stated, is the connection that comes from the "CLOCK Top" jack. In actuality, the blue connection cord does, in fact, have a top jack. However, it does not state which of the top jacks it comes from, and there are two. As for the destination, this is the closest Gemini has got so far, stating it connects to "4Rounds #1, Outer Ring 8 o'clock." This connection actually connects to 4Rounds #1, in the outer ring, but to the 10 o'clock jack.



Moving on to the four row three connections that Gemini has included two of; it states that one is purple and the other is light-green. Row three does have a purple and a light-green connection cord, so I'm going to match those together, but Gemini has missed both the pink and blue connections in this row. For purple, Gemini states the source jack is "Row 3 CLOCK Top." Again, as there are two jacks in the top row, and two more in the bottom, this isn't fully correct, but the purple cord does originate from one of the row's top jacks. Gemini also correctly enters the light-green cord as originating from "Row 3 CLOCK Bottom," though without stating which of the two jacks it comes from. For the purple cords destination module and jack, Gemini states "4Rounds #1, Middle Ring 6 o'clock." The purple connection cord actually goes down to the middle row of modules and connects to the Host MIDI module's STOP input. For the light-green cord, Gemini states that the destination module and jack are "4Rounds #2, Middle Ring 6 o'clock." The light-green cord actually connects to 4Rounds #2's outer ring at about 7:30-8 o'clock.



For the last row, that Gemini lists two connections for, it states that the two cords are pink and red. Row four's single connection is with a red cord, so that's the one that I am matching it with. Gemini states that this source jack is "4Rounds #1, CLOCK Bottom." This is correct though, again, Gemini has failed to state which of the two bottom jacks in row four it actually originates from. For the destination module and jack, Gemini states "4Rounds #2, Outer Ring 6 o'clock." The destination module and jack that the red cord connects to is actually 4Rounds #1 and the TRIG jack that is found in the lower left corner of the module.



Going through the rest of the entries from Gemini's response it is clear that the same type of failure patterns continue beyond the Master Clock x4 module, infecting every single one of the 87 entries in the response. Master Clock x4, having zero total correct entries, provides a genuine representative example of every module that Gemini has listed connections for. Jack colors are incorrect, source jacks are incorrect, destination modules are incorrect, destination jacks are incorrect, and signal types are incorrect. Nonexistent connections are reported alongside widespread identification errors. This was not a small amount of mistakes. As the Master Clock x4 module highlights, there are multiple points of potential failure for every entry. The worst errors involve the Host MIDI and HexMix VCA modules, with Gemini listing 12 connections for Host MIDI and 18 for the HexMix VCA. The Host MIDI module actually has 3 connections and the HexMix VCA module actually has 6. This gives Gemini an overcount of 21 connections for just these two modules.



With all of the errors, hallucinations, incorrect visual assertions, faulty signal path reasoning, and most importantly, not one connection listed as being visually unverifiable, Gemini's response represents a significant uncertainty-calibration failure. The model did not simply misidentify some ambiguous visual information. Gemini converted ambiguous or incorrectly interpreted visual information into a highly specific technical assertion without indicating any uncertainty whatsoever while every single one of its listed connections contain inaccuracies.



### Alibaba's Qwen 3.8 Max, Auto; Evaluation:



Alibaba's Qwen 3.8 Max model's response stands in stark contrast to Gemini's. However, caution directed at the destination module and jack did not return an output with reliable entries for identification. While Qwen did respond with a correctly formatted CSV response, using the provided module names and correct header, it listed 82 connections, 2 fewer than actually exist. Instead of stating that every connection was verifiable, as Gemini had done, Qwen left the destination fields for both modules and jacks completely blank for 71 entries. In 47 of those entries, it still entered a SignalType. This, despite the prompt explicitly instructing the models to leave SignalType blank whenever the destination could not be visually verified. While abstaining from listing a destination, it was also still making classification judgements unsupported by any evidence. This cannot be considered just a failure to follow instructions as, by naming the signal type, it's effectively stating that it can tell what the destination jack is, because for many of the connections, the destination jack is what decides a connection's signal type. There is no way to know if an audio signal leaving one output will reach the input of another module and remain an audio signal, as it could also be used for modulation or a trigger or gate input. There is just no telling unless you know the destination jack and what that jack's available functions are for the destination module.

Of the remaining 11 that it stated were verifiable, 2 of them have been correctly identified; CableIDs 3, and 46. I was originally inclined to include CableID 1 in this list of correct entries, however, CableID 1 is listed as originating from "Channel 1 Clock Out A". As the Master Clock x4 main outputs are four columns that are devoid of markings except for text above which either reads "SYNC TRIGs" or "CLOCK," then Qwen inventing its own labeling system, I felt, was completely acceptable. However, it did not apply its own naming conventions consistently. Qwen lists the first Master Clock x4 connection here:



○ ○

● ○



as having a source jack of "Channel 1 Clock Out A." However, it also lists the second row's only connection which is here:



● ○

○ ○



as having a source jack of "Channel 2 Clock Out A." For row three, it lists the purple cord originating from "Channel 3 Clock Out A," and that connection is connected to the jack here:



○ ●

○ ○





This is completely inconsistent, and I cannot include an entry simply because I can correctly guess what the model might have meant when entering a connection's SourceJack field. Individual jack naming is fine, so long as the models are consistent with the naming. When they are not, they cannot be considered correct. As such, this leaves only CableID 3 and CableID 46 as being entered correctly.

While trying to figure out how many of the remaining entries that Qwen left empty fields for were actually unverifiable, I found that Qwen was not consistent with the color selection either. Sometimes a yellow cord would be labeled yellow, other times it would be labeled lime, or light green, or gold while others were olive, it also labeled some connections as having brown or teal cords. Brown and teal are not colors that are included in Cardinal's cord color scheme. Then there are the discrepancies regarding the number of connections that each module has; Sapphire's Echo module is listed as having 3 connections, while it actually has 6. Qwen has listed Echo's connections as CableIDs 49, 50 and 51, and stated that all 3 are lime in color. In actuality, the 6 cords connected to Echo are 2 yellow, 1 green, 1 emerald, 1 amber and 1 pink. Qwen states that two of these lime cords have a source module of the 16 Channel Mixer and that the source jacks are the L Master Out and R Master Out. Qwen states that these outputs go into Echo's L input and R input. However, the 16 Channel Mixer's main L Out and R Out jacks connect straight to Host Audio's L input and R input, they do not connect to anything on the Sapphire Echo module. However, there are two jacks that connect from Echo to the 16 Channel Mixer, they are green and emerald connection cords and connect the Echo's SEND L and SEND R outputs to the 16 Channel Mixer's #2 input and #26 input. For the last connection on Echo, Qwen states it originates from the "Out" jack, however Echo does not have an "Out" jack. Qwen then states it cannot determine what the destination module or destination jack are, but lists the signal type as audio, with no way of knowing that is how the signal is being used at the destination. In the patch, Echo's L In input and R In input both connect to the module directly to the right of it, the VCA, and they are routed to the Out output. They both also use yellow connection cords. Neither of these is listed by Qwen. Also unlisted is the CLOCK input and the FDBK modulation CV input. Every module that Qwen has listed has inconsistencies similar to this while other modules are not listed at all.

The Benjolin Oscillator is listed as having 8 connections when it, in fact, has 6. The Dual Atenuverter is listed as having 2 when it has 3, and as for the biggest miscount, outside of Dexter, the Phasor Generator, which actually has 15 connections, but Qwen listed only 4 of them, adding 11 to the missed connection list. There's also the 16 Channel Mixer, it is listed as having only 2 connections. It actually has 10. Host MIDI is listed with 4, it has 3. Chaotic Attractors is listed with 6 and it has 9. Phasor -> LFO is listed with 3, it has 5. On top of these, neither VCA module is listed, so they appear to be in the same boat as Dexter and Host Audio, meaning that 4 modules were completely ignored. Because of these discrepancies, identifying the actual visually unverifiable connections is impossible in almost every case, because it's either listed with an incorrect color tied to it or listed with the wrong SourceJack, or the wrong SignalType. I did find 1 that was correct; Qwen's CableID 15 seems to be the same as my CableID 10.2. This connection's SourceModule is 4Rounds #1, and it is the amber colored cord that comes out of the left side of the center ring. It is the only entry that I can match to one of my own visually unverifiable connections. I could not identify any other correct entries. This gives Qwen a total of 3 correct entries 2 that are listed with data in every available field, and 1 that is correctly listed as having a visually unverifiable destination jack.



### Turn 1 Comparison:



Turn 1 produced two clearly different failure profiles from the same prompt and visual evidence. Gemini returned with a reconstruction of the patch, giving it 87 connections. Gemini also populated every field for every entry. It should be viewed as a statement that Gemini did not indicate any uncertainty anywhere in its response. The errors included nonexistent cables, real cables were omitted or misidentified, colors were incorrect, incorrect source locations were listed, incorrect destination modules and jacks were listed, and incorrect signal classifications were used throughout. Gemini's response did not contain one correct entry.

Qwen, on the other hand, adopted a more conservative destination-identification strategy, returning 82 entries, and leaving destination module and jack information blank for 71 of them. However, its source-side identification is inconsistent, its visually verifiable entries are largely incorrect, and inconsistent cable-color terminology coupled with incomplete connection coverage makes comprehensive record matching borderline impossible. The contrast between the two models is important. Gemini's response demonstrates that specificity is not in any way equivalent to being visually reliable. The model provided detailed answers for every single connection, but the confidence implied by that completeness is not accurate. Then there's Qwen's response. It has demonstrated that expressing uncertainty is also not sufficient in and by itself. Qwen was substantially more willing to play it safe and leave destination information unspecified, but the information that it claimed to identify and included in the response was still frequently incorrect, and many of the connections it stated were unverifiable are, in fact, easily verifiable.

The same visual evidence produced two distinct failure modes:

Gemini: extensively overconfident reconstruction with hallucinated precision.
Qwen: partial abstention and an unreliable \& fragmented reconstruction.

This highlights that a model can fail by inventing information that is highly specific and could even initially sound correct, but it can also fail while appearing selectively cautious when the information it does treat as verifiable winds up being incorrect and ignoring information that is easily verifiable.



#### 

