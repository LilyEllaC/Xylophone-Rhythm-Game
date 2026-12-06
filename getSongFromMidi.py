"""taking in a csv midi file and turning into how my code can read it"""
import constants as const
# pylint: disable=no-member
# pylint: disable=invalid-name



def changeCSVtoTXT(fileName):
    musicInfo=[]
    noteInfoOrder=[]
    newFile=[]
    barNumsUsed=[]
    notesUsed=[]
    #getting the actual info
    with open(fileName, "r", encoding="utf-8") as file:
        for line in file:
            musicInfo.append(line.strip())\

    #getting the tempo. initially in micro seconds per beat
    for line in musicInfo:
        if line.upper().find("TEMPO")!=-1:
            tempo=line
            break
    tempo=tempo[tempo.find(" ")+1:]
    tempo=tempo[tempo.find(" ")+1:]
    tempo=tempo[tempo.find(" ")+1:]
    tempo=round(60000000/int(tempo))
    newFile.append(str(tempo)+"\n")

    # going through all of the lines
    for line in musicInfo:
        line=line.upper() #NOTE_ON_C ==note_on_c in midi, so it could be different for different files
        #getting the channel (instrument number)
        channel=line[line.find(" ")+1:]
        channel=channel[channel.find(" ")+1:]
        channel=channel[channel.find(" ")+1:]
        channel=channel[:channel.find(",")]

        #getting the volume because some files use volume 0 as stopping
        #dealing with the volume (velocity)
        volume=line[line.find(" ")+1:]
        volume=volume[volume.find(" ")+1:]
        volume=volume[volume.find(" ")+1:]
        volume=volume[volume.find(" ")+1:]
        volume=volume[volume.find(" ")+1:]

        #only dealing with the ones where a note is starting being played and it is the same instrument
        if line.find("NOTE_ON_C")!=-1 and volume!="0":# and channel=="9":
            noteInfoOrder.append(line)

            #now adding the times to a list
            time=line[line.find(" ")+1:]
            time=time[:time.find(",")]

            #converting the times into bar number - eight note number
            #time is currently in 24th of a beat
            time=int(time)/192
            eighthNote=time%8
            barNum=(time-eighthNote)/8
            #checking if there are time gaps and fixing them
            if len(barNumsUsed)>0 and barNum>barNumsUsed[-1]+1:
                barNum=barNumsUsed[-1]+1
            elif len(barNumsUsed)==0 and barNum>0:
                barNum=0
            barNumsUsed.append(barNum)
            time=str(int(barNum))+"-"+str(int(eighthNote))

            #dealing with the notes played
            note=line[line.find(" ")+1:]
            note=note[note.find(" ")+1:]
            note=note[note.find(" ")+1:]
            note=note[note.find(" ")+1:]
            note=note[:note.find(",")]

            #first note in the list of playable notes is Bb4 not C4
            #for ref ["Bb4", "B4", "C4", "D4", "Eb4", "E4", "F4", "G4", "Ab5", "A5", "Bb5", "B5", "C5", "D5", "Eb5", "E5", "F5", "G5", "Ab6", "A6"]

            notePosition=int(note)-58
            #adjusting note to be in the range
            while notePosition<0:
                notePosition+=10
            while notePosition>19:
                notePosition-=10
            #removing notes that are Db or Gb cause they are annoying
            if notePosition!=1 or notePosition!=6 or notePosition!=13:
                noteName=const.soundEffectOrder[notePosition]
            else: 
                noteName=""

            #adding to the list of notes
            if noteName not in notesUsed:
                notesUsed.append(noteName)

            
            #get it into a decimal. value is between 1 and 127
            volume=int(volume)/127


            #adding everything to the new file
            newFile.append(time+" "+noteName+","+str(volume)+"\n")

    

    #putting the notes into the start of the file
    notesUsedStr=""
    for note in notesUsed:
        notesUsedStr=notesUsedStr+note+" "
    newFile.insert(1, notesUsedStr+"\n\n")

    #putting the done and high score at the end
    time=str(int(time[:time.find("-")])+2)+"-0 DONE"
    newFile.append(time+"\n")
    newFile.append("0")

    #making the name for the new file
    newFileName=fileName[:-3]+"txt"
    
    #putting it in a new file
    with open(newFileName, 'w') as file:
        file.writelines(newFile)

#carol_of_the_bells
changeCSVtoTXT("carol_of_the_bells.csv")